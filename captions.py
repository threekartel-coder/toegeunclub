#!/usr/bin/env python3
"""캡션 넣기. 첫 줄 = 표지 제목(post.py가 올린 글을 첫 줄로 구분). 그 아래 본문 + 질문 + 부탁 + 해시태그."""
import json, pathlib

ROOT = pathlib.Path(__file__).parent

# (본문, 질문, 영어 본문, 영어 질문)  posts.json 순서
C = [
("오늘 그 말, 집까지 따라왔지.\n지하철에서도, 씻으면서도 자꾸 다시 들렸을 거야.\n\n속상한 건 네가 그 일을 대충 하지 않았다는 뜻이야.\n아무 마음도 없었으면 이렇게 오래 남지 않아.\n\n오늘 밤에는 반박할 말 찾지 말고, 종이에 두 줄만 나눠 적어봐. 실제로 있었던 일, 내가 상상한 것.\n생각보다 상상 쪽이 길 수도 있어.\n\n밥은 꼭 먹고 자.",
 "오늘 제일 오래 남은 한마디가 뭐였어? 말하고 싶으면 여기 두고 가.",
 "Those words followed you home, didn't they.\nOn the train, in the shower, playing again.\n\nIt stings because you didn't do the work carelessly.\nIf you didn't care, it wouldn't stay this long.\n\nTonight, don't hunt for the perfect comeback. Write two short lists: what happened, and what you imagined.\nThe second one is often longer.\n\nPlease eat something before you sleep.",
 "What line stayed with you longest today? Leave it here if you like."),
("시작하려고 하면 지난번이 먼저 떠오르지.\n그때도 열심히 해보려고 했는데 말이야.\n\n겁이 나는 건 이상한 게 아니야. 한 번 넘어져 본 사람은 다 그 자리를 조심해.\n\n그러니까 이번에는 크게 마음먹지 말자. 10분이면 끝나는 첫 단계 하나만.\n잘했는지는 나중 일이고, 오늘은 했는지만 보면 돼.",
 "미루고 있는 일 하나, 뭔지 적어둘래? 적는 것부터가 시작이야.",
 "The moment you try to start, last time comes back first.\nYou meant it then, too.\n\nBeing scared isn't strange. Anyone who has fallen watches their step.\n\nSo don't make a big vow this time. One first step that takes ten minutes.\nHow well can wait. Today only asks whether.",
 "What have you been putting off? Writing it down counts as starting."),
("뭘 해도 어긋나는 날이 있어. 그럴 땐 하루를 통째로 버리고 싶어지지.\n\n그런데 어떤 과학자는 망친 것처럼 보이는 접시를 한 번 더 들여다봤어. 거기서 시작된 게 페니실린이야.\n\n네 오늘이 당장 대단한 게 될 거라는 말은 아니야. 다만 버리기 전에 한 번만 더 보자는 거야.",
 "오늘 어긋난 일에서 새로 알게 된 게 하나라도 있어?",
 "Some days nothing lines up, and you want to throw the whole day out.\n\nOne scientist looked twice at a dish that seemed ruined. Penicillin began there.\n\nI'm not saying your day will become something grand. Just look once more before you toss it.",
 "Did today's mess teach you even one thing?"),
("또 하다 말았다고 스스로를 놀리고 있지.\n\n그런데 그만뒀다는 건 한 번은 시작했다는 거야. 그게 쌓였어.\n\n이번엔 계획표 말고 5분 알람 하나만 맞춰. 울리면 그만둬도 돼. 진짜로.",
 "다시 꺼내고 싶은 일이 있다면 뭐야?",
 "You're teasing yourself for quitting again.\n\nBut quitting means you started. That adds up.\n\nThis time skip the plan. Set one five-minute alarm. When it rings you may stop. Really.",
 "What would you like to pick up again?"),
("공들인 게 안 됐을 때는 괜찮다는 말도 잘 안 들려.\n\n안 들려도 돼. 속상해할 시간은 필요해.\n그래도 '나는 안 돼'까지는 가지 말자. 안 된 건 이번 시도야.\n\n깨진 자국을 금으로 이어 붙이는 그릇도 있대.",
 "이번에 알게 된 것 하나만 남긴다면 뭐야?",
 "When something you worked on falls through, even \"it's okay\" won't land.\n\nThat's fine. You need time to be upset.\nJust don't go as far as \"I can't.\" This attempt didn't work.\n\nSome bowls are mended with gold along the cracks.",
 "If you keep just one lesson, what is it?"),
("갑자기 가슴이 빨라질 때가 있지. 이유를 찾을수록 더 커지고.\n\n그럴 땐 생각보다 숨부터야. 코로 들이마시고, 한 번 더 짧게 마신 다음, 입으로 길게.\n\n어지러우면 멈추고 편하게 쉬어. 안 가라앉아도 네 잘못 아니야.",
 "지금 해봤으면, 조금이라도 달라졌는지 알려줘.",
 "Sometimes your heart speeds up, and hunting for the reason makes it louder.\n\nBreathe before you think. In through the nose, a second short sip, then a long breath out.\n\nStop if you feel dizzy. If it doesn't settle, that's not your fault.",
 "If you tried it now, did anything shift, even a little?"),
("퇴근은 몸이 먼저 하고 머리는 한참 뒤에 하더라.\n\n남은 일이 자꾸 떠오르면, 자기 전에 5분만 내일 할 일을 적어. 머릿속에 들고 있지 않아도 되게.\n\n적었으면 덮어. 오늘 할 만큼 했어.",
 "아직 머리에 남아 있는 일이 있어? 여기 내려놓고 가.",
 "Your body leaves work first. Your head follows much later.\n\nIf tasks keep coming back, spend five minutes before bed writing tomorrow's list, so you don't have to hold it.\n\nThen close it. You've done enough today.",
 "What's still on your mind? Set it down here."),
("남의 좋은 소식을 봤는데 축하보다 내 걱정이 먼저 들 때가 있어.\n\n못난 마음 아니야. 너도 잘하고 싶은 거야.\n\n폰은 두고 10분만 걸어. 걸으면서 내가 할 수 있는 일 하나만 생각해.",
 "작년의 너보다 나아진 것 하나, 뭐가 있어?",
 "Sometimes you see good news and worry about yourself before you cheer.\n\nThat isn't a mean heart. You want to do well too.\n\nLeave the phone and walk ten minutes. Think about one thing that is yours to do.",
 "What's one thing you do better than a year ago?"),
("아무것도 하기 싫은 날에 힘내라는 말은 좀 버겁지.\n\n그래서 힘내라고는 안 할게. 컵 하나만 씻자. 창문만 열어도 좋고.\n\n의욕은 가끔 움직인 다음에 따라와. 안 따라와도 오늘은 그걸로 됐어.",
 "오늘 해낸 제일 작은 일이 뭐야?",
 "On a day you can't do anything, \"cheer up\" is heavy.\n\nSo I won't say it. Wash one cup. Or just open a window.\n\nMotivation sometimes follows movement. If it doesn't, that was enough for today.",
 "What's the smallest thing you managed today?"),
("저녁이 됐는데 한 게 하나도 없는 것 같은 날.\n\n일어났고, 갈 데 갔고, 무사히 돌아왔잖아. 그게 벅찬 날이 있어.\n\n자기 전에 프랭클린처럼 물어봐. 오늘 내가 한 좋은 일은 뭐였지? 작아도 돼.",
 "그 답, 여기에 하나 남겨줄래?",
 "Evening comes and it feels like you did nothing.\n\nYou got up, went where you had to, and made it home. Some days that is a lot.\n\nAsk what Franklin asked at night: what good have I done today? Small is fine.",
 "Will you leave your answer here?"),
("밤에는 작은 걱정도 커 보여. 네가 약해서가 아니라 밤이라서 그래.\n\n지금 다 풀려고 하지 말고 종이에 적어. 그리고 내일 저녁 15분을 걱정 시간으로 정해둬.\n\n또 떠오르면 '그때 하자' 하고 넘겨.",
 "오늘 밤 미뤄둘 걱정 하나, 뭐야?",
 "At night small worries look large. Not because you're weak, because it's night.\n\nDon't solve it all now. Write it down and book fifteen minutes tomorrow evening for worrying.\n\nWhen it returns, say \"later.\"",
 "Which worry will you postpone tonight?"),
("하루가 힘들면 좋았던 일은 잘 안 떠올라. 억지로 찾지 않아도 돼.\n\n커피가 맛있었다, 버스가 바로 왔다. 그 정도면 충분해.\n\n세 개가 어려우면 하나만 적고 자.",
 "오늘 괜찮았던 순간 하나만 알려줘.",
 "After a hard day the good parts hide. No need to force them.\n\nThe coffee was good. The bus came right away. That counts.\n\nIf three is too many, write one and sleep.",
 "Tell me one okay moment from today."),
("기다렸던 만큼 그 짧은 답장이 아프지.\n\n그 한 통이 너를 다 잰 건 아니야. 자리를 정하는 데에는 우리가 모르는 사정이 많아.\n\n오늘은 아무것도 고치지 마. 맛있는 거 먹고, 내일 한 곳만 다듬자.",
 "지금 기분, 한 단어로 남겨도 돼.",
 "You waited so long, so the short reply hurts.\n\nThat one email did not measure all of you. A lot goes into filling a role that we never see.\n\nFix nothing today. Eat something good, and polish one part tomorrow.",
 "One word for how you feel is enough."),
("매일 했는데 제자리 같으면 맥이 풀려.\n\n늘고 있는 건 원래 잘 안 보여. 겨울나무도 가만있는 것 같지만 버티는 중이잖아.\n\n오늘 것을 하나 남겨두고 한 달 뒤에 나란히 놓아보자.",
 "요즘 꾸준히 하고 있는 게 뭐야? 자랑해도 돼.",
 "When you show up daily and nothing seems to move, it drains you.\n\nGrowth is hard to see while it happens. A winter tree looks still, but it's holding on.\n\nSave today's work and set it beside next month's.",
 "What have you kept doing lately? Feel free to brag."),
("머리가 꽉 찬 건 네가 많은 걸 혼자 들고 있어서야.\n\n15분 타이머를 맞추고 아무렇게나 써봐. 맞춤법도, 순서도 신경 쓰지 말고.\n\n아무한테도 안 보여줘도 돼. 너무 힘들어지면 멈춰.",
 "제일 먼저 떠오른 단어가 뭐였어?",
 "Your head is crowded because you're carrying a lot alone.\n\nSet fifteen minutes and write anything. Ignore spelling and order.\n\nNobody has to see it. If it gets too heavy, stop.",
 "What word came up first?"),
("실수한 장면은 왜 그렇게 화질이 좋을까. 자꾸 다시 재생되지.\n\n신경 쓰인다는 건 책임감이 있다는 거야.\n\n고칠 건 고치고, 사과할 건 짧게 사과하고, 다음에 막을 방법 한 줄. 그러면 그만 봐도 돼.",
 "다음엔 어떻게 해볼지 한 줄 남겨볼래?",
 "Why do mistakes replay in such high quality?\n\nMinding it means you're responsible.\n\nFix what you can, apologize briefly if needed, write one line to prevent it. Then you can stop watching.",
 "What will you try next time?"),
("혼자 해보려고 오래 붙들고 있었지. 그 마음 알아줄게.\n\n그런데 도와달라고 해도 너는 여전히 유능한 사람이야.\n\n막힌 걸 한 문장으로 적고 한 사람에게 보내. \"10분만 같이 봐줄래?\"",
 "떠오른 사람이 있어? 있다면 오늘 보내보자.",
 "You held on for a long time trying to do it alone. That took something.\n\nAsking for help doesn't make you less capable.\n\nPut the problem in one sentence and send it: \"Can you look with me for ten minutes?\"",
 "Did someone come to mind? Send it today."),
("작심삼일이라고 웃지만 속으로는 좀 속상하잖아.\n\n3일은 한 거야. 이번엔 마음 말고 때를 정하자. \"저녁 먹으면 10분 걷는다\" 이렇게.\n\n하루 빠져도 끝난 게 아니야.",
 "너의 '만약 ○○하면' 문장을 하나 적어줘.",
 "You laugh about quitting on day three, but it stings a little.\n\nThree days happened. This time set a moment, not a mood: \"After dinner, I walk ten minutes.\"\n\nMissing one day doesn't end it.",
 "Write your own \"if X, then I will\" sentence."),
("그때 시작했으면, 하는 생각이 오늘의 발목을 잡을 때가 있어.\n\n늦었다고 느끼는 건 아직 하고 싶다는 거야.\n\n오늘은 첫 단계 검색 하나면 돼. 거기까지만.",
 "늦었다고 접어둔 게 뭐였어?",
 "\"If only I'd started then\" can trip you today.\n\nFeeling late means you still want it.\n\nToday, just search for the first step. That's all.",
 "What did you shelve because it felt too late?"),
("남한테는 \"그럴 수 있지\" 하면서 너한테는 왜 그렇게 단호해.\n\n오래 그랬으면 지쳤겠다.\n\n오늘 너한테 한 말 하나를 친구에게 하듯 바꿔 말해봐. 어색해도 한 번만.",
 "바꾼 문장을 여기 적어도 좋아.",
 "You tell others \"that happens,\" yet you're so firm with yourself.\n\nThat must have worn you out.\n\nTake one thing you told yourself today and say it the way you'd tell a friend. Once, even if it's awkward.",
 "Leave the new sentence here if you like."),
("씻는 것도 큰일인 날이 있어. 이상한 거 아니야.\n\n신발만 신어보자. 나갈 수 있으면 10분, 어려우면 현관 밖에만.\n\n이런 날이 여러 날 이어지면 혼자 견디지 말고 꼭 누구에게 말해줘.",
 "오늘 하늘 봤어? 어땠는지 알려줘.",
 "Some days even a shower is a big job. That isn't strange.\n\nJust put on your shoes. Ten minutes if you can, only past the door if you can't.\n\nIf days like this keep going, please don't carry them alone. Tell someone.",
 "Did you see the sky today? How was it?"),
("답장할 힘도 없는 날, 괜히 미안해지지.\n\n대부분은 네 연락을 귀찮아하기보다 반가워해.\n\n긴 말 필요 없어. 사진 하나, 아니면 \"갑자기 생각났어\" 한 줄.",
 "생각난 사람이 있으면 지금 한 줄 보내고 와.",
 "On days with no energy to reply, you feel oddly sorry.\n\nMost people are glad to hear from you, not bothered.\n\nNo long message needed. A photo, or \"you crossed my mind.\"",
 "If someone came to mind, send one line now."),
("월요일부터 여기까지 오느라 애썼다.\n\n중간에 몇 번은 그만두고 싶었을 텐데 그래도 왔네.\n\n잘 버틴 순간 하나만 떠올리고, 다음 주 목표는 하나만. 그리고 오늘은 일찍 눕자.",
 "이번 주에 제일 잘 버틴 순간은 언제였어?",
 "You came a long way from Monday.\n\nYou probably wanted to quit a few times, and you still made it.\n\nRemember one moment you held up, set one goal for next week, and lie down early.",
 "When did you hold up best this week?"),
]


def build(data, i, lang):
    post = data["posts"][i]
    body, ask = C[i][0:2] if lang == "ko" else C[i][2:4]
    meta = data[lang]
    end = "남겨두고 싶으면 저장, 생각나는 사람이 있으면 보내줘." if lang == "ko" else "Save it for later, or send it to someone who came to mind."
    parts = [post[lang][0].replace("\n", " "), body, ask, end]
    if post["type"] == "method":
        parts.append(meta["help"])
    return "\n\n".join(parts + [meta["tags"]])


if __name__ == "__main__":
    data = json.loads((ROOT / "posts.json").read_text())
    assert len(C) == len(data["posts"]), (len(C), len(data["posts"]))
    for i, post in enumerate(data["posts"]):
        post["caption"] = {lang: build(data, i, lang) for lang in ("ko", "en")}
    (ROOT / "posts.json").write_text(json.dumps(data, ensure_ascii=False, indent=1))
    print("ok", len(C))
