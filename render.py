#!/usr/bin/env python3
"""posts.json -> images/{ko,en}/DD-N.jpg (1080x1350). 맥에서 실행: python3 render.py [일수]
사진은 photos/cNN.jpg (없으면 ids.txt의 Unsplash 주소에서 받는다). 표지 프리텐다드, 본문 명조."""
import concurrent.futures, html, re, json, pathlib, subprocess, sys, tempfile, urllib.request

ROOT = pathlib.Path(__file__).parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
IDS = (ROOT / "ids.txt").read_text().split()


def photo(n):
    path = ROOT / "photos" / f"c{n:02d}.jpg"
    if not path.exists():
        url = f"https://images.unsplash.com/photo-{IDS[n - 1]}?w=1080&h=1350&fit=crop&q=82&fm=jpg"
        urllib.request.urlretrieve(url, path)
        with (ROOT / "photos" / "출처.txt").open("a") as log:
            log.write(f"{path.name}  {url.split('?')[0]}  (Unsplash License)\n")
    return path.as_uri()


def page(lang, meta, post, n, reel=False):
    e, text, total = html.escape, post[lang][n], len(post[lang])
    top = f'<div class="top"><span>{e(meta["brand"])}</span><span>{n + 1}/{total}</span></div>'
    if n == 0 and post.get("hook"):  # 후킹 표지: 한 줄 상황 + 큰 결론, *강조*는 노란색
        kick, title = post["hook"][lang]
        title = re.sub(r"\*(.+?)\*", r'<b>\1</b>', e(title))
        more = "" if reel else f'<div class="more">{"넘겨 봐" if lang == "ko" else "Swipe"} ›</div>'
        inner = f'<div class="hook"><div class="kick">{e(kick)}</div><h1>{title}</h1></div>{more}'
    elif n == 0:
        inner = f'<div class="head"><h1>{e(text)}</h1></div>'
    elif text.startswith("Q:"):
        quote, who = text[2:].split("|")
        inner = f'<div class="mid"><div class="mark">“</div><div class="big">{e(quote)}</div><div class="who">{e(who)}</div></div>'
    elif text.startswith("H:"):
        title, *steps = text[2:].split("|")
        inner = f'<div class="mid"><div class="kicker">{e(title)}</div>' + "".join(f"<p>{e(s)}</p>" for s in steps) + "</div>"
        if post.get("source"):
            source = post["source"]
            if lang == "en":
                source = source.replace("참고", "Source").replace(" 외", " et al.").replace("걱정 시간 정하기(자극 통제), ", "").split(" (")[0].replace("·", " & ")
            inner += f'<div class="source">{e(source)}</div>'
    else:
        extra = f'<div class="who">{e(meta["save"])}</div>' if n == total - 1 else ""
        inner = f'<div class="mid"><div class="big">{e(text)}</div>{extra}</div>'
    shade = ("linear-gradient(180deg,rgba(0,0,0,.42),rgba(0,0,0,.05) 30%,rgba(0,0,0,.1) 50%,rgba(0,0,0,.75))"
             if n == 0 else "rgba(12,12,11,.6)")
    if n == 0 and post.get("hook"):
        shade = "linear-gradient(180deg,rgba(0,0,0,.55),rgba(0,0,0,.45) 40%,rgba(0,0,0,.8))"
    return f"""<!doctype html><html lang="{lang}"><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;position:relative;color:#F4F2ED;font-family:'Pretendard',sans-serif;
word-break:keep-all;letter-spacing:-0.015em}}
.f{{position:absolute;inset:0}}
.top{{position:absolute;left:80px;right:80px;top:64px;display:flex;justify-content:space-between;font-size:24px;
border-top:1.5px solid rgba(244,242,237,.45);padding-top:20px}}
.head{{position:absolute;left:80px;right:80px;bottom:104px}}
h1{{font-size:{104 if lang == "ko" else 92}px;line-height:1.24;font-weight:800;letter-spacing:-0.04em;white-space:pre-line;
text-shadow:0 2px 24px rgba(0,0,0,.45)}}
.mid{{position:absolute;left:80px;right:80px;top:140px;bottom:110px;display:flex;flex-direction:column;justify-content:center}}
.big{{font-family:'Noto Serif KR',serif;font-size:{54 if lang == "ko" else 52}px;line-height:1.7;font-weight:500;white-space:pre-line;letter-spacing:-0.035em}}
.mark{{font-family:'Noto Serif KR',serif;font-size:150px;line-height:.8;opacity:.6}}
.who{{font-size:28px;margin-top:56px;opacity:.82;border-top:1.5px solid rgba(244,242,237,.45);padding-top:24px}}
.kicker{{font-size:44px;font-weight:700;margin-bottom:40px}}
p{{font-size:40px;line-height:1.5;padding:32px 0;border-top:1.5px solid rgba(244,242,237,.4)}}
.hook{{position:absolute;left:80px;right:80px;top:50%;transform:translateY(-50%)}}
.hook h1{{font-size:{118 if lang == "ko" else 100}px;line-height:1.2}}
.hook b{{color:#FFD45C;font-weight:800}}
.kick{{font-size:40px;font-weight:600;margin-bottom:44px;opacity:.92}}
.more{{position:absolute;right:80px;bottom:72px;font-size:30px;font-weight:600;opacity:.85}}
.source{{position:absolute;left:80px;right:80px;bottom:60px;font-size:22px;opacity:.6}}
</style><body><div class="f" style="background:url('{photo(post["photos"][n])}') center/cover"></div>
<div class="f" style="background:{shade}"></div>{top}{inner}"""


