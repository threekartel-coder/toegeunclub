"""7~23번: 긴 편지 캡션 + 겹치는 인용·깨진 장 수정. 한 번만 실행."""
import json, pathlib, post, render

ROOT = pathlib.Path(__file__).parent
data = json.loads((ROOT / "posts.json").read_text())

END = {"ko": "두고두고 보고 싶으면 저장해 둬. 비슷한 하루를 보낸 사람이 떠오르면 조용히 보내줘도 좋아.",
       "en": "Save it for a day you need it. If someone came to mind, you can quietly send it to them."}
TAGS = {"ko": "#퇴근클럽 #위로 #동기부여 #직장인 #마음회복",
        "en": "#afterworkclub #comfort #motivation #mentalwellness #hardday"}

# (게시물 번호, 언어, 장 번호 0~5) -> 새 글
FIX = {
 (9, "ko", 3): "Q:삶 전체를 한꺼번에 떠올리며 너를 괴롭히지 마.|마르쿠스 아우렐리우스, 『명상록』 8권 36 (풀어 씀)",
 (13, "ko", 3): "1597년, 남은 배가 열두 척 남짓일 때 이순신은 임금에게\n이렇게 올렸다고 전해져.\n\n\"아직 열두 척의 배가 있습니다.\"",
 (13, "en", 3): "In 1597, with only about twelve ships left,\nthe Korean admiral Yi Sun-sin is said to have told his king:\n\n\"I still have twelve ships.\"",
 (14, "ko", 3): "Q:반걸음이 쌓이지 않으면 천 리에 갈 수 없다.|『순자』 권학 편",
 (14, "en", 3): "Q:Without piling up half-steps, there is no reaching a thousand li.|Xunzi, Encouraging Learning",
 (17, "ko", 3): "Q:도움받는 것을 부끄러워하지 마라.|마르쿠스 아우렐리우스, 『명상록』 7권 7",
 (17, "en", 3): "Q:Be not ashamed to be helped.|Marcus Aurelius, Meditations 7.7",
 (21, "ko", 3): "Q:무엇보다, 걷고 싶은 마음을 잃지 마.|키르케고르, 편지 (1847)",
 (21, "en", 3): "Q:Above all, do not lose your desire to walk.|Kierkegaard, letter (1847)",
 (21, "en", 4): "H:How to do it|Just put your shoes on|Ten minutes around the block|Phone stays in your pocket|Look up at the sky once",
 (22, "ko", 3): "Q:덕은 외롭지 않다. 반드시 이웃이 있다.|『논어』 이인 편",
 (22, "en", 3): "Q:Virtue is never left alone. It will have neighbors.|Confucius, Analects, Book 4",
 (23, "ko", 0): "여기까지 버티느라 고생했다",
 (23, "ko", 1): "하루가 끝났는데\n잘한 것보다 못한 것만 생각나지.",
 (23, "ko", 2): "오늘까지 오는 게 쉽지 않았지.\n중간에 몇 번 그만두고 싶었을 거고.\n그래도 왔네.\n\n그거 당연한 거 아니야.",
 (23, "ko", 3): "옛 농부들은 밭을 가끔 통째로 쉬게 했어.\n땅도 쉬어야 다시 기운을 내거든.\n\n쉬는 것도 농사의 일부야.",
 (23, "ko", 4): "H:자기 전 준비|오늘 잘 버틴 순간 하나 적어|내일 할 일 하나만 정해|평소보다 30분 일찍 누워",
 (23, "ko", 5): "고생했다, 진짜.\n내일도 한 걸음씩 가자.\n\n잘 자.",
 (23, "en", 0): "To you, who made it this far",
 (23, "en", 1): "The day is over,\nand the misses come to mind first.",
 (23, "en", 2): "Getting to today wasn't easy.\nYou wanted to quit a few times.\nYou still made it.\n\nThat isn't nothing.",
 (23, "en", 3): "Farmers used to leave a field empty for a season.\nSoil has to rest before it can give again.\n\nResting is part of farming.",
 (23, "en", 4): "H:Before bed|Write one moment you held up well|Pick a single task for tomorrow|Lie down thirty minutes early",
 (23, "en", 5): "You did well. Really.\nTomorrow, one step at a time.\n\nSleep well.",
}

