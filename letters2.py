"""4~6번 긴 캡션과 6번 수정. 한 번 실행."""
import json, pathlib, post, render

END = {"ko": "두고두고 보고 싶으면 저장해 둬. 비슷한 하루를 보낸 사람이 떠오르면 조용히 보내줘도 좋아.",
       "en": "Save it for a day you need it. If someone came to mind, you can quietly send it to them."}
TAGS = {"ko": "#퇴근클럽 #위로 #동기부여 #직장인 #마음회복", "en": "#afterworkclub #comfort #motivation #mentalwellness #hardday"}
L = {
4: ("""자꾸 하다 마는 너한테

또 하다 말았다고 혼자 웃어넘겼지. 근데 속은 별로 안 웃겼을 거야.

처음 시작할 때 너 진심이었잖아. 이번엔 다를 거라고 생각했고. 그래서 흐지부지된 게 더 부끄럽게 느껴지는 거야. 이제는 뭘 하겠다고 말하는 것도 조심스럽고.

괜찮아. 그만둔 횟수만큼 너는 다시 시작해 본 사람이야. 그거 아무나 못 해. 한 번도 시작하지 않은 사람은 그만둘 일도 없어.

이번엔 계획표 말고 5분만. 미뤄둔 것 중 제일 작은 걸 하나 고르고, 알람을 맞추고, 울리면 그만둬도 된다고 정해 둬. 진짜 그만둬도 돼.

5분 하고 내일 또 안 해도 망한 거 아니야. 그다음 날 다시 5분 하면 돼.
나는 네 편이야.

다시 꺼내고 싶은 게 있다면 뭐야? 여기 적어두고 가.""",
"""If you keep quitting, read this

You laughed it off, "quit again." It probably didn't feel that funny inside.

You meant it when you started. You thought this time would be different. That's why it fading feels embarrassing, and why you're careful now about even saying you'll try.

It's okay. Every time you quit, you were someone who had started again. Not everyone does that. People who never begin never get to quit.

No grand plan this time. Just five minutes. Pick the smallest thing you've put off, set a timer, and decide you're allowed to stop when it rings. You really are.

If you skip tomorrow, nothing is ruined. Five minutes the day after.
I'm on your side.

What would you like to pick up again? Leave it here."""),
5: ("""뭔가 망친 것 같은 날

공들인 게 안 됐구나.

시간을 쓴 것보다 마음을 쓴 게 아까울 거야. 누가 괜찮다고 해도 잘 안 들리고, 머릿속에서는 '역시 나는'으로 시작하는 문장만 자꾸 만들어지고.

속상해해도 돼. 대충 했으면 이렇게 안 속상해. 네가 애썼다는 증거야.
다만 '이번 게 안 됐다'를 '나는 안 된다'까지 끌고 가지는 말자. 그 둘 사이는 생각보다 멀어.

일본에는 깨진 그릇을 옻칠과 금으로 이어 붙이는 '긴쓰기'라는 기법이 있대. 깨진 자국을 감추지 않고 오히려 드러내. 오늘 생긴 금도 네 이야기의 한 줄이 될 수 있어.

자기 전에 두 줄만 적자. 이번에 알게 된 것 하나, 다음에 바꿀 것 하나. 적었으면 덮고, 밥 먹자.

내일의 너는 오늘보다 하나 더 아는 사람이야. 오늘은 푹 자.

이번에 알게 된 것 하나만 남긴다면 뭐야?""",
"""After a failed day, keep this

Something you worked hard on didn't work out.

It's not only the time that hurts, it's the heart you put in. "It's okay" doesn't quite land, and your head keeps writing sentences that start with "Of course I..."

You're allowed to be upset. If you had done it carelessly, it wouldn't sting like this. It's proof you tried.
Just don't drag "this didn't work" all the way to "I don't work." Those two are farther apart than they feel.

In Japan there is kintsugi, mending broken pottery with lacquer and gold. The cracks aren't hidden. They show. Today's crack can be one line of your story too.

Before bed, write two lines: one thing you learned, one thing you'll change. Then close the page and eat.

Tomorrow you'll know one thing more than today. Sleep well tonight.

If you keep just one lesson, what is it?"""),
6: ("""갑자기 불안해질 때 1분만

갑자기 가슴이 빨라지고, 숨이 얕아지고, 이유를 찾을수록 더 커지는 순간이 있지.

먼저 말해둘게. 네가 약해서 그런 게 아니야. 몸이 너를 지키려고 서두르는 거야. 그러니까 "왜 또 이래" 하고 혼내지 않아도 돼.

생각으로 이기려고 하기 전에 숨부터 해보자. 코로 들이마시고, 한 번 더 짧게 들이마신 다음, 입으로 길게 내쉬어. 우선 1분만. (한 연구에서는 하루 5분씩 해봤대.) 어지러우면 바로 멈추고 평소처럼 쉬면 돼.

바로 가라앉지 않아도 괜찮아. 안 된다고 네가 잘못한 게 아니야. 이따 한 번 더 해보면 되고.

그리고 불안이 오래 이어지면 혼자 버티지 말고 꼭 누구에게 말해. 도움을 받는 건 약한 게 아니야.

힘든 상태가 오래 이어지면 혼자 견디지 마세요. 자살예방상담전화 109 (24시간).

지금 해봤으면, 조금이라도 달라진 게 있는지 알려줄래?""",
"""A one-minute breath for anxious moments

Your heart suddenly speeds up, your breath gets shallow, and hunting for the reason only makes it louder.

First: this isn't weakness. Your body is rushing to protect you. You don't have to scold yourself with "not again."

Before trying to out-think it, breathe. In through your nose, a second short sip of air, then a long slow breath out through your mouth. Just one minute to start. (One study had people practice five minutes a day.) If you feel dizzy, stop and breathe normally.

If it doesn't settle right away, that's okay. You didn't do it wrong. Try once more later.

And if the anxiety stays, please don't carry it alone. Asking for help isn't weakness.

If things stay heavy, please don't carry it alone. In the US, call or text 988.

If you tried it, did anything shift, even a little?"""),
}

