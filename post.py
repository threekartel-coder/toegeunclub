#!/usr/bin/env python3
"""아직 안 올린 다음 게시물 하나를 인스타그램에 올린다. GitHub Actions에서 실행.
  python post.py ko|en [reel]   실제 게시 (IG_TOKEN, IMAGE_BASE_URL 필요). reel이면 릴스 줄을 따로 센다
  python post.py --check        올리지 않고 글·이미지 전체 점검
"""
import datetime as dt, json, os, pathlib, sys, time, urllib.error, urllib.parse, urllib.request

ROOT = pathlib.Path(__file__).parent
API = "https://graph.facebook.com/v23.0"  # 통합 로그인(시스템 사용자) 토큰
IG_ID = {"ko": "17841417720627306", "en": "17841437122463308"}  # 공개 계정 번호 (비밀 아님)
LOW = 7  # 남은 글이 이보다 적으면 실패 처리해서 GitHub가 메일로 알리게 함


def caption(data, lang, post):
    meta, text = data[lang], post[lang]
    if "caption" in post:
        return post["caption"][lang]
    parts = [text[0].replace("\n", " "), text[-1], meta["save"]]
    if post["type"] == "method":
        parts.append(meta["help"])
    return "\n\n".join(parts + [meta["tags"]])


def title(text):
    """올린 글인지 비교하는 기준: 캡션 첫 줄(표지 제목). 공백·마침표 차이는 무시."""
    return "".join(text.strip().split("\n")[0].split()).rstrip(".")


def next_index(data, lang, media, now):
    """올릴 글 번호. 최근 18시간 안에 올렸으면 None, 다 올렸으면 len(posts)."""
    if media:
        last = max(dt.datetime.strptime(m["timestamp"], "%Y-%m-%dT%H:%M:%S%z") for m in media)
        if now - last < dt.timedelta(hours=18):
            return None
    done = {title(m.get("caption", "")) for m in media}
    return next((i for i, p in enumerate(data["posts"]) if title(caption(data, lang, p)) not in done), len(data["posts"]))


def check(data):
    for i, post in enumerate(data["posts"]):
        for lang in ("ko", "en"):
            assert 2 <= len(post[lang]) <= 10, f"{i + 1}일 {lang}: 장 수가 2~10이 아님"
            text = caption(data, lang, post)
            assert len(text) <= 2200, f"{i + 1}일 {lang}: 캡션이 너무 김"
            assert text.count("#") <= 5, f"{i + 1}일 {lang}: 해시태그 5개 초과"
            for n in range(1, len(post[lang]) + 1):
                assert (ROOT / f"images/{lang}/{i + 1:02d}-{n}.jpg").exists(), f"{i + 1}일 {lang} {n}장 이미지 없음"
            assert (ROOT / f"릴스/{lang}_{i + 1:02d}.mp4").exists(), f"{i + 1}일 {lang} 릴스 없음"
    now = dt.datetime.now(dt.timezone.utc)
    for lang in ("ko", "en"):
        titles = [title(caption(data, lang, p)) for p in data["posts"]]
        assert len(set(titles)) == len(titles), f"{lang}: 같은 제목이 있음"
        old = {"caption": caption(data, lang, data["posts"][0]), "timestamp": "2020-01-01T00:00:00+0000"}
        assert next_index(data, lang, [], now) == 0
        assert next_index(data, lang, [old], now) == 1
        assert next_index(data, lang, [{**old, "timestamp": now.strftime("%Y-%m-%dT%H:%M:%S+0000")}], now) is None
    print(f"이상 없음: {len(data['posts'])}개")


def call(path, method="GET", **params):
    params["access_token"] = os.environ["IG_TOKEN"]
    query = urllib.parse.urlencode(params)
    req = (urllib.request.Request(f"{API}/{path}", data=query.encode(), method="POST") if method == "POST"
           else urllib.request.Request(f"{API}/{path}?{query}"))
    try:
        with urllib.request.urlopen(req, timeout=60) as res:
            return json.load(res)
    except urllib.error.HTTPError as err:  # 토큰은 출력하지 않는다
        sys.exit(f"인스타그램 오류 {err.code} ({path}): {err.read().decode()[:500]}")


def wait_ready(container):
    for _ in range(60):  # 영상은 처리가 오래 걸림
        status = call(container, fields="status_code")["status_code"]
        if status == "FINISHED":
            return
        if status == "ERROR":
            break
        time.sleep(5)
    sys.exit(f"이미지 처리 실패: {container}")


def all_media(me):
    found, after = [], None
    while True:
        page = call(f"{me}/media", fields="caption,timestamp,media_product_type", limit=100, **({"after": after} if after else {}))
        found += page.get("data", [])
        after = page.get("paging", {}).get("cursors", {}).get("after")
        if not page.get("paging", {}).get("next"):
            return found


def publish(data, lang, reel=False):
    me = IG_ID[lang]
    media = [m for m in all_media(me) if (m.get("media_product_type") == "REELS") == reel]  # 게시물·릴스 따로 센다
    # FORCE=true: 사람이 수동 실행할 때만. 20시간 간격을 건너뛰되 올린 글은 다시 안 올림
    now = dt.datetime.now(dt.timezone.utc) + (dt.timedelta(days=2) if os.environ.get("FORCE") == "true" else dt.timedelta())
    i = next_index(data, lang, media, now)
    if i is None:
        return print("최근 18시간 안에 올렸습니다")
    if i >= len(data["posts"]):
        sys.exit("준비한 게시물을 다 썼습니다. 새 글을 추가하세요.")
    text = caption(data, lang, data["posts"][i])
    if reel:
        url = f"{os.environ['IMAGE_BASE_URL']}/{urllib.parse.quote('릴스')}/{lang}_{i + 1:02d}.mp4"
        box = call(f"{me}/media", "POST", media_type="REELS", video_url=url, caption=text)["id"]
        wait_ready(box)
        return print("릴스 게시 완료:", call(f"{me}/media_publish", "POST", creation_id=box)["id"])
    children = []
    for n in range(1, len(data["posts"][i][lang]) + 1):
        url = f"{os.environ['IMAGE_BASE_URL']}/images/{lang}/{i + 1:02d}-{n}.jpg"
        children.append(call(f"{me}/media", "POST", image_url=url, is_carousel_item="true")["id"])
    for child in children:
        wait_ready(child)
    box = call(f"{me}/media", "POST", media_type="CAROUSEL", children=",".join(children), caption=text)["id"]
    wait_ready(box)
    print("게시 완료:", call(f"{me}/media_publish", "POST", creation_id=box)["id"])
    left = len(data["posts"]) - i - 1
    if left < LOW:
        sys.exit(f"남은 글 {left}개. 새 글을 채워야 합니다.")


if __name__ == "__main__":
    data = json.loads((ROOT / "posts.json").read_text())
    check(data) if sys.argv[1] == "--check" else publish(data, sys.argv[1], sys.argv[2:] == ["reel"])