KO = {
7: """퇴근했잖아. 이제 그만 불안해해

집에 왔는데 머리는 아직 회사에 있지. 씻으면서도 그 메일이 생각나고, 누워서는 내일 할 일을 순서대로 세고 있고. 몸은 퇴근했는데 너만 혼자 야근하는 기분일 거야.

그러다 아무것도 못 하고 시간이 가면 "나 왜 이렇게 게으르지" 하잖아. 아니야. 게으른 사람은 내일 일을 걱정하느라 잠을 설치지 않아. 너는 지친 거야. 남들 눈에는 안 보여도 오늘 하루 버티느라 힘을 다 쓴 거야.

오늘은 하나만 해보자. 자기 전에 5분만, 내일 할 일을 종이에 적는 거야. 못 끝낸 일도 그대로. 잠을 재 본 한 실험에서도 다 한 일보다 앞으로 할 일을 적은 사람들이 조금 더 빨리 잠들었대. 다 적었으면 덮어. 거기까지가 오늘 근무야.

머릿속에서 계속 들고 있지 않아도 내일 아침에 종이가 알려줄 거야. 그러니까 이제 좀 내려놔. 밥은 먹었지?

지금도 머리에 남아 있는 일이 있으면 여기 적고 가. 적는 순간 조금은 내려놓은 거야.""",
8: """다들 잘나가는 것 같은 날

누구는 승진했대. 누구는 집을 샀고, 누구는 하고 싶던 일을 시작했대. 아까까지 괜찮았던 내 하루가 갑자기 작아 보이지. 축하한다고 눌러 놓고 혼자 한참 그 화면을 보고 있었을지도 몰라.

부러워하는 너를 못났다고 하지 마. 부럽다는 건 너도 잘 살고 싶다는 뜻이야. 아무 기대도 없는 사람은 부럽지도 않아.

다만 네가 보는 건 남의 잘된 장면 하나야. 그 앞에 몇 번 떨어졌는지, 밤마다 뭘 걱정하는지는 안 올라와. 네 속사정 전부를 남의 한 장면이랑 견주면 네가 질 수밖에 없지.

오늘은 폰을 두고 10분만 걸어 봐. 다윈은 집 옆에 산책길을 만들어 놓고 거의 날마다 걸었대. 걸으면서 딱 하나만 생각해. 남의 일 말고, 내가 내일 할 수 있는 일 하나.

늦은 거 아니야. 너는 네 길을 걷는 중이야. 잘하고 있어.

요즘 제일 부러웠던 게 뭐였어? 그 안에 네가 진짜 바라는 게 들어 있을 거야.""",
9: """도무지 의욕이 안 날 때

해야 하는 건 아는데 손가락 하나 까딱하기 싫은 날이 있지. 그런 날 "정신 차려" 소리는 아무 도움이 안 돼. 나는 안 할게.

의욕이 없는 건 네 잘못이 아니야. 오래 애쓴 사람한테도, 별일 없던 사람한테도 그런 날은 와.

우리는 보통 하고 싶어지면 움직이겠다고 기다려. 그런데 순서를 바꿔도 돼. 아주 작게 먼저 움직이면 기분이 뒤따라오기도 하거든. 상담에서 '행동 활성화'라고 부르는 방법인데, 우울한 사람들에게 도움이 됐다는 연구들이 모여 있어.

컵 하나만 씻자. 창문만 열어도 좋아. 2분이면 끝나는 걸로 골라. 하고 싶은지는 묻지 말고. 끝나면 지금 기분을 한 단어로 적어 봐. 그대로여도 괜찮아.

하루를 통째로 생각하면 눈앞이 캄캄해져. 지금 할 2분만 봐. 컵 하나 씻었으면 오늘은 네가 이긴 거야.

오늘 한 제일 작은 일 하나 남기고 가. 내가 같이 기뻐할게.""",
10: """오늘 한 게 없다고 생각하는 너한테

분명 하루 종일 바빴는데, 저녁이 되니까 뭘 했는지 모르겠지. 해야 했던 건 그대로 남아 있고. 그러면 스스로가 좀 한심해 보이고.

근데 가만히 보면 너 꽤 했어. 일어났고, 갈 데 갔고, 하기 싫은 연락에 답했고, 집에 돌아왔잖아. 이런 건 목록에 안 적으니까 없던 일처럼 느껴질 뿐이야. 그리고 어떤 날은 그것만으로도 벅차.

설령 정말 쉬기만 했어도 버린 시간은 아니야. 운동한 근육도 쉬는 동안 회복하잖아. 사람도 비슷해.

벤저민 프랭클린은 저녁마다 스스로에게 물었대. "오늘 내가 한 좋은 일은 뭐지?" 너도 딱 하나만 답해 봐. 동료 말 끝까지 들어준 것, 밥 챙겨 먹은 것, 그런 것도 돼. 크지 않아도 돼.

내일 또 많이 못 해도 괜찮아. 너는 한 일의 개수로 값이 매겨지는 사람이 아니야.

오늘 한 좋은 일 하나, 여기 적어줄래?""",
11: """밤에 걱정이 몰려올 때

불 끄고 누우면 시작되지. 내일 일, 돈, 그때 그 말, 몇 년 뒤까지. 아직 오지도 않은 일들이 줄을 서서 들어와.

네가 예민해서 그런 게 아니야. 밤에는 할 수 있는 게 없으니까 생각만 커져. 낮에 보면 전화 한 통이면 될 일도 새벽에는 인생이 걸린 일처럼 보여.

그래서 밤에는 풀려고 하지 말자. 미루는 거야. 종이에 걱정을 다 적고, 그 옆에 "내일 저녁 6시, 15분"이라고 써. 그 시간에만 실컷 걱정하기로 너랑 약속하는 거야. 걱정에 시간을 정해 두는 건 심리학에서 오래 써 온 방법이야.

누워서 또 떠오르면 "그건 내일 6시" 하고 넘겨. 열 번 떠오르면 열 번 넘기면 돼. 한 번에 안 되는 게 정상이야.

남은 건 밝을 때 보자. 지금은 눈 감아도 돼. 네가 잠깐 안 지켜봐도 큰일 나지 않아. 잘 자.

오늘 밤 제일 크게 들리는 걱정이 뭐야? 두고 가.""",
12: """자기 전에 3분만 해봐

힘든 하루일수록 좋았던 건 하나도 안 떠올라. 한 번 들은 싫은 소리는 밤까지 따라오는데, 맛있었던 점심은 오후면 잊히잖아.

그러니까 좋았던 건 일부러 붙잡아 둬야 남아. 자기 전에 오늘 좋았던 일 세 개를 적고, 왜 좋았는지 한 줄씩 붙여 봐. 대단한 거 아니어도 돼. 커피가 맛있었다, 내가 일찍 나와서 앉아 갔다. 그런 거면 충분해.

심리학자 셀리그먼 연구팀이 이걸 일주일 해 보게 했는데, 참여한 사람들은 그 뒤 몇 달 동안 기분이 나아진 상태를 보였대. 다만 후속 연구에선 효과가 그보다 작게 나오기도 했어. 그러니까 만능은 아니고, 3분 들여 볼 만한 정도로 생각해.

억지로 감사할 필요는 없어. 안 좋았던 하루를 좋았다고 우기라는 게 아니야. 그 안에도 괜찮았던 순간이 있었는지 한 번 보자는 거야.

정말 하나도 없었으면 "여기까지 읽음"이라고 적어. 잘 자.

오늘 좋았던 거 하나만 먼저 나눠줘.""",
13: """불합격 메일 받은 너한테

지원서 고치고, 면접 답을 혼자 중얼거려 보고, 메일함을 몇 번이나 새로고침했을 거야. 그러고 받은 게 "함께하지 못해 아쉽습니다" 몇 줄이지.

속상해해. 괜찮은 척 바로 다음 공고 열지 않아도 돼. 기다린 만큼 아픈 거야.

그 결정에는 네가 모르는 사정이 많아. 뽑는 인원, 먼저 정해 둔 조건, 그날의 우선순위. 너를 다 보고 내린 평가가 아니야. 몇 장의 서류와 몇십 분으로 사람이 다 보일 리가 없잖아.

이순신은 배가 열두 척 남짓 남았을 때 남은 것을 셌다고 전해져. 너한테도 남은 게 있어. 써 둔 지원서, 한 번 해 본 면접, 다음에 다르게 말할 수 있는 것.

오늘은 아무것도 고치지 마. 내일 지원서에서 딱 한 곳만 다듬고, 다음 갈 곳 하나만 고르자. 오늘 저녁은 맛있는 거 먹어. 너 그럴 자격 있어.

어디에 떨어졌는지 말 안 해도 돼. 속상하다 한마디만 남겨도 들을게.""",
14: """매일 하는데 안 느는 것 같지?

빠지지 않고 했는데 계속 제자리 같을 때가 있어. 옆 사람은 쑥쑥 크는 것 같고. 이게 맞는 방향인가, 나는 재능이 없나 싶지.

그 고민은 계속한 사람한테만 와. 안 했으면 제자리인지도 몰랐을 거야. 거기까지 온 거, 내가 보기엔 대단해.

느는 건 계단처럼 와. 한참 평평하다가 어느 날 갑자기 한 칸이 올라가. 평평한 동안에도 쌓이고는 있는데 눈에 안 보일 뿐이야. 『순자』에는 반걸음이 쌓이지 않으면 천 리에 갈 수 없다는 말이 있어. 한 걸음도 아니고 반걸음이야. 오늘 네가 한 게 딱 그만큼이어도 돼.

대신 확인은 하자. 오늘 결과를 사진이나 글로 남기고, 한 달 전 것을 옆에 놓아 봐. 달라진 걸 하나만 찾아. 정말 하나도 없으면 연습 방법을 조금 바꿀 때라는 신호야. 네가 모자라다는 뜻은 아니고.

조급해하지 말고 내일도 반걸음 가자.

지금 붙들고 있는 게 뭐야? 며칠째인지도 알려줘.""",
15: """머리가 너무 복잡할 때

할 일, 서운했던 말, 돈, 가족 생각이 한꺼번에 돌아가면 뭐 하나 제대로 잡히지가 않지. 그건 네가 많은 걸 혼자 들고 있어서야.

잠깐 밖에 내려놓자. 타이머를 15분 맞추고, 있었던 일과 그때 느낀 걸 그냥 써. 맞춤법, 앞뒤 순서, 다 상관없어. 욕이 나와도 돼. 아무한테도 안 보여줄 거니까.

심리학자 페니베이커는 사람들에게 며칠 동안 마음에 걸린 일을 15분씩 쓰게 했어. 감정까지 같이 쓴 사람들은 그 뒤 몇 달 동안 건강센터를 덜 찾았대. 쓰는 그날은 오히려 울적해질 수 있어서, 힘들면 멈춰도 돼. 꼭 다 꺼내야 하는 건 아니야.

15분이 길면 5분만. 다 쓰면 찢어 버려도 돼. 남기는 게 목적이 아니라 머리 밖으로 한 번 꺼내는 게 목적이야.

써 놓고 보면 "이 중에 오늘 할 수 있는 건 하나네" 할 때도 있어. 안 그래도 괜찮고. 오늘 애썼어.

머릿속에 제일 크게 자리 잡은 게 뭔지, 한 단어만 남겨줘.""",
16: """아침 실수가 아직도 생각나?

다른 일 하다가도 그 장면이 불쑥 튀어나오지. 그때 그 사람 표정, 내가 한 말. 벌써 몇 시간째 혼자 다시 보기 하고 있을 거야.

그렇게 신경 쓰는 건 네가 책임감이 있어서야. 아무렇지 않은 사람은 저녁까지 붙들고 있지 않아.

근데 열 번 돌려 봤으면 새로 알아낼 건 거의 없어. 그다음부터는 반성이 아니라 너를 계속 혼내는 거야. 그건 그만해도 돼.

공자는 잘못하고도 고치지 않는 게 진짜 잘못이라고 했어. 뒤집으면, 고치고 있으면 괜찮다는 말이지.

순서는 이렇게. 지금 고칠 수 있는 건 고치고, 사과할 일이면 짧게 사과하고, 다음에 안 그럴 방법을 한 줄 적어. "보내기 전에 첨부파일 확인" 같은 걸로. 거기까지 했으면 이 일은 끝난 거야.

사람은 다 실수해. 오늘 너만 그런 거 아니야. 이제 그 장면은 꺼도 돼.

뭐였는지 말해도 되고, 그냥 "나도 오늘" 한마디만 남겨도 돼.""",
17: """혼자 끙끙대고 있는 너한테

모른다고 하면 무능해 보일까 봐, 바쁜 사람 붙잡기 미안해서, 혼자 붙들고 있지. 그러는 사이에 시간은 가고 마음은 더 급해지고.

여기까지 혼자 해 보려고 한 거, 애쓴 거 알아. 근데 끝까지 혼자일 필요는 없어.

"이거 잘 모르겠어"는 빨리 말할수록 쉬워. 마감 전날 말하는 것보다 첫날 말하는 게 너한테도, 듣는 사람한테도 편해. 그리고 누가 너한테 10분만 봐 달라고 하면 너도 그 사람을 한심하게 보지 않잖아.

로마 황제였던 마르쿠스 아우렐리우스도 자기 노트에 도움받는 걸 부끄러워하지 말라고 적었어. 황제도 스스로한테 일러둬야 했던 거야. 어려운 게 당연해.

오늘 할 일은 세 가지. 막힌 걸 한 문장으로 정리하고, 물어볼 사람 한 명을 정하고, "10분만 같이 봐줄래?" 보내기.

도와달라고 해도 너는 여전히 괜찮은 사람이야.

혼자 붙들고 있는 게 있으면 여기서라도 먼저 말해 봐.""",
18: """작심삼일 또 할 것 같으면

시작하기도 전에 "어차피 며칠 하다 말겠지" 싶지. 그 말 하는 네 목소리가 제일 차가워.

작심삼일도 사흘은 한 거야. 하려는 마음이 있으니까 또 생각하는 거고.

자꾸 끊기는 건 꼭 의지 때문만은 아니야. "운동해야지"에는 언제, 어디서, 뭘 할지가 없어. 그러니까 매번 새로 결심해야 하고, 피곤한 날엔 그 결심이 져.

심리학자 골비처가 정리한 '만약 ○○하면 ○○한다' 방식이 있어. 때와 행동을 미리 묶어 두면 해낼 가능성이 높아진다는 거야. "만약 저녁을 먹으면, 10분 걷는다." 이렇게 한 문장만 만들어서 잘 보이는 데 붙여. 여러 개 말고 딱 하나.

넷째 날에 못 해도 망한 거 아니야. 다섯째 날에 하면 이어진 거야. 끊긴 횟수 말고 다시 한 횟수를 세자.

천 리 길도 발밑에서 시작된다잖아. 응원한다.

네 '만약 ○○하면' 문장, 댓글에 써 둘래? 써 두면 더 기억에 남아.""",
19: """이미 늦은 것 같을 때

"그때 시작했으면 지금쯤 달랐을 텐데." 그 생각을 하다 보면 오늘도 그냥 지나가. 나이를 세고, 먼저 시작한 사람들을 세고.

늦었다고 속이 쓰린 건 아직 하고 싶다는 거야. 정말 마음이 떠났으면 아프지도 않아. 그 마음이 남아 있는 게 나는 반가워.

지난 몇 년은 바꿀 수 없지만, 1년 뒤의 너한테는 오늘이 "그때"야. 그때 가서 같은 말을 안 하려면 아주 작게라도 오늘 발을 대 보면 돼.

반 고흐는 그림을 늦게 시작한 편이야. 스물일곱 무렵이었어. 동생에게 보낸 편지에 이런 뜻의 말을 남겼어. 시도할 용기도 없다면 삶이 대체 무엇이겠냐고.

거창하게 하지 말자. 하고 싶은 걸 한 줄로 적고, 첫 단계 하나만 검색하고, 이번 주에 30분을 달력에 넣어. 해 보고 아니면 그만둬도 돼. 그것도 알게 된 거니까.

늦었다고 미뤄 둔 게 뭐야? 여기 적는 것부터 시작해도 돼.""",
20: """너한테만 유독 모질게 굴 때

친구가 실수하면 "그럴 수 있지" 하면서, 네가 같은 실수를 하면 "왜 이것밖에 못 해"가 먼저 나오지. 남한테 했으면 사이가 틀어졌을 말을 너한테는 하루에도 몇 번씩 해.

그렇게 해서 버텨 온 것도 있을 거야. 스스로를 몰아야 겨우 해냈던 때도 있었겠지. 근데 오래 그러면 지쳐. 지금 네가 그런 것 같아.

일본에는 깨진 그릇을 옻칠과 금으로 이어 붙이는 긴쓰기라는 기법이 있어. 깨진 자리를 숨기지 않고 그대로 드러내. 금이 간 그릇도 다시 밥을 담고 차를 담아. 너도 흠이 있는 채로 써도 되는 사람이야.

오늘 너한테 한 모진 말을 하나 적어 봐. 그 옆에, 친구가 같은 상황이면 뭐라고 해줄지 적어. 그리고 두 번째 문장을 너한테 소리 내서 읽어 줘. 어색하겠지만 그냥 해 봐.

너도 아낌받아야 하는 사람이야. 오늘은 너 좀 봐줘.

친구한테라면 해줬을 그 말, 댓글에 남겨줄래? 읽는 다른 사람한테도 닿을 거야.""",
21: """기분이 푹 가라앉은 날

씻는 것도 큰일인 날이 있어. 답장 하나가 무겁고, 커튼도 안 걷게 되고. 그럴 수 있어. 오늘은 천천히 해도 돼.

뭘 해내라는 말은 안 할게. 다만 몸을 조금 움직이는 게 도움이 될 수 있어. 여러 연구를 모아 본 2022년 분석에서, 꾸준히 움직이는 사람들은 우울을 겪을 위험이 낮은 편이었어. 권장량의 절반만 움직여도 차이가 있었대. 운동이 모든 걸 고친다는 뜻은 아니야.

일단 신발만 신어 봐. 신었으면 동네 한 바퀴, 10분. 폰은 주머니에 넣고 하늘 한 번 보고 오면 끝이야. 현관 밖에만 나갔다 와도 잘한 거고, 못 나갔으면 창문만 열어도 돼.

키르케고르는 편지에 무엇보다 걷고 싶은 마음을 잃지 말라고 썼어.

이런 날이 2주 넘게 이어지면 그건 혼자 참을 일이 아니야. 믿는 사람이나 병원, 상담에 꼭 말해줘.

오늘 기분, 날씨처럼 한 단어로 남겨줘도 좋아.""",
22: """연락할 힘도 없는 날

사람이 없는 게 아니라 연락할 힘이 없는 날이 있지. 쌓인 메시지에 빨간 숫자만 늘고, 답하려면 괜찮은 척부터 해야 할 것 같고.

아무하고도 말하기 싫은 건 이상한 게 아니야. 그만큼 지친 거야. 그런 날은 혼자 조용히 있어도 돼.

다만 그 조용한 날이 길어지면, 다시 말 거는 게 점점 어려워져. "이제 와서 뭐라고 하지" 싶고. 근데 대부분은 네 연락을 귀찮아하지 않아. 생각보다 훨씬 반가워해.

긴 말 필요 없어. 편한 사람 한 명 떠올리고, 하늘 사진 하나나 "생각나서" 한 줄만 보내. 답장 오면 천천히 봐도 돼.

『논어』에 덕은 외롭지 않고 반드시 이웃이 있다는 말이 있어. 네가 그동안 다정했던 만큼, 너를 반길 사람이 있을 거야.

혼자 있는 게 너무 버거우면 기다리지 말고 바로 말해줘.

오늘 여기엔 점 하나만 찍고 가도 돼. 왔다 갔다는 거 알 수 있게.""",
23: """여기까지 버티느라 고생했다

하루를 마치고 누우면 잘한 것보다 못한 것부터 생각나지. 미룬 일, 삼킨 말, 마음에 안 들었던 내 모습.

근데 너 여기까지 왔어. 중간에 몇 번은 그만두고 싶었을 텐데, 그래도 아침에 일어났고 할 일 앞에 앉았잖아. 그거 당연한 거 아니야. 아무도 박수 안 쳐 줬다면 내가 칠게.

옛 농부들은 밭을 가끔 통째로 쉬게 했어. 계속 심기만 하면 땅이 힘을 잃으니까. 쉬는 해가 있어야 다음 농사가 됐어. 너도 비워 두는 시간이 있어야 해. 아무것도 안 심는 저녁이어도 괜찮아.

자기 전에 세 가지만. 오늘 잘 버틴 순간 하나 적기, 내일 할 일 딱 하나 정하기, 평소보다 30분 일찍 눕기. 다 못 하면 마지막 것만 해.

고생했다, 진짜. 내일도 한 걸음씩 가자. 잘 자.

요즘 제일 버티기 힘들었던 순간이 뭐였어? 두고 가면 읽을게.""",
}