d = json.loads(pathlib.Path("posts.json").read_text())
for no, (ko, en) in L.items():
    p = d["posts"][no - 1]
    p["caption"] = {l: f"{t}\n\n{END[l]}\n\n{TAGS[l]}" for l, t in (("ko", ko), ("en", en))}
p = d["posts"][5]
p["ko"][2] = "숨을 길게 내쉬면\n급해진 몸이\n가라앉기도 해.\n아무 데서나 돼.\n\n지금 세 번만 해봐.\n어지러우면 멈추고\n그냥 편하게 숨 쉬어."
p["en"][2] = "A long exhale can help\na racing body\nsettle down.\nNo tools, no special place.\n\nTry three rounds now.\nIf you feel dizzy,\nstop and breathe normally."
p["ko"][3] = "Q:어떤 것은\n우리에게 달려 있고\n어떤 것은\n그렇지 않다.|에픽테토스, 『엥케이리디온』 1"
p["en"][3] = "Q:Some things are\nup to us,\nand some are not.|Epictetus, Enchiridion 1"
p["ko"][4] = "H:이렇게 해봐|코로 들이마시고|한 번 더 짧게 들이마신 뒤|입으로 길게 내쉬어|우선 1분만 (연구에선 하루 5분)"
p["en"][4] = "H:How to do it|Inhale through your nose|Take a second short sip of air|Exhale slowly by mouth|One minute to start (the study used five)"
pathlib.Path("posts.json").write_text(json.dumps(d, ensure_ascii=False, indent=1))
for lang in ("ko", "en"):
    for n in (2, 3, 4):
        render.shoot((render.page(lang, d[lang], p, n), render.ROOT / "images" / lang / f"06-{n+1}.jpg"))
post.check(d)
