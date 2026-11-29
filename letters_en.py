"""영어 긴 캡션 (원어 감각으로 새로 씀). letters.py 다음에 실행."""
import json, pathlib, post

TAGS = "#afterworkclub #comfort #motivation #mentalwellness #hardday"
END = "Save it for a day you need it. If someone came to mind, you can quietly send it to them."

L = {
1: """To you, who got chewed out at work

I was going to ask how your day went, but your face already answered.

The moment it happened was hard. The way home was probably harder. Looking at yourself in the train window, standing in the shower, sitting in front of dinner, the same scene kept playing. You likely rewrote your reply a dozen times in your head.

That isn't weakness. It hurts because you wanted to do well. If you had done the work carelessly, it wouldn't stay with you like this. So please don't scold yourself for being upset.

Just one thing tonight. Fold a sheet of paper in half. On one side, write only what actually happened. On the other, what you added to it: "They think I'm useless." "Everyone heard." Often the second side is longer. That's okay. It shows how long you've been holding this alone.

For tomorrow, pick one thing from the first side. Leave the rest here.

And please eat. A few spoonfuls of something warm counts.
One hard moment doesn't make you smaller. You got through today and made it home. That was the job.

What line stayed with you longest today? If you couldn't say it to anyone, you can leave it here. I'll read it without judging.""",
2: """To you, too afraid of failing again to start

There's something you want to do, and your hands won't move. The second you try, last time shows up first.

You meant it then. You made a plan, you really tried for a few days. When it faded, the most disappointed person was probably you. So now "here we go again" arrives before you even begin.

Being afraid isn't strange. Anyone who has tripped once watches their feet in that spot. The time you spent hesitating isn't wasted either. It shows how long this has mattered to you.

So let's not make a big promise this time. Choose one first step that takes ten minutes. Give it a time, like "after dinner." Don't ask how well it went. Just mark that you did it.

You may stop after ten minutes. That isn't failing. That's starting.
If you stop again, start again. I'll still be here.

What have you been putting off? Writing it down may make it a little lighter.""",
3: """A day you think you ruined. Here's a story about mold.

Some days nothing lines up. The thing you worked on slips, small things go wrong, and you want to erase the whole day.

In 1928, a scientist named Fleming came back from holiday and found mold growing on one of his bacteria dishes. Throwing it away would have been perfectly normal. But he looked once more, and noticed the bacteria were gone around the mold. That was the beginning of penicillin.

It didn't become medicine right away. Others carried it on, and more than ten years passed before it started saving lives.

I'm not saying your today will become something great. It doesn't have to become anything. Just don't close it as "ruined" too fast.

Three minutes before bed. Write one thing that went wrong, then one thing you learned from it. If nothing comes, close the page and look tomorrow.

Even on a day like this, you lived it to the end. That stays.

Is there something that went wrong lately that looks a little different now? Tell me.""",
}

ROOT = pathlib.Path(__file__).parent
data = json.loads((ROOT / "posts.json").read_text())
for no, body in L.items():
    text = f"{body}\n\n{END}\n\n{TAGS}"
    data["posts"][no - 1]["caption"]["en"] = text
    folder = pathlib.Path.home() / f"Downloads/toegeunclub/en_{no}번째"
    folder.mkdir(exist_ok=True)
    for k in range(1, 7):
        (folder / f"{k}.jpg").write_bytes((ROOT / f"images/en/{no:02d}-{k}.jpg").read_bytes())
    (folder / "본문.txt").write_text(text)
    (folder / "긴본문.txt").write_text(text)
    print(no, len(text))
(ROOT / "posts.json").write_text(json.dumps(data, ensure_ascii=False, indent=1))
post.check(data)