def solfa(lang, meta, post, n):
    """솔파식: 사진은 살리고, 표지는 짧은 상황 한마디(큰 명조), 이후는 영화 자막."""
    if n == 0:  # 표지는 확정한 굵은 고딕 큰 제목 그대로
        return page(lang, meta, post, 0)
    e, text, total = html.escape, post[lang][n], len(post[lang])
    text, _, who = text.partition("|")
    inner = f'<div class="big">{e(text)}</div>' if n == 0 else f'<div class="sub">{e(text)}' + (f"<small>— {e(who)}</small>" if who else "") + "</div>"
    return f"""<!doctype html><html lang="{lang}"><meta charset="utf-8"><style>
body{{margin:0;width:1080px;height:1350px;overflow:hidden;position:relative;color:#fff;text-align:center;word-break:keep-all}}
.f{{position:absolute;inset:0}}.s{{background:linear-gradient(180deg,rgba(0,0,0,.18),rgba(0,0,0,.08) 45%,rgba(0,0,0,.68))}}
.big{{position:absolute;left:60px;right:60px;bottom:150px;font:800 {176 if lang == "ko" else 150}px/1.18 'Pretendard';letter-spacing:-0.05em;white-space:pre-line;text-shadow:0 4px 28px rgba(0,0,0,.65)}}
.sub{{position:absolute;left:60px;right:60px;bottom:140px;font:700 66px/1.5 'Pretendard';letter-spacing:-0.02em;white-space:pre-line;text-shadow:0 0 10px rgba(0,0,0,.85),0 2px 4px rgba(0,0,0,.9)}}
small{{display:block;margin-top:26px;font:500 30px 'Pretendard';opacity:.85}}
.brand{{position:absolute;left:0;right:0;top:60px;font:500 26px 'Pretendard';opacity:.85}}
</style><body><div class="f" style="background:url('{photo(post["photos"][n])}') center/cover"></div><div class="f s"></div>
<div class="brand">{e(meta["brand"])}</div>{inner}"""


def shoot(job):
    markup, out = job
    with tempfile.TemporaryDirectory() as tmp:
        src, png = pathlib.Path(tmp, "s.html"), pathlib.Path(tmp, "s.png")
        src.write_text(markup)
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        "--window-size=1080,1350", f"--screenshot={png}", src.as_uri()],
                       check=True, capture_output=True, timeout=90)
        subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "88", str(png), "--out", str(out)],
                       check=True, capture_output=True)


def main():
    data = json.loads((ROOT / "posts.json").read_text())
    days = int(sys.argv[1]) if len(sys.argv) > 1 else len(data["posts"])
    (ROOT / "photos").mkdir(exist_ok=True)
    jobs = []
    for lang in ("ko", "en"):
        (ROOT / "images" / lang).mkdir(parents=True, exist_ok=True)
        for day, post in enumerate(data["posts"][:days]):
            jobs += [((solfa if post.get("solfa") else page)(lang, data[lang], post, n), ROOT / "images" / lang / f"{day + 1:02d}-{n + 1}.jpg")
                     for n in range(len(post[lang]))]
    with concurrent.futures.ThreadPoolExecutor(3) as pool:
        list(pool.map(shoot, jobs))
    print("done", len(jobs))


if __name__ == "__main__":
    main()
