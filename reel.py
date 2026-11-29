#!/usr/bin/env python3
"""게시물 6장 -> 세로 릴스 mp4 (1080x1920, 장당 3.5초, 무음). python3 reel.py [몇 번까지]"""
import pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).parent
SEC, FADE = 3.5, 0.4


def make(lang, no):
    slides = sorted((ROOT / "images" / lang).glob(f"{no:02d}-*.jpg"), key=lambda p: int(p.stem.split("-")[1]))[:6]
    inputs, graph = [], ""
    for i, slide in enumerate(slides):
        inputs += ["-loop", "1", "-t", str(SEC), "-i", str(slide)]
        # 4:5 그림을 9:16 가운데에 두고 위아래는 같은 그림을 어둡게 깔아 채움
        graph += (f"[{i}]split[a{i}][b{i}];[a{i}]scale=1536:1920,crop=1080:1920,boxblur=30,eq=brightness=-0.25[bg{i}];"
                  f"[bg{i}][b{i}]overlay=0:285,fps=30,format=yuv420p,setsar=1[v{i}];")
    last = "v0"
    for i in range(1, len(slides)):
        graph += f"[{last}][v{i}]xfade=transition=fade:duration={FADE}:offset={i * (SEC - FADE):.2f}[x{i}];"
        last = f"x{i}"
    out = ROOT / "릴스" / f"{lang}_{no:02d}.mp4"
    out.parent.mkdir(exist_ok=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *inputs, "-filter_complex", graph.rstrip(";"), "-map", f"[{last}]",
                    "-c:v", "libx264", "-crf", "23", "-movflags", "+faststart", str(out)], check=True)
    return out


if __name__ == "__main__":
    for no in range(1, int(sys.argv[1] if len(sys.argv) > 1 else 7) + 1):
        for lang in ("ko", "en"):
            print(make(lang, no).name)
