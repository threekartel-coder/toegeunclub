#!/usr/bin/env python3
"""게시물 -> 세로 릴스 mp4 (1080x1920, 무음). 후킹 표지는 짧게, 글 장은 읽을 만큼. python3 reel.py [번호...]"""
import json, pathlib, subprocess, sys, tempfile
import render

ROOT = pathlib.Path(__file__).parent
COVER, SLIDE, FADE = 2.5, 4.5, 0.4


def make(lang, no, data):
    with tempfile.TemporaryDirectory() as tmp:
        cover = pathlib.Path(tmp, "c.jpg")
        render.shoot((render.page(lang, data[lang], data["posts"][no - 1], 0, reel=True), cover))  # '넘겨 봐' 없는 표지
        slides = [cover] + sorted((ROOT / "images" / lang).glob(f"{no:02d}-*.jpg"), key=lambda p: int(p.stem.split("-")[1]))[1:]
        secs = [COVER] + [SLIDE] * (len(slides) - 1)
        inputs, graph = [], ""
        for i, slide in enumerate(slides):
            inputs += ["-loop", "1", "-t", str(secs[i]), "-i", str(slide)]
            # 4:5 그림을 9:16 가운데에 두고 위아래는 같은 그림을 어둡게 깔아 채움
            graph += (f"[{i}]split[a{i}][b{i}];[a{i}]scale=1536:1920,crop=1080:1920,boxblur=30,eq=brightness=-0.25[bg{i}];"
                      f"[bg{i}][b{i}]overlay=0:285,fps=30,format=yuv420p,setsar=1[v{i}];")
        last, t = "v0", 0.0
        for i in range(1, len(slides)):
            t += secs[i - 1] - FADE
            graph += f"[{last}][v{i}]xfade=transition=fade:duration={FADE}:offset={t:.2f}[x{i}];"
            last = f"x{i}"
        out = ROOT / "릴스" / f"{lang}_{no:02d}.mp4"
        out.parent.mkdir(exist_ok=True)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *inputs, "-filter_complex", graph.rstrip(";"), "-map", f"[{last}]",
                        "-c:v", "libx264", "-crf", "23", "-movflags", "+faststart", str(out)], check=True)
    return out


if __name__ == "__main__":
    data = json.loads((ROOT / "posts.json").read_text())
    for no in map(int, sys.argv[1:]) if sys.argv[1:] else range(1, len(data["posts"]) + 1):
        for lang in ("ko", "en"):
            print(make(lang, no, data).name, flush=True)