EN = {
7: """When "lazy" turns out to be tired

You got home, but your head is still at work. You remember that message in the shower. You lie down and start sorting tomorrow.

Then the evening slips away and you call yourself lazy. A lazy person doesn't lie awake over tomorrow's work. You're tired. Holding on all day took everything, even if nobody saw it.

Try one thing tonight. Before bed, spend five minutes writing down what you have to do tomorrow, unfinished things included. In one small sleep lab study, people who wrote a to-do list fell asleep a bit faster than people who wrote about what they had already done.

Then close the notebook. That was the end of your shift. The paper can hold it until morning.

What's still on your mind? Set it down here.""",
8: """When everyone else seems ahead

Someone got promoted. Someone bought a place. Someone started the thing they always wanted. And the day that felt fine an hour ago suddenly looks small.

Don't call yourself petty for envying them. It means you want a good life too.

But you're seeing one good scene. The rejections before it and the worries at night don't get posted. If you compare all of your insides with one of their highlights, you'll lose every time.

Leave the phone and walk for ten minutes. Darwin built a path beside his house and walked it nearly every day. While you walk, think about one thing. Something of yours that you can do tomorrow.

You're not late. You're on your own road.

What did you envy lately? Something you really want might be hiding in it.""",
9: """No motivation? Flip the order

You know what needs doing and you can't lift a finger. "Pull yourself together" doesn't help on a day like this, so I won't say it.

Having no drive isn't a flaw. It happens to people who've worked too hard and to people who haven't.

We usually wait to feel like it before we move. You can try it the other way round. A very small action can pull the mood along behind it. Therapists call this behavioral activation, and studies suggest it helps people with depression.

Wash one cup. Open a window. Pick something that takes two minutes and don't ask if you want to. When it's done, name your mood in one word. It's fine if it hasn't changed.

Don't picture the whole day. Just the next two minutes.

Tell me the smallest thing you did today. I'll be glad with you.""",
10: """The day you think you did nothing

You were busy all day, and by evening you can't say what you did. The thing you meant to do is still there.

Look again. You got up. You went where you had to go. You answered the message you didn't want to answer. You made it home. None of that goes on a list, so it feels like it never happened. Some days that is already a lot.

And if you truly only rested, that wasn't wasted. Muscles recover while they rest. People are not so different.

Benjamin Franklin asked himself each evening, "What good have I done today?" Answer it once. Listening to a coworker counts. Eating a proper meal counts.

You are not worth the number of things you finished.

Will you write your one good thing here?""",
11: """When worries arrive all at once

Lights off, and it starts. Tomorrow, money, that thing you said, five years from now.

It isn't that you're too sensitive. At night there's nothing you can do, so the thoughts just grow. A thing that needs one phone call at noon looks like your whole life at 2 a.m.

So don't solve it tonight. Postpone it. Write every worry on paper, then write "tomorrow, 6 p.m., fifteen minutes" beside it. Worry all you like then. Setting a worry time is a method psychologists have used for a long time.

If it comes back in bed, say "six o'clock" and let it pass. If it comes back ten times, pass it ten times. That's normal.

The rest can wait for daylight. Nothing falls apart because you stopped watching for a while. Sleep well.

Which worry is loudest tonight? Leave it here.""",
12: """Three good things, three minutes before sleep

On a hard day nothing good comes to mind. One sharp remark follows you to bed, and the good lunch is gone by three o'clock.

So the good parts need catching. Before sleep, write three things that went well and one line on why. Small is fine. The coffee was good. You left early and got a seat.

In a study by Martin Seligman's team, people did this for a week and felt better for months afterward. Later studies found smaller effects, so it's no cure. It is worth three minutes.

You don't have to force gratitude or pretend a bad day was good. Just check whether there was one okay moment inside it.

If there really was none, write "I read to the end." Sleep well.

Share one good thing with me first.""",
13: """The day the rejection email arrives

You fixed the application, rehearsed answers alone, refreshed your inbox. Then a few lines: "We've decided not to move forward."

Be upset. You don't have to open the next posting right away. It hurts as much as you hoped.

A decision like that has reasons you can't see: headcount, conditions set in advance, that week's priorities. It isn't a full judgment of you. A few pages and a few minutes can't hold a whole person.

The Korean admiral Yi Sun-sin, down to about twelve ships, is said to have counted what was left. You have things left too. A written application. An interview you've now done once.

Fix nothing today. Tomorrow, improve one part and choose one place. Tonight, eat something good.

You don't have to say where. "That hurt" is enough.""",
14: """Showing up daily but not improving?

You haven't skipped, and nothing seems to move. Others look like they're flying. You wonder if you lack talent.

Only people who keep going get to ask that. You've been showing up.

Progress often comes like stairs. Flat for a long time, then suddenly one step up. Something is piling up on the flat part even when you can't see it. Xunzi wrote that without piling up half-steps you can't reach a thousand li. Not full steps. Half.

Still, do check. Save today's work and put it beside last month's. Find one difference. If there truly is none, it may be time to change how you practice. That says nothing bad about you.

Another half-step tomorrow.

What are you working on, and for how long now?""",
15: """Mind too full? Write for 15 minutes

Tasks, a remark that stung, money, family, all spinning at once. You can't get hold of any of it. You're carrying a lot alone.

Set it down outside your head. Set a timer for fifteen minutes and write what happened and how it felt. Spelling and order don't matter. Nobody will read it.

The psychologist James Pennebaker had people write about something troubling for fifteen minutes on a few days. Those who wrote about their feelings too visited the health center less in the months after. You might feel lower right after writing, so stop if it gets too heavy.

Too long? Do five. Tear it up when you're done. The point is getting it out once.

What takes up the most room right now? One word is enough.""",
16: """When one mistake eats the whole day

You're doing something else and the scene pops up again. Their face. What you said. You've been replaying it for hours.

You keep at it because you're responsible. Someone who didn't care would have dropped it by lunch.

But after ten replays there's little left to learn. From there on it isn't reflection, it's punishment. You can stop.

Confucius said that making a mistake and not correcting it is the real mistake. Turned around: if you're correcting it, you're all right.

Fix what can be fixed. Apologize briefly if it's needed. Write one line for next time, like "check the attachment before sending." Then it's closed.

Everyone slips. You're not the only one today.

Say what it was, or just "me too."
""",
17: """To the one struggling alone

You don't want to look like you don't know. You don't want to bother someone busy. So you keep holding it, and the clock keeps going.

I know you tried. You don't have to stay alone with it to the end.

"I'm not sure about this" is easiest to say early. Day one is kinder than the night before the deadline, for you and for them. And if someone asked you for ten minutes, you wouldn't think less of them.

Marcus Aurelius, a Roman emperor, wrote in his own notebook not to be ashamed of being helped. Even an emperor had to remind himself.

Put the problem in one sentence. Choose one person. Send "Can you look with me for ten minutes?"

Say it here first if that's easier.""",
18: """An if-then plan for habits that fade

Before you even start you're thinking "I'll quit in a few days anyway."

Three days is still three days. And you're thinking about it again because you still want it.

It isn't always willpower. "I should exercise" has no time, place or action in it, so you have to decide all over again each day, and on tired days the decision loses.

The psychologist Peter Gollwitzer studied if-then plans: tie a moment to an action in advance and follow-through gets more likely. "If I finish dinner, I walk for ten minutes." Write one sentence, just one, and put it where you'll see it.

Missed day four? Do day five. Count how often you came back.

Write your if-then sentence below. Writing it helps it stick.""",
19: """When it feels too late

"If I had started then, things would be different." And while you think it, today goes by too.

It stings because you still want it. If you had truly let go, it wouldn't hurt.

You can't change the past years. But to you a year from now, today is "then."

Van Gogh started painting fairly late, around twenty-seven. In a letter to his brother he asked, in effect, what life would be without the courage to attempt anything.

Keep it small. Write what you want in one line, look up just the first step, and put thirty minutes in this week's calendar. If it turns out not to be for you, now you know.

What did you shelve as too late? Writing it here can be the start.""",
20: """If you're only harsh with yourself

A friend slips and you say "that happens." You make the same slip and it's "is that all you can do?" You say things to yourself that would end a friendship.

Maybe pushing yourself is how you got through some things. Done long enough, it wears you out.

In Japan there is kintsugi, mending broken pottery with lacquer and gold. The break stays visible, and the bowl goes back into use. You can be used and loved with your cracks too.

Write down one harsh thing you told yourself today. Beside it, write what you'd tell a friend in the same spot. Then read the second one aloud to yourself. It'll feel odd. Do it anyway.

You deserve care too.

Leave the kinder sentence below. It may reach someone else.""",
21: """Low mood? Try a ten-minute walk

Some days a shower is a lot. One reply feels heavy and the curtains stay shut. That happens. Go slowly.

I won't ask you to achieve anything. Moving a little may help. A 2022 analysis pooling many studies found that people who moved regularly had a lower risk of depression, with a difference even at half the recommended amount. It doesn't mean exercise fixes everything.

Just put your shoes on. Then ten minutes around the block, phone in your pocket, one look at the sky. Stepping outside the door counts. If you can't, open a window.

Kierkegaard wrote in a letter: above all, don't lose your desire to walk.

If days like this go on for more than two weeks, please don't carry it alone. Tell someone you trust, a doctor or a counselor.

Leave today's mood as one word, like a weather report.""",
22: """No energy even to text?

It isn't that there's no one. You just have nothing left to reach out with. The unread number keeps growing, and answering seems to require acting fine first.

Not wanting to talk to anyone isn't strange. You're worn out. It's okay to be quiet.

But the longer the quiet, the harder it gets to start again. Still, most people aren't bothered to hear from you. They're happier than you'd guess.

No long message needed. Think of one easy person and send a photo of the sky, or "you crossed my mind." Read the reply whenever.

Confucius said virtue is never left alone; it will have neighbors. The kindness you've shown is somewhere.

If being alone feels like too much, don't wait. Tell someone now.

You can leave just a dot here, so we know you came by.""",
23: """To you, who made it this far

The day ends and the misses come first. What you put off, what you swallowed, the version of you that you didn't like.

But you're here. You probably wanted to quit a few times, and you still got up and sat down in front of the work. That isn't nothing. If no one clapped, I will.

Farmers used to leave a field empty for a season. Planting without a break wears the soil out. You need some unplanted time too. An evening where nothing grows is fine.

Before bed: write one moment you held up well, pick one task for tomorrow, and lie down thirty minutes early. If that's too much, just do the last one.

You did well. Really. Sleep well.

What was hardest to get through lately? Leave it and I'll read it.""",
}

assert set(KO) == set(EN) == set(range(7, 24))
for (no, lang, n), text in FIX.items():
    data["posts"][no - 1][lang][n] = text
for no in KO:
    p = data["posts"][no - 1]
    caps = {}
    for lang, src in (("ko", KO), ("en", EN)):
        body = src[no].strip()
        if no == 23:  # 표지를 바꾼 글은 캡션 첫 줄도 표지와 같아야 게시 여부를 알 수 있음
            assert body.startswith(p[lang][0])
        parts = [body, END[lang]]
        if p["type"] == "method" or no in (11, 22):
            parts.append(data[lang]["help"])
        caps[lang] = "\n\n".join(parts + [TAGS[lang]])
    p["caption"] = caps
(ROOT / "posts.json").write_text(json.dumps(data, ensure_ascii=False, indent=1))
post.check(data)

jobs = [(render.page(lang, data[lang], data["posts"][no - 1], n), render.ROOT / "images" / lang / f"{no:02d}-{n + 1}.jpg")
        for no, lang, n in FIX]
for job in jobs:
    render.shoot(job)
print("다시 그린 장", len(jobs))
print(data["ko"]["help"], "|", data["en"]["help"])
