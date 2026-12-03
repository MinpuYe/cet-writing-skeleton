# -*- coding: utf-8 -*-
"""生成 49 道真题的模板套用网站（单文件 HTML）"""
import json, re, pathlib

_zg = {}
exec(pathlib.Path(__file__).with_name("zfill.py").read_text(encoding="utf-8"), _zg)
ZMAP = _zg["ZMAP"]
_pg = {}
exec(pathlib.Path(__file__).with_name("prompts.py").read_text(encoding="utf-8"), _pg)
PROMPTS = _pg["PROMPTS"]
from zh_all import ZH4 as _ZH4
PROMPTS_ZH = dict(_ZH4)
PROMPTS_ZH.update(_pg.get("PROMPTS_ZH", {}))
PAPERFIX = _pg["PAPERFIX"]

def fixpaper(y, p):
    return PAPERFIX.get((y, p), p)

# 卷次更正后，中文填词表按同一规则重挂键，避免主题与卷次错位
_z2 = {}
for _k, _v in ZMAP.items():
    _y, _p = _k.split("|")
    _z2["%s|%s" % (_y, fixpaper(_y, _p))] = _v
ZMAP = _z2

WS = pathlib.Path(__file__).resolve().parent

# ---------------- 英文模板（顺滑版 v2） ----------------
A_P1 = "What looks like a question about {N1} is really a question about {N2}. It is less a test of will than a test of arrangement."
A_P2 = "The part people point to is {N3}. That is the easy thing to see, and it is where most advice stops. What it misses is the cost somebody else carries: {N4}. Closing it takes habit, not resolve: a resolve lasts a week, a habit lasts a term."
A_P2E = "The part people point to is {N3}. I saw it last term: {N8}. What it misses is the cost somebody else carries: {N4}. Closing it takes habit, not resolve: a resolve lasts a week, a habit lasts a term."
A_P3 = "The remedy is not a new slogan but three arrangements: {N5}, {N6}, and {N7}. None of them needs much money, and each fits into an ordinary week. Put that way, the argument about {N1} stops being a test of will and becomes something a timetable can settle."
A7_P1 = "What looks like a question about {N1} is really a question about {N2}. What matters is not the first try but the habit it leaves behind."
# 六级用：同一句加一条收尾，把 167 词的四级句子拉到 170 以上（六级上限 200，空间够）
A6_P1 = "What looks like a question about {N1} is really a question about {N2}. It is less a test of will than a test of arrangement, and arrangements can be written down."
A7_P2 = "The part people point to is {N3}. That is the easy thing to see, and nobody would want to give it up. What it can hide is the cost somebody else carries: {N4}. Closing it takes habit, not resolve: a burst of effort lasts a week, a habit lasts a term."
A7_P2E = "The part people point to is {N3}. I saw it last term: {N8}. What it can hide is the cost somebody else carries: {N4}. Closing it takes habit, not resolve: a burst of effort lasts a week, a habit lasts a term."
A7_P3 = "Its value is not a slogan but three habits: {N5}, {N6}, and {N7}. None of them needs much money, and each fits into an ordinary week. Put that way, the argument about {N1} is no longer about one good week but about the habit."

# 处境型（挑战／关系／变化）：结尾换成"可以计划"，不说"价值观之争"
S_P3 = "The remedy is not a new slogan but three arrangements: {N5}, {N6}, and {N7}. None of them needs much money, and each fits into an ordinary week. Put that way, the argument about {N1} stops being something people complain about and becomes something they can plan."
# 二选一：三条改成三个检验
C_P2 = "The part people point to is {N3}. That is the easy thing to see, and it is where most advice stops. What it misses is the cost somebody else carries: {N4}. Between a choice that looks brave in June and one that still works three years later, only the second is worth defending."
C_P2E = "The part people point to is {N3}. I saw it last term: {N8}. What it misses is the cost somebody else carries: {N4}. Between a choice that looks brave in June and one that still works three years later, only the second is worth defending."
C_P3 = "I would take the second, and the reason is arithmetic rather than courage. The decision needs three tests: {N5}, {N6}, and {N7}. Each can be answered before the term ends. Put that way, the choice about {N1} stops being a bet on luck and becomes three questions you can answer."

B_OPEN = {"proposal": "The purpose of this submission is to set out {N8}. It rests on one observation: {N9}.",
          "submission": "The purpose of this submission is to set out {N8}. It rests on one observation: {N9}.",
          "report": "The purpose of this report is to set out {N8}. It rests on one observation: {N9}.",
          "letter": "I am writing to set out {N8}. It rests on one observation: {N9}.",
          "apply": "I am writing to apply for {N8}. It rests on one observation: {N9}."}
B_BODY = "Two arrangements would make the difference: {N10}, and {N11}. Neither costs much, and both depend on {N12} rather than on goodwill. They would run through the coming term and involve students from every year, so that the change does not end with the first week."
SUBMIT = """What I would write about is {N8}. Nobody arranged it, and at the time it did not look like anything worth putting in a newspaper.

The details still come back, though not in order. {N10} {N11} What I remember are small things: a door left open, a name never asked for. What stayed with me is not the thing itself but {N12}.

Looking back, {N9}. That is why I am sending this: {N13}. If the paper wants a reason, that is the whole of it."""

SUBMIT_Z = """我想写的，是{N8}。它没有人安排，当时也不像值得写进报纸的事。

细节现在还能回来，只是不按顺序。{N10} {N11} 记住的都是小事：一扇没关的门，一个从没问过的名字。留下来的不是那件事本身，而是{N12}。

回头看，{N9}。这也是我写这篇的原因：{N13}。如果校报需要一个理由，全部理由就在这里。"""

SUBMIT_E = """What I would write about is {N8}. It began as an ordinary Sunday, and at eight in the morning nobody could tell what it was going to become.

By the end the details had arranged themselves. {N10} {N11} What I remember are small things: a cup of water handed over, a name shouted at the finish line. What stayed with me is not the race itself but {N12}.

Looking back, {N9}. That is why I am sending this: {N13}. If the paper wants a reason, that is the whole of it."""

SUBMIT_ZE = """我想写的，是{N8}。它开始的时候只是一个普通的星期天，早上八点谁也看不出它会变成什么。

到结束时，细节自己排好了顺序。{N10} {N11} 记住的都是小事：递过来的一杯水，终点线前被喊出的名字。留下来的不是那场比赛本身，而是{N12}。

回头看，{N9}。这也是我写这篇的原因：{N13}。如果校报需要一个理由，全部理由就在这里。"""

B_TAIL = "Nothing here requires a new building or a new budget line. What is proposed is not a campaign but a timetable, and a timetable is dull in the way that lasts. The point is not to ask for more, but to ask for it to be written down. We would welcome any suggestion that would make {N13} easier."

LETTER_REC = """Dear {NAME},

You asked me about {N8}. My answer is short: {N9}.

What makes it work is not the brochure but two things: {N10}, and {N11}. Neither costs much, and both come down to {N12} rather than to good intentions.

The one thing to settle before you go is {N13}. I can help with that, and I would rather you asked me now than found out in the first week. I would not send you somewhere I have not been myself. Two friends took that advice last year, and neither has thought about moving since. If you want, I can write to the school before you arrive. Write when you have decided.

Yours,
Li Ming"""

LETTER_APPLY = """Dear Sir or Madam,

I am writing to apply for {N8}. My reason is short: {N9}.

Two things in my plan are worth setting out: {N10}, and {N11}. Neither is expensive, and both depend on {N12} rather than on enthusiasm.

The part I am still learning is {N13}, and I would rather learn it under your guidance than on my own. I have taught in a summer camp for two years, and I know how long a morning can be. I am free from the first week of July to the end of August, and I would be glad to answer any question before the term starts.

Yours sincerely,
Li Ming"""

THANKS = """Dear {NAME},

I am writing to thank you for {N8}. Looking back, I can see that {N9}, and that is not a small thing.

What I remember is not the money but {N10}, and {N11}. Neither was ever announced; both were simply there, in the timetable of your week.

I have started to notice the same things in my own week now, and I would rather learn them from you than from anyone else. I am not going to say that I will repay you, because that is not how this works. What I can do is {N12}, and that is the part I can actually arrange, starting this week.

Yours,
Li Ming"""

AD_TECH = """For sale: a {N1}

If you are looking for a {N1} this term, here is one worth a look. I bought it in {N2} and used it only for {N3}, so both the body and the battery are still in good condition.

What you get: {N4}, {N5}, and {N6}. What it costs: {N7}, about half of the shop price. I am selling it because I am graduating, not because anything is wrong with it.

It has never been repaired, and it has never needed to be. The screen has no scratches, the keyboard is clean, and I can show you the receipt from the shop. You are welcome to test it for as long as you want before you decide.

{TAIL}"""

AD_BIKE = """For sale: a {N1}

If you are looking for a {N1} to get to class this term, here is one worth a look. I bought it in {N2} and used it only for {N3}, so the frame and the gears are still in good condition.

What you get: {N4}, {N5}, and {N6}. What it costs: {N7}, about half of the shop price. I am selling it because I am graduating, not because anything is wrong with it.

It has never needed a repair, and the brakes were replaced in March. The tyres still have tread on them, and I can show you the receipt from the shop. You are welcome to ride it round the car park before you decide.

{TAIL}"""

AD_BOOK = """For sale: a {N1}

If you are looking for a {N1} for next term, this is a set worth a look. I bought them in {N2} and used them only for {N3}, so the pages are still clean.

What you get: {N4}, {N5}, and {N6}. What it costs: {N7}, about half of the shop price. I am selling them because I am graduating, not because anything is wrong with them.

No page is torn and there is almost no writing in the margins. What I did write is in pencil, so it rubs out, and I can show you the receipt from the bookshop. You are welcome to look through them before you decide.

{TAIL}"""

NEWS = """Students Visit {T1}

Last Saturday, about forty students from our university visited {N1}, a trip organized by the Student Union. They left at eight in the morning and returned before dinner.

During the visit, the students {N2}. They also {N3}, which many of them had never done before. According to Li Ming, the organizer, the trip was meant to {N4}.

{GIFT} {WHO} said it was the first visit of its kind this year, and asked whether the students could come once more before the term ends.

The Student Union plans to {N5}, and students who are interested can sign up at the office before the end of this month."""

# ---------------- 中文模板 ----------------
A_Z1 = "看起来是一个关于{1}的问题，其实是关于{2}的问题。它不像意志的考验，更像安排的考验。"
A_Z2 = "大家最先指着的是{3}。它摆在明面上，而多数建议也就停在这里。它漏掉的是别人替我们承担的那一份代价：{4}。要补上这一块，靠的是习惯，不是决心：决心撑一周，习惯撑一学期。"
A_Z2E = "大家最先指着的是{3}。我上学期就见过：{8}。它漏掉的是别人替我们承担的那一份代价：{4}。要补上这一块，靠的是习惯，不是决心：决心撑一周，习惯撑一学期。"
A_Z3 = "解法不是一句新口号，而是三处安排：{5}、{6}、{7}。它们都不太花钱，而且每一处都能放进普通的一周里。这样看，关于{1}的争论就不再是意志的考验，而变成时间表上能解决的事。"
A7_Z3 = "它的价值不是一句口号，而是三个习惯：{5}、{6}、{7}。它们都不太花钱，而且每一个都能装进普通的一周里。这样看，关于{1}的争论就不再是“这一周做得好不好”，而是“留下哪个习惯”。"
S_Z3 = "解法不是一句新口号，而是三处安排：{5}、{6}、{7}。它们都不太花钱，而且每一处都能放进普通的一周里。这样看，关于{1}的事就不再只是大家的抱怨，而变成可以计划的事。"
C_Z3 = "我会选后者，理由是算账，不是勇气。这个决定需要三个检验：{5}、{6}、{7}。每一条都能在这个学期结束前回答。这样看，关于{1}的选择就不再是赌运气，而是三个可以回答的问题。"
B_ZOPEN = {"proposal": "这份提案要说明的是{N8}。它基于一个观察：{N9}。",
           "submission": "这份投稿要说明的是{N8}。它基于一个观察：{N9}。",
           "report": "这份报告要说明的是{N8}。它基于一个观察：{N9}。",
           "letter": "我写这封信是想说明{N8}。它基于一个观察：{N9}。",
           "apply": "我写这封信是想申请{N8}。它基于一个观察：{N9}。"}
B_ZBODY = "有两处安排能带来改变：{N10}，以及{N11}。两者都不贵，而且都取决于{N12}，而不是取决于善意。它们会贯穿下个学期，覆盖各个年级的学生，这样变化不会在第一周就结束。"
B_ZTAIL = "这里不需要一栋新楼，也不需要一笔新预算。要提的不是一场活动，而是一张课表；课表很枯燥，而枯燥正是能留下来的那种东西。重点不是多要一点，而是要求把它写下来。我们也欢迎任何能让{N13}更容易的建议。"
LETTER_REC_Z = """{NAME}：

你问过我{N8}。我的回答很短：{N9}。

真正起作用的不是宣传册，而是两件事：{N10}，还有{N11}。这两样都不贵，而且都取决于{N12}，不是取决于好心。

去之前唯一值得先办的是{N13}。这件事我可以帮你，与其让你第一周自己撞上，不如现在就问我。我自己没去过的地方，不会推荐给你。去年有两个朋友听了这个建议，谁都没再想过换地方。你愿意的话，你到之前我可以先给学校写封信。定了就写信告诉我。

此致
李明"""

LETTER_APPLY_Z = """尊敬的老师：

我写这封信是想申请{N8}。理由很短：{N9}。

计划里有两件事值得说明：{N10}，还有{N11}。这两样都不贵，而且都取决于{N12}，不是取决于热情。

我还在学的是{N13}，与其自己摸索，我更希望在您的指导下学。我在夏令营教过两年，知道一个上午有多长。七月第一周到八月底我都有空，开始之前，任何问题我都愿意回答。

此致
李明"""

THANKS_Z = """{NAME}：

我写这封信，是想谢谢你们给过我{N8}。回头看，我能看见{N9}，而这不是一件小事。

我记得的不是那些钱，而是{N10}，还有{N11}。这两件事从来没有人宣布过，它们就那样一直在，在你们一周的时间表里。

我现在在自己的那一周里，也开始注意到同样的事情，而这些事我更愿意跟你们学，而不是跟别人学。我不打算说“我以后会还给你们”，因为这件事不是这么算的。我能做的是{N12}，而这一部分，是我真的可以安排的，从这个星期就开始。

此致
李明"""
AD_TECH_Z = """标题：出售{N1}

如果你这学期正在找{N1}，这台值得看一眼。我在{N2}买的，只用来{N3}，所以机身与电池都还好。

你能得到的是：{N4}、{N5}、{N6}。价格是{N7}，大约是店里的一半。我卖它是因为要毕业，不是因为它有毛病。

它没修过，也一直不需要修。屏幕没有划痕，键盘很干净，店里的收据我也留着。你可以随便试，试到放心再决定。

{TAIL}"""

AD_BIKE_Z = """标题：出售{N1}

如果你这学期需要{N1}上课用，这辆值得看一眼。我在{N2}买的，只用来{N3}，所以车架和变速都还好。

你能得到的是：{N4}、{N5}、{N6}。价格是{N7}，大约是店里的一半。我卖它是因为要毕业，不是因为它有毛病。

它没大修过，刹车是三月换的。轮胎还有纹，店里的收据我也留着。你可以在楼下车场骑一圈再决定。

{TAIL}"""

AD_BOOK_Z = """标题：出售{N1}

如果你下学期要用{N1}，这套值得看一眼。我在{N2}买的，只用了{N3}，所以书页还干净。

你能得到的是：{N4}、{N5}、{N6}。价格是{N7}，大约是店里的一半。我卖它是因为要毕业，不是因为书有毛病。

没有撕页，页边几乎没有字。我写的那点也是铅笔，能擦掉，书店的收据我也留着。你可以翻过再决定。

{TAIL}"""

NEWS_Z = """标题：学生参观{N1}

上周六，我校约四十名学生参观了{N1}，此行由学生会组织。他们上午八点出发，晚饭前返回。

参观期间，同学们{N2}。他们还{N3}，这是很多人以前从未做过的。据组织者李明说，此行的目的是{N4}。

{GIFT}{WHO}说，这是今年第一次有这样的来访，并问能不能在放假前再来一次。

学生会计划{N5}，有兴趣的同学可在月底前到办公室报名。"""

# ---------------- 数据：49 道 ----------------
# kind: A / A7 / proposal / submission / report / letter / apply / thanks / ad / news
D = []
def add(y, p, cn, en, typ, kind, f, name=None, tail=None, open_s=None, zn=None, ztail=None):
    D.append(dict(y=y, p=p, cn=cn, en=en, typ=typ, kind=kind, f=f, name=name, tail=tail, open=open_s, zn=zn, ztail=ztail))

# 2016.6
add("2016.6","卷一","写信感谢父母或家人","a letter of thanks to your parents","应用文·感谢信","thanks",
    dict(N8="seven years of school fees and a lift at six in the morning", N9="neither of you ever bought anything for yourself that year",
         N10="the light in the kitchen at five thirty", N11="the way you never asked what my marks were",
         N12="call home on Sunday without being reminded"), name="Mum and Dad", zn="爸爸妈妈")
add("2016.6","卷二","写信感谢中学老师","a letter of thanks to one of your school teachers","应用文·感谢信","thanks",
    dict(N8="three years of after-class answers", N9="you stayed behind every Thursday and nobody paid you for it",
         N10="the red pen marks on my compositions", N11="the sentence you said when I wanted to give up physics",
         N12="send you one honest letter every term"), name="Mr Wang", zn="王老师")
# 2016.12
add("2016.12","卷一","毕业选择：就业还是考研","to take a job or go to graduate school","观点·二选一","A",
    dict(N1="a job or graduate school", N2="which failure you could survive",
         N3="the salary the first offer brings", N4="the three years that cannot be recovered",
         N5="a reading list finished before June", N6="a supervisor who answers emails",
         N7="a monthly amount you can live on"))
add("2016.12","卷二","毕业选择：国企还是合资企业","a state-owned firm or a joint venture","观点·二选一","A",
    dict(N1="the two offers on the table", N2="what training you are buying",
         N3="the stability of the state-owned firm", N4="the years spent learning one narrow job",
         N5="a written description of the daily work", N6="the name of the manager you would report to", N7="one talk with someone who left"))
add("2016.12","卷三","毕业选择：就业还是创业","to take a job or start your own business","观点·二选一","A",
    dict(N1="a job or a business of your own", N2="which failure you could survive",
         N3="a salary on the tenth", N4="the three years that cannot be recovered",
         N5="save three months before you start", N6="one thing sold to real customers",
         N7="a date next June"))
# 2017.6 广告
add("2017.6","卷一","校园网卖二手电脑","an advertisement for a used computer","广告","ad",
    dict(N1="laptop", N2="2022", N3="writing and online classes",
         N4="an i7 processor and 16 GB of memory", N5="a battery that still lasts six hours", N6="the charger and a sleeve",
         N7="1,800 yuan"),
    tail="It can be seen any afternoon this week. Call 138-0000-0000, or leave a message and I will bring it to your dorm.",
    ztail="这周任意下午都可以来看。电话 138-0000-0000，或者留个言，我给你送到宿舍。")
add("2017.6","卷二","卖二手自行车","an advertisement for a used bicycle","广告","ad",
    dict(N1="bicycle", N2="last spring", N3="riding to the lab and back",
         N4="an aluminium frame that weighs almost nothing", N5="gears that still shift cleanly", N6="a lock and a pump",
         N7="260 yuan"),
    tail="It is parked outside Building 7. Call 138-0000-0000, or come and look at it any evening.",
    ztail="车停在七栋楼下。电话 138-0000-0000，或者傍晚过来自己看。")
add("2017.6","卷三","卖用过的课程书","an advertisement for used course books","广告","ad",
    dict(N1="set of course books", N2="last September", N3="one term of CET-4 preparation",
         N4="twelve books with almost no notes in them", N5="the answer keys and the audio files", N6="a list of the pages I actually used",
         N7="80 yuan for the set"),
    tail="They are in a box outside Room 302. Call 138-0000-0000 and I will carry them downstairs.",
    ztail="书在 302 门外的箱子里。电话 138-0000-0000，我给你搬下楼。")
# 2017.12 关系
add("2017.12","卷一","如何处理父母与孩子的关系","the relationship between parents and children","措施·关系","A",
    dict(N1="the gap between parents and children", N2="the ten minutes a week they talk",
         N3="the money parents spend on a child", N4="the sentence neither of them ever says",
         N5="a Sunday call that is not about money", N6="one meal cooked together each week", N7="a rule that advice is asked for first"))
add("2017.12","卷二","如何处理师生关系","the relationship between teachers and students","措施·关系","A",
    dict(N1="the distance between teachers and students", N2="the questions that never reach the office",
         N3="the marks a teacher gives", N4="the student who stops asking in week three",
         N5="ten minutes of every seminar kept for questions", N6="an office hour printed on the door", N7="one email a week that gets a reply"))
add("2017.12","卷三","如何处理医患关系","the relationship between doctors and patients","措施·关系","A",
    dict(N1="the distance between doctors and patients", N2="how much a patient actually understands",
         N3="the skill of the doctor", N4="the instruction nobody dares to ask about",
         N5="five minutes of explanation before the prescription", N6="a sheet written in plain language", N7="one number that answers after discharge"))
# 2018.6
add("2018.6","卷一","阅读能力的重要性与培养","the importance of reading ability and how to develop it","重要性+措施","A",
    dict(N1="reading ability", N2="what a student can do with a page of argument",
         N3="the student who finishes a book in a week", N4="the reading habit that never starts",
         N5="twenty minutes of a paper book before sleep", N6="one long article a week, read with a pen", N7="a cheap second-hand shelf in every dorm"))
add("2018.6","卷二","写作能力的重要性与培养","the importance of writing ability and how to develop it","重要性+措施","A",
    dict(N1="writing ability", N2="what a student can put on one page",
         N3="the essay written the night before", N4="the argument that never gets made clearly",
         N5="one page a week, written by hand", N6="a paragraph rewritten until it is short", N7="a folder of marked drafts kept for a term"))
add("2018.6","卷三","口语能力的重要性与培养","the importance of speaking ability and how to develop it","重要性+措施","A",
    dict(N1="speaking ability", N2="what a student can say without a script",
         N3="the presentation read from a screen", N4="the interview that ends in silence",
         N5="five minutes of speaking in every class", N6="one recording a week, played back once", N7="a partner who answers in English"))
# 2018.12 挑战
add("2018.12","卷一","在大城市生活的挑战","the challenges of living in a big city","挑战","A",
    dict(N1="living in a big city", N2="the hours a day it quietly takes",
         N3="the salary the city pays", N4="the friend you stop calling",
         N5="a room within walking distance", N6="one evening a week with no commute", N7="a budget that pays the rent first"))
add("2018.12","卷二","出国留学的挑战","the challenges of studying abroad","挑战","A",
    dict(N1="studying abroad", N2="who you are when nobody knows you",
         N3="the degree at the end of it", N4="the year of listening without speaking",
         N5="a call home every Sunday", N6="one local friend rather than ten classmates", N7="a written plan for the first month"))
add("2018.12","卷三","毕业后开始职业生涯的挑战","the challenges of starting a career","挑战","A",
    dict(N1="starting a career after graduation", N2="what you are really being paid to learn",
         N3="the title on the offer letter", N4="the two years spent on one small task",
         N5="a manager who explains the work", N6="one skill practised until it is boring", N7="a note of what you did each week"))
# 2019.6 新闻稿
add("2019.6","卷一","参观农场","a news report on a visit to a local farm","新闻稿","news",
    dict(N1="a local farm", N2="picked vegetables and weighed them", N3="milked a cow by hand",
         N4="show where food actually comes from", N5="organize two more visits in the spring term"))
add("2019.6","卷二","参观希望小学","a news report on a visit to a village school","新闻稿","news",
    dict(N1="a village primary school", N2="taught English songs and simple games", N3="repaired the bookshelves in two classrooms",
         N4="give the children one more reason to like school", N5="send twelve volunteers there every other week"))
add("2019.6","卷三","参观敬老院","a news report on a visit to a nursing home","新闻稿","news",
    dict(N1="a nursing home near the campus", N2="cleaned the rooms and sorted the medicines", N3="sat with the residents and listened",
         N4="bring a quiet afternoon to people who have few visitors", N5="make the visit a monthly arrangement"))
# 2019.12 推荐信
add("2019.12","卷一","给外国朋友推荐学中文的地方","recommend a place to learn Chinese","应用文·推荐信","letter",
    dict(N8="the best place in China to start learning Chinese", N9="a beginner needs somewhere to speak, not just somewhere to listen",
         N10="a language school with classes of eight", N11="a canteen where nobody switches to English",
         N12="the hour you spend there every day", N13="finding someone to practise with"),
    name="Bob", open_s="letter", zn="鲍勃")
add("2019.12","卷二","推荐一所大学","recommend a university","应用文·推荐信","letter",
    dict(N8="one university where you can study Chinese seriously", N9="a language is learned in the corridors, not only in class",
         N10="a Chinese programme with weekly one-to-one hours", N11="a dormitory with local students on the same floor",
         N12="the timetable rather than the brochure", N13="getting a straight answer about the fees"),
    name="Mike", open_s="letter", zn="迈克")
add("2019.12","卷三","给要来中国教书的外国朋友推荐一座城市","recommend a city for a friend who will teach English in China","应用文·推荐信","letter",
    dict(N8="the best city in China for a first teaching job", N9="a new teacher needs colleagues more than a classroom",
         N10="a school where each class has a Chinese co-teacher", N11="a neighbourhood where nobody speaks English",
         N12="the hour you prepare each evening", N13="sorting out the visa paperwork"),
    name="Jack", open_s="letter", zn="杰克")
# 2020.7 / 2020.9 说明·好处（给了开头句）
add("2020.7","卷一","翻译 App 的使用","the use of translation apps","说明·好处","A7",
    dict(N1="translation apps", N2="whether we still read the sentence ourselves",
         N3="the menu a traveller can read in seconds", N4="the sentence that never gets understood",
         N5="a phrase checked in a dictionary afterwards", N6="one paragraph a day read without help", N7="writing the answer before checking it"),
    open_s="The use of translation apps is becoming increasingly popular.")
add("2020.9","卷一","在线词典","online dictionaries","说明·好处","A7",
    dict(N1="online dictionaries", N2="whether a word is ever really learned",
         N3="the definition that appears in half a second", N4="the word looked up five times",
         N5="one word a day written into a sentence", N6="a paper dictionary opened once a week", N7="a list of the words you looked up"),
    open_s="Online dictionaries are becoming increasingly popular.")
add("2020.9","卷二","课堂上的 PPT","the use of PowerPoint in class","说明·好处","A7",
    dict(N1="PowerPoint in class", N2="where the attention in a lecture goes",
         N3="the slide you can download", N4="the page nobody writes any more",
         N5="one slide with one question", N6="ten minutes of class with the screen off", N7="a handout that leaves space for writing"),
    open_s="The use of PowerPoint is becoming increasingly popular in class.")
add("2020.9","卷三","在线图书馆","online libraries","说明·好处","A7",
    dict(N1="online libraries", N2="what a library is actually for",
         N3="the book that appears in a minute", N4="the shelf you never walk past",
         N5="one hour a week in the reading room", N6="a list of what you borrowed last term", N7="a rule that the last chapter is read on paper"),
    open_s="Online libraries are becoming increasingly popular.")
# 2020.12 变化
add("2020.12","卷一","教育方式的变化","Changes in the Way of Education","变化","A",
    dict(N1="the way we are taught", N2="where a student's attention actually goes",
         N3="the lecture that can now be watched twice", N4="the hour of class in which nobody asks anything",
         N5="a recorded lecture, watched at half speed", N6="one question posted online before each class", N7="ten minutes of seminar on that question"))
add("2020.12","卷二","交通方式的变化","Changes in the Way of Transportation","变化","A",
    dict(N1="the way we get to class", N2="the minutes it used to take",
         N3="the app that finds a bike in a minute", N4="the walk that used to be part of the day",
         N5="one day a week on foot", N6="a bus every eight minutes", N7="a route planned the night before"))
add("2020.12","卷三","沟通方式的变化","Changes in the Way of Communication","变化","A",
    dict(N1="the way we talk to each other", N2="how much of a conversation survives",
         N3="the reply that arrives in ten seconds", N4="the conversation that ends in an emoji",
         N5="one call a week instead of messages", N6="a meal with the phones in another room", N7="a letter written once a term"))
# 2021.6 是否
add("2021.6","卷一","人们是否对科技上瘾","Are people becoming addicted to technology?","观点·是否","A",
    dict(N1="our use of technology", N2="the hours we no longer choose",
         N3="the two hours the phone reports back", N4="the evening that ends without one uninterrupted thought",
         N5="a charging cable that lives in another room", N6="one meal a day with the phone face down", N7="a screen-time report read once a week"))
add("2021.6","卷二","科技是否让人变懒","Is technology making people lazy?","观点·是否","A",
    dict(N1="what technology does to our patience", N2="the effort we are no longer asked for",
         N3="the direction found in three seconds", N4="the map you can no longer read",
         N5="one journey planned without a phone", N6="a sum done by hand before the calculator", N7="a day with the shortcuts off"))
add("2021.6","卷三","暴力游戏是否导致暴力","Do violent video games lead to violence?","观点·是否","A",
    dict(N1="violent video games", N2="what we are actually arguing about",
         N3="the anger a player feels after an hour", N4="the line between the screen and the street",
         N5="a rating label read before the purchase", N6="one hour of play, then one hour outside", N7="a conversation about what the game rewards"))
# 2021.12 提案 / 报告
add("2021.12","卷一","提案：新生适应项目","a proposal for an orientation programme","提案","proposal",
    dict(N8="four days of orientation for first-year students", N9="the first week decides whether a student ever asks for help",
         N10="a walking tour that ends at the library desk", N11="a dinner where every table has one second-year student",
         N12="the student union rather than the administration", N13="finding one person to ask a question"),
    name="A Proposal for a Week of Orientation")
add("2021.12","卷二","提案：演讲比赛","a proposal for a speech contest","提案","proposal",
    dict(N8="a speech contest open to every year", N9="students can write well and still freeze at a microphone",
         N10="a preliminary round recorded on a phone", N11="a final in the lecture hall with three judges",
         N12="the hour of practice rather than the prize", N13="standing up and finishing a sentence"),
    name="A Proposal for a Speech Contest")
add("2021.12","卷三","报告：二手书回收项目","a report on a used-book collection project","报告","report",
    dict(N8="what the project collected and what it cost", N9="most first-year students buy the same twelve books and use them once",
         N10="collection points at the door of every dormitory", N11="a shelf in the student centre open on weekday afternoons",
         N12="two volunteers on duty rather than a budget", N13="finding the right book in the first week"),
    name="A Report on the Used-Book Collection")
# 2022.6 提案
add("2022.6","卷一","提案：改进图书馆服务","a proposal to improve the library service","提案","proposal",
    dict(N8="three changes for using the library after ten", N9="the library closes at ten, and the students who need it study later",
         N10="a reading room open until one during exams", N11="a seat-booking system that takes thirty seconds",
         N12="one member of staff on duty", N13="finding a seat at eleven at night"),
    name="A Proposal for the Library's Opening Hours")
add("2022.6","卷二","提案：丰富课外活动","a proposal for more extracurricular activities","提案","proposal",
    dict(N8="three activities that need almost no budget", N9="the same forty students attend everything, and everyone else stays in the dormitory",
         N10="a weekly night walk around the lake", N11="a repair corner where broken things get fixed",
         N12="one student who knows how to start rather than a room", N13="joining something without signing a form"),
    name="A Proposal for Three Cheap Activities")
add("2022.6","卷三","提案：改进校医院服务","a proposal to improve the campus clinic","提案","proposal",
    dict(N8="two changes that would shorten a visit", N9="a student with a fever waits forty minutes to be told to drink water",
         N10="an online slot every ten minutes", N11="a poster that says what the clinic can and cannot treat",
         N12="the queue rather than the equipment", N13="seeing a doctor before the pharmacy closes"),
    name="A Proposal for the Campus Clinic")
# 2022.9 申请信
add("2022.9","卷一","申请信：去乡村支教","an application to teach in rural areas","应用文·申请信","apply",
    dict(N8="a place in the volunteer teaching programme this summer", N9="the children who need a teacher are the ones who never get one",
         N10="two weeks of English classes every morning", N11="afternoons when the children teach me their songs",
         N12="the lesson plan rather than the enthusiasm", N13="keeping thirty children in a room for forty minutes"),
    name="Sir or Madam", zn="尊敬的招聘负责人")
# 2022.12（本地真题包缺这两场，题干取自公开真题：51test / 新东方）
add("2022.12","卷一","健康生活方式的重要性","the importance of a healthy lifestyle among college students","观点·重要性","A",
    dict(N1="living healthily at college", N2="what a term actually costs your body",
         N3="the two hours a night lost to the phone", N4="the other three in the room, awake at three too",
         N5="one fixed sleeping hour on weekdays", N6="one hot meal eaten sitting down",
         N7="twenty minutes of walking after dinner",
         N8="my roommate slept at three for a month and then missed two exams"))
add("2022.12","卷二","体育锻炼与学业成功","the role of physical exercise in success at college","观点·重要性","A",
    dict(N1="physical exercise at college", N2="how a student keeps going for four years",
         N3="the hour on the track", N4="the weeks a partner spends doing your half",
         N5="three mornings a week on the field", N6="a partner who waits at the gate",
         N7="one number written on the wall and beaten",
         N8="my roommate ran at seven every morning and finished the term without a cold"))
add("2022.12","卷三","社交能力的必要性","the necessity of social skills for college students","观点·必要性","A",
    dict(N1="social skills", N2="how anything gets done with other people",
         N3="the friend who can introduce you", N4="the classmate in the corner nobody asks",
         N5="one club meeting a week, even in exam week", N6="a name remembered and used",
         N7="one question asked out loud in a class of forty",
         N8="a classmate joined the debate club in October and was chairing its meetings by May"))
# 2023.6
add("2023.6","卷一","网课调查：利弊与改进","a survey response on online classes","利弊+措施","A",
    dict(N1="online classes", N2="what a class is supposed to do",
         N3="the lecture a student can pause and replay", N4="the question that never gets asked, because nobody is in the room",
         N5="a camera that stays on during discussion", N6="one tutorial a week in a real room", N7="a rule about how many hours may be recorded"))
add("2023.6","卷二","如何维持同学关系及其好处","how to keep a warm relationship with classmates","措施+好处","A",
    dict(N1="a warm relationship with classmates", N2="who you would ask for help at eleven at night",
         N3="the group chat that answers in a minute", N4="the classmate nobody has spoken to",
         N5="one shared meal a week", N6="a study group of four in the same room", N7="a rule that nobody studies alone"))
add("2023.6","卷三","社区服务的好处与你能做什么","the benefits of community service","好处+措施","A",
    dict(N1="community service", N2="what a student can actually give",
         N3="the hours printed on the certificate", N4="the neighbour nobody visits",
         N5="two hours a week at the community centre", N6="a reading hour for children after school", N7="a repair day for broken chairs and fans"))
# 2023.12 投稿
add("2023.12","卷一","校报投稿：印象最深的校园活动","a submission on a campus event that impressed you","投稿","submission",
    dict(N8="the campus marathon the Student Union ran last month",
         N10="At seven the first runners left the library gate, and by eight strangers were queuing to clap at the finish line.",
         N11="A boy in a lab coat handed out water for three hours, and the girl who came last got the loudest cheer.",
         N12="how one morning turned a road into a place where nobody was a stranger",
         N9="nobody remembers the times, only the noise at the finish line",
         N13="one Sunday a term could be run by everybody, not only by the athletes"),
    name="The Morning the Campus Ran")
add("2023.12","卷二","校报投稿：家乡的近期发展","a submission on recent development in your hometown","投稿","submission",
    dict(N8="two changes I saw in my hometown last winter",
         N10="The bus that used to come once a day now leaves every twenty minutes, and at seven in the morning it was already full.",
         N11="The old bus station has become a night market that stays open until midnight, and half the people there are under thirty.",
         N12="the fact that nobody was leaving any more",
         N9="the town did not get bigger, it got later, and that turned out to be enough",
         N13="a place changes when small things make it possible to stay"),
    name="The Road Back Home")
add("2023.12","卷三","校报投稿：学校最打动你的事","a submission on what impresses you most at university","投稿","submission",
    dict(N8="one thing about this university that I did not expect",
         N10="In my first week I found a bench outside the library with a note on it: take one, leave one, no name needed.",
         N11="Under the bench was a box of books, and beside it a notice board that nobody monitors and nobody abuses.",
         N12="how quickly a stranger becomes someone you nod to",
         N9="a university can be quiet in a good way, and nobody tells you that at the gate",
         N13="every hall needs one bench that asks nothing of you"),
    name="The Bench Outside the Library")
# 2024.6
add("2024.6","卷一","图书馆是否对公众开放","whether university libraries should be open to the public","观点·是否","A",
    dict(N1="opening the library to the public", N2="who the building is for",
         N3="the reader next door with nowhere to sit", N4="the seat a student cannot find at exam time",
         N5="an entrance with its own hours", N6="a card that costs little and can be cancelled", N7="one floor kept for students"))
add("2024.6","卷二","体育设施是否对公众开放","whether sports facilities should be open to the public","观点·是否","A",
    dict(N1="opening the sports facilities to the public", N2="who the courts are actually for",
         N3="the runner from the neighbourhood with no track", N4="the court a student cannot book",
         N5="a booking system that opens at six", N6="a fee that pays for the lights", N7="two hours kept for students"))
add("2024.6","卷三","食堂是否对公众开放","whether canteens should be open to the public","观点·是否","A",
    dict(N1="opening the canteen to the public", N2="what a canteen is actually for",
         N3="the office worker who eats here at noon", N4="the queue a student joins at twelve",
         N5="a separate counter for visitors", N6="prices printed for both groups", N7="one floor kept for students at lunch"))

# ---------- 四级议论文的实名例子（第⑧句） ----------
EX_EN = {
    ("2016.12", "卷一"): "my cousin took the job first and came back to the exam two years later",
    ("2016.12", "卷二"): "a friend took the higher pay and stopped reading anything",
    ("2016.12", "卷三"): "a friend opened a shop with two classmates and was job hunting again within a year",
    ("2017.12", "卷一"): "my aunt and her son say everything to each other through me",
    ("2017.12", "卷二"): "I stopped asking my maths teacher questions after the third week",
    ("2017.12", "卷三"): "my father nodded at the doctor and then asked me what it meant",
    ("2018.6", "卷一"): "I read forty pages a week until the phone came",
    ("2018.6", "卷二"): "our group report was rewritten by one person at midnight",
    ("2018.6", "卷三"): "I knew the answer in the interview and said nothing",
    ("2018.12", "卷一"): "my neighbour of three years moved out and I heard about it later",
    ("2018.12", "卷二"): "a friend spent a whole term smiling and understanding half of it",
    ("2018.12", "卷三"): "a senior did the same spreadsheet for two years",
    ("2020.7", "卷一"): "a shopkeeper and I settled a price with two phones and no words",
    ("2020.9", "卷一"): "I looked up the same word five times in one evening",
    ("2020.9", "卷二"): "the slides went up and the notes stayed empty",
    ("2020.9", "卷三"): "I downloaded six books in a week and opened none",
    ("2020.12", "卷一"): "forty students sat through one question and nobody raised a hand",
    ("2020.12", "卷二"): "the ten minutes I used to walk became a lift ride",
    ("2020.12", "卷三"): "my mother started sending stickers instead of calling",
    ("2021.6", "卷一"): "I answered four messages during one dinner",
    ("2021.6", "卷二"): "I took a wrong turn and stood there waiting for the map to think",
    ("2021.6", "卷三"): "a classmate laughed at a fall in the corridor",
    ("2023.6", "卷一"): "in one term of online classes I asked nothing",
    ("2023.6", "卷二"): "a classmate sat beside me for a term and we never spoke",
    ("2023.6", "卷三"): "the old man downstairs had nobody to carry his rice up",
    ("2024.6", "卷一"): "in exam week I walked round the library twice and went home",
    ("2024.6", "卷二"): "I booked a court at six and played at nine",
    ("2024.6", "卷三"): "at noon the queue for rice reached the door of the canteen",
}

EX_ZH = {
    ("2016.12", "卷一"): "表哥先工作，两年后又回来考研",
    ("2016.12", "卷二"): "朋友选了高薪那份，后来什么书都不看了",
    ("2016.12", "卷三"): "朋友和两个同学开了店，不到一年又回去找工作",
    ("2017.12", "卷一"): "饭桌上，姑妈和她儿子的话全靠我转述",
    ("2017.12", "卷二"): "第三周起，我就不再问数学老师题了",
    ("2017.12", "卷三"): "我爸对医生点头，回头问我那是什么意思",
    ("2018.6", "卷一"): "手机到手之前，我一周还能读四十页",
    ("2018.6", "卷二"): "小组报告最后是一个人半夜重写的",
    ("2018.6", "卷三"): "面试时我知道答案，却一句话没说",
    ("2018.12", "卷一"): "住了三年的邻居搬走，我是后来才知道的",
    ("2018.12", "卷二"): "朋友一学期都在笑，只听懂一半",
    ("2018.12", "卷三"): "一个师兄同一张表做了两年",
    ("2020.7", "卷一"): "我和店主用两部手机谈成了价钱，一句话没说",
    ("2020.9", "卷一"): "一晚上我把同一个词查了五遍",
    ("2020.9", "卷二"): "幻灯放完了，笔记还是空的",
    ("2020.9", "卷三"): "我一周下了六本书，一本也没打开",
    ("2020.12", "卷一"): "四十个学生坐了一节课，一个问题，没人举手",
    ("2020.12", "卷二"): "原来走十分钟的路，变成了坐电梯",
    ("2020.12", "卷三"): "我妈后来不打电话了，改发表情",
    ("2021.6", "卷一"): "一顿饭里我回了四条消息",
    ("2021.6", "卷二"): "我走错了路，站着等地图重新想",
    ("2021.6", "卷三"): "同学在走廊看见人摔倒，笑了一声",
    ("2023.6", "卷一"): "一学期网课，我一个问题没问",
    ("2023.6", "卷二"): "同桌一学期，我们没说过话",
    ("2023.6", "卷三"): "楼下老人没人帮他扛米上去",
    ("2024.6", "卷一"): "考试周我绕了图书馆两圈，回家了",
    ("2024.6", "卷二"): "六点抢的场地，九点才打上",
    ("2024.6", "卷三"): "中午队伍排到了门口",
}


def wc(t):
    return len(re.findall(r"[A-Za-z][A-Za-z'\-]*", t))

def fill(t, f):
    for k, v in f.items():
        t = t.replace("{" + k + "}", v)
    return t

def mark_en(t, f):
    for k in sorted(f, key=lambda x: -len(f[x])):
        t = t.replace(f[k], "\x00" + f[k] + "\x01")
    return t

def build_items():
    items = []
    for d in D:
        f = d["f"]; kind = d["kind"]
        pp = fixpaper(d["y"], d["p"])
        z = ZMAP.get("%s|%s" % (d["y"], pp), {})
        src = PROMPTS.get("%s|%s" % (d["y"], pp), "")
        _k = (d["y"], pp)
        if kind in ("A", "A7") and _k in EX_EN:
            f = dict(f)
            f["N8"] = EX_EN[_k]
            z = dict(z)
            z["N8"] = EX_ZH[_k]
        if kind in ("A", "A7"):
            t_ = d["typ"]
            if kind == "A7":
                p1, p2, p3, zh_p1, zh_p3 = A7_P1, A7_P2E, A7_P3, A_Z1, A7_Z3
            elif "二选一" in t_:
                p1, p2, p3, zh_p1, zh_p3 = A_P1, C_P2E, C_P3, A_Z1, C_Z3
            elif ("关系" in t_) or ("挑战" in t_) or ("变化" in t_):
                p1, p2, p3, zh_p1, zh_p3 = A_P1, A_P2E, S_P3, A_Z1, S_Z3
            else:
                p1, p2, p3, zh_p1, zh_p3 = A_P1, A_P2E, A_P3, A_Z1, A_Z3
            if d["open"]:
                second = ("What matters is not the first try but the habit it leaves behind."
                          if kind == "A7" else "It is less a test of will than a test of arrangement.")
                p1 = "Behind it sits a question about {N2}. " + second
            en = "\n\n".join([p1, p2, p3])
            if d["open"]:
                en = d["open"] + " " + en
            en = fill(en, f)
            en = fill(en, f)
            sl = {str(i): z["N%d" % i] for i in range(1, 9)}
            def zf(s):
                for k, v in sl.items():
                    s = s.replace("{" + k + "}", v)
                return s
            zh1 = zf(zh_p1); zh2 = zf(A_Z2E)
            if kind == "A7":
                zh2 = "大家最先指着的是" + sl["3"] + "。我上学期就见过：" + sl["8"] + "。它可能遮住的是别人替我们承担的那一份代价：" + sl["4"] + "。要补上这一块，靠的是习惯，不是决心：一股劲撑一周，一个习惯撑一学期。"
            elif "二选一" in t_:
                zh2 = "大家最先指着的是" + sl["3"] + "。我上学期就见过：" + sl["8"] + "。它漏掉的是别人替我们承担的那一份代价：" + sl["4"] + "。在“六月看着很勇敢的选择”和“三年后仍然成立的选择”之间，值得辩护的只有后者。"
            if d["open"]:
                zh1 = "它背后是一个关于" + sl["2"] + "的问题。" + ("重要的不是第一次尝试，而是它留下的习惯。" if kind == "A7" else "它不像意志的考验，更像安排的考验。")
            zh = "\n\n".join([zh1, zh2, zf(zh_p3)])
        elif kind == "submission":
            _ev = (d["y"], pp) == ("2023.12", "卷一")   # 有组织者的活动，用“学生会主办”版壳
            en = fill(SUBMIT_E if _ev else SUBMIT, f)
            zh = re.sub(r"(?<=[。！？]) +", "", fill(SUBMIT_ZE if _ev else SUBMIT_Z, z))
        elif kind in ("proposal", "report", "letter", "apply"):
            op = B_OPEN[d["open"] or kind]
            pre = ("Dear %s,\n\n" % d["name"]) if (kind in ("letter", "apply") and d.get("name")) else ""
            if kind in ("letter", "apply"):
                en = (LETTER_REC if kind == "letter" else LETTER_APPLY).replace("{NAME}", d.get("name", ""))
                if "rather than" in f.get("N12", ""):
                    en = en.replace(" rather than to good intentions", "").replace(" rather than on enthusiasm", "")
                en = fill(en, f)
                zh = (LETTER_REC_Z if kind == "letter" else LETTER_APPLY_Z).replace("{NAME}", d.get("zn") or d.get("name", ""))
                if "而不是" in z.get("N12", ""):
                    zh = zh.replace("，不是取决于好心", "").replace("，不是取决于热情", "")
                zh = fill(zh, z)
                items.append(dict(y=d["y"], p=pp, cn=d["cn"], en_prompt=d["en"], typ=d["typ"], kind=kind,
                                  en=en.strip(), zh=zh.strip(), f=f, z=z, src=src, name=d.get("name"), wc=wc(en.replace("[T]", ""))))
                continue
            body = B_BODY
            if "rather than" in f.get("N12", ""):
                body = body.replace(" rather than on goodwill", "")
            en = pre + op + "\n\n" + body + "\n\n" + B_TAIL + "\n\n" + (("Yours sincerely,\nLi Ming") if kind in ("letter", "apply") else "Li Ming, Student Union")
            en = fill(en, f)
            zpre = (d["zn"] + "：\n\n") if (kind in ("letter", "apply") and d.get("zn")) else ""
            zbody = B_ZBODY
            if "而不是" in z.get("N12", ""):
                zbody = zbody.replace("，而不是取决于善意", "")
            zh = zpre + B_ZOPEN[d["open"] or kind] + "\n\n" + zbody + "\n\n" + B_ZTAIL + "\n\n" + "李明"
            zh = fill(zh, z)
        elif kind == "thanks":
            en = fill(THANKS.replace("{NAME}", d["name"]), f)
            zh = fill(THANKS_Z.replace("{NAME}", d.get("zn") or d["name"]), z)
        elif kind == "ad":
            _k = "bike" if "自行" in d["cn"] else ("books" if "书" in d["cn"] else "tech")
            _sh = {"tech": AD_TECH, "bike": AD_BIKE, "books": AD_BOOK}[_k]
            _shz = {"tech": AD_TECH_Z, "bike": AD_BIKE_Z, "books": AD_BOOK_Z}[_k]
            en = fill(_sh.replace("{TAIL}", d["tail"]), f)
            zh = fill(_shz.replace("{TAIL}", d.get("ztail") or ""), z)
        else:
            _who = {"2019.6|卷一": ("The farm owner", "农场主"),
                    "2019.6|卷二": ("The teachers", "学校老师"),
                    "2019.6|卷三": ("The staff", "院里的工作人员")}.get(
                        "%s|%s" % (d["y"], pp), ("The people there", "那里的人"))
            _small = {"a", "an", "the", "of", "in", "on", "at", "for", "to", "near", "and"}
            _t = " ".join(w if w.lower() in _small else w[:1].upper() + w[1:]
                          for w in f["N1"].split())
            _g = {"2019.6|卷一": ("The group also stayed for lunch and paid for the vegetables they picked that morning.",
                                  "同学们还留下来吃了午饭，早上摘的菜按斤付了钱。"),
                  "2019.6|卷二": ("The group also brought what students had collected during the week before: books, pencils and two footballs.",
                                  "同学们还带去了前一周募集的书本、铅笔和两个足球。"),
                  "2019.6|卷三": ("The group also brought fruit and two boxes of books the residents could read aloud.",
                                  "同学们还带了水果和两箱书，老人可以拿来念。")}.get("%s|%s" % (d["y"], pp), ("", ""))
            en = fill(NEWS, dict(f, WHO=_who[0], T1=_t, GIFT=_g[0]))
            zh = fill(NEWS_Z, dict(z, WHO=_who[1], T1=_t, GIFT=_g[1]))
        items.append(dict(y=d["y"], p=pp, cn=d["cn"], en_prompt=d["en"], typ=d["typ"], kind=kind,
                          en=en, zh=zh, f=f, z=z, src=src, name=d.get("name"), wc=wc(en.replace("[T]", ""))))
    return items

from padmap import REPL4 as _R4, apply as _ap4
_ap4(D, _R4)

from apply_content import apply4 as _apply4
_N4 = _apply4(D, PROMPTS, PROMPTS_ZH, ZMAP, EX_EN, EX_ZH, fixpaper)

ITEMS = build_items()
# 题干中文（题意）：有译文的题在 Directions 下面多一行，没有的不显示
for _it in ITEMS:
    _it["src_z"] = PROMPTS_ZH.get("%s|%s" % (_it["y"], _it["p"]), "")

# ---------------- HTML ----------------
KIND_LABEL = {"A": ("主干 9 句", "a"), "A7": ("主干·第 7 句改好处", "a"),
              "proposal": ("应用文壳·提案", "b"), "submission": ("应用文壳·投稿", "b"),
              "report": ("应用文壳·报告", "b"), "letter": ("应用文壳·书信", "b"),
              "apply": ("应用文壳·申请", "b"), "thanks": ("应用文壳·感谢", "b"),
              "ad": ("第三套·广告", "c"), "news": ("第三套·新闻稿", "c")}

def srchtml(s):
    """Directions 分词上色：套话（含文体外壳）走灰，真正要写的内容走紫"""
    tails = ["You should write at least", "You will have 30 minutes"]
    cut = len(s)
    for m in tails:
        i = s.find(m)
        if i != -1:
            cut = min(cut, i)
    head, tail = s[:cut], s[cut:]

    BOIL = [
        "For this part, you are allowed 30 minutes to write",
        "For this part, you are allowed 30minutes to write",
        "a news report to your campus newspaper on",
        "a news report to your campus newspaper",
        "an advertisement on your campus website to",
        "an advertisement on your campus website",
        "a short essay on", "an essay on", "an essay titled",
        "a letter to",
    ]
    spans = []
    for bp in BOIL:
        st = 0
        while True:
            i = head.find(bp, st)
            if i == -1:
                break
            spans.append((i, i + len(bp)))
            st = i + len(bp)
    # “… may include …” 这类“可包含”的提示也是套话
    for m in re.finditer(r"(?:,?\s*(?:which|The proposal|Your advertisement|It)\s*may include[^.]*\.)", head):
        spans.append((m.start(), m.end()))

    spans.sort()
    merged = []
    for a0, b0 in spans:
        if merged and a0 <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], b0))
        else:
            merged.append((a0, b0))

    out, pos = [], 0
    for a0, b0 in merged:
        if a0 > pos:
            out.append('<mark class="key">%s</mark>' % esc(head[pos:a0].strip()))
        out.append('<span class="dim">%s</span>' % esc(head[a0:b0]))
        pos = b0
    if pos < len(head):
        piece = head[pos:].strip()
        if piece:
            out.append('<mark class="key">%s</mark>' % esc(piece))
    if tail.strip():
        out.append('<span class="dim">%s</span>' % esc(tail.strip()))
    return " ".join(out)

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

_SN = {}

_SENT_TY = {"句", "sent"}


def _slot_ty_map(kind):
    return {k: ty for _, ty, k in slot_types(kind)}


def slot_sent(kind, typ=""):
    """每个空位在骨架里属于第几句；句类空位自带句号参与切句"""
    key = (kind, typ)
    if key in _SN:
        return _SN[key]
    ex = kind not in ("A6", "A76")          # A6/A76 是六级：没有第⑧句
    if kind == "A76" or kind == "A7" or "好处" in typ:
        parts = [A_P1, A7_P2E if ex else A7_P2, A7_P3]
    elif "二选一" in typ:
        parts = [A_P1, C_P2E if ex else C_P2, C_P3]
    elif any(w in typ for w in ("平衡", "关系", "挑战", "变化")):
        parts = [A_P1, A_P2E if ex else A_P2, S_P3]
    elif kind in ("A", "A6"):
        parts = [A_P1, A_P2E if ex else A_P2, A_P3]
    elif kind == "submission":
        parts = [SUBMIT]
    elif kind == "ad":
        parts = [AD_TECH]
    elif kind == "news":
        parts = [NEWS]
    elif kind == "thanks":
        parts = [THANKS]
    elif kind == "letter":
        parts = [LETTER_REC]
    elif kind == "apply":
        parts = [LETTER_APPLY]
    else:
        parts = [B_OPEN[kind], B_BODY, B_TAIL]
    tym = _slot_ty_map(kind)
    out = {}
    idx = 0
    paras = [q for one in parts for q in one.split("\n\n")]
    for para in paras:
        if not re.search(r"[.!?]", para):   # 标题/称呼/落款不计句
            continue

        def _sub(m):
            k = "N" + m.group(1)
            if tym.get(k) not in _SENT_TY:
                return m.group(0)
            nxt = para[m.end():m.end() + 1]
            return m.group(0) + ("" if nxt in (".", "!", "?", ",") else ". ")
        para2 = re.sub(r"\{N(\d+)\}", _sub, para)
        for sent in re.split(r"(?<=[.!?])\s+", para2):
            if not sent.strip():
                continue
            idx += 1
            for m in re.finditer(r"\{N(\d+)\}", sent):
                out.setdefault("N" + m.group(1), idx)
    _SN[key] = out
    return out


_PT_EN = {"短": "phr", "句": "sent", "词": "n", "时间": "time", "-ing": "-ing", "to": "to", "价": "price"}


def slot_types(kind):
    """每类模板的空位顺序与类型：返回 [(圈号, 中文类型, 空位名)]"""
    _noex = kind in ("A6", "A76")
    kind = {"A6": "A", "A76": "A7"}.get(kind, kind)
    if kind in ("A", "A7"):
        order = ["N1", "N2", "N3", "N4", "N5", "N6", "N7"]
        ty = {k: "短" for k in order}
        if not _noex:
            order.append("N8")
            ty["N8"] = "句"
    elif kind == "news":
        order = ["N1", "N2", "N3", "N4", "N7"]
        ty = {"N1": "短", "N2": "句", "N3": "句", "N4": "to", "N7": "短"}
    elif kind == "ad":
        order = ["N1", "N2", "N3", "N4", "N5", "N6", "N7"]
        ty = {"N1": "词", "N2": "时间", "N3": "-ing", "N4": "短", "N5": "短", "N6": "短", "N7": "价"}
    elif kind == "submission":
        order = ["N8", "N9", "N10", "N11", "N12", "N13"]
        ty = {"N8": "短", "N9": "句", "N10": "句", "N11": "句", "N12": "短", "N13": "句"}
    else:
        order = ["N8", "N9", "N10", "N11", "N12", "N13"]
        ty = {"N8": "短", "N9": "句", "N10": "短", "N11": "短", "N12": "短", "N13": "-ing"}
    return [(i + 1, ty[k], k) for i, k in enumerate(order)]


def hi(text, f, kind=None, zh=False, z=None, typ=""):
    """把填词包成 <mark>，并在后面带一个小标记：圈号＋该空类型"""
    out = esc(text)
    tags = {}
    if kind:
        d = z if zh else f
        for no, ty, k in slot_types(kind):
            v = d.get(k)
            if not v:
                continue
            sn = slot_sent(kind, typ).get(k)
            if not sn:
                continue
            lab = ("第%d句" % sn) if zh else ("S%d" % sn)
            tags[esc(v)] = '<i class="pt2">%s</i>' % lab
    for k in sorted(set(f.values()), key=lambda x: -len(x)):
        e = esc(k)
        tail = tags.get(e, "")
        out = out.replace(e, "<mark>" + e + "</mark>" + tail)
    return out

def slot_chips(f, z):
    if "N1" in f:
        order = ["N1", "N2", "N3", "N4", "N5", "N6", "N7"]
        if "N8" in f:
            order.append("N8")
    elif "N13" in f:
        order = ["N8", "N9", "N10", "N11", "N12", "N13"]
    else:
        order = [k for k in ["N8", "N9", "N10", "N11", "N12"] if k in f]
    rows = []
    for k in order:
        if k not in f:
            continue
        rows.append('<tr><td class="no">%s</td><td class="zhc">%s</td><td class="enc">%s</td></tr>'
                    % (k, esc(z.get(k, "")), esc(f[k])))
    return ('<div class="slot-box">'
            '<div class="slot-h">考场替换清单<span>中文＝这个空的意思　英文＝写进作文的短语</span></div>'
            '<table class="slot-tbl"><thead><tr><th>编号</th><th>中文意思</th><th>英文写法</th></tr></thead>'
            '<tbody>%s</tbody></table></div>') % "".join(rows)

years = []
for it in ITEMS:
    if it["y"] not in years:
        years.append(it["y"])

cards = []
for idx, it in enumerate(ITEMS):
    lab, cls = KIND_LABEL[it["kind"]]
    phone = hi(it["en"], it["f"], it["kind"], False, it["z"], it["typ"]).replace("\n\n", "</p><p>")
    zhp = hi(it["zh"], it["z"], it["kind"], True, it["z"], it["typ"]).replace("\n\n", "</p><p>")
    pid = "c%d" % idx
    cards.append("""
<article class="card" id="%(id)s" data-y="%(y)s" data-cls="%(cls)s" data-key="%(key)s">
  <div class="card-top">
    <span class="date">%(y)s · %(p)s</span>
    <span class="tag %(cls)s">%(lab)s</span>
    <span class="tag plain">%(typ)s</span>
    <span class="words">%(wc)d 词</span>
  </div>
  <h3>%(cn)s</h3>
  <div class="src"><span class="src-h">原题 Directions<span class="src-tip">紫＝真正要你写的内容　黑＝每次都一样的套话</span></span><p>%(src)s</p></div>
  <div class="body">
    <div class="col en"><p>%(en)s</p></div>
    <div class="col zh"><p>%(zh)s</p></div>
  </div>
  %(chips)s
  <button class="copy" data-target="%(id)s">复制英文</button>
</article>""" % dict(id=pid, y=it["y"], cls=cls, key=esc(it["cn"] + it["en_prompt"] + it["typ"]),
                     p=it["p"], lab=lab, typ=it["typ"], wc=it["wc"], cn=esc(it["cn"]),
                     src=srchtml(it["src"]), en=phone, zh=zhp, chips=slot_chips(it["f"], it["z"])))

sections = []
for y in years:
    group = [c for c, it in zip(cards, ITEMS) if it["y"] == y]
    sections.append('<section class="year" id="y%s"><h2><span>%s</span><em>%d 篇</em></h2>%s</section>'
                    % (y.replace(".", "-"), y, len(group), "".join(group)))

nav_years = "".join('<button class="ybtn" data-goto="y%s">%s</button>' % (y.replace(".", "-"), y) for y in years)
cnt = {}
for it in ITEMS:
    cnt[it["y"]] = cnt.get(it["y"], 0) + 1
nav_years_rail = "".join('<button class="ybtn" data-goto="y%s"><span>%s</span><i>%d</i></button>' % (y.replace(".", "-"), y, cnt[y]) for y in years)

HTML = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>四级真题 49 篇 · 模板套用对照</title>
<link rel="stylesheet" href="https://miaoda.feishu.cn/fonts/css2?family=Noto+Serif+SC:wght@400;600;700;900&family=Noto+Sans+SC:wght@300;400;500;700&display=swap">
<style>
:root{
  --ink:#16273d; --ink2:#41546b; --gold:#a8823f; --gold2:#c9a76a;
  --paper:#f7f3ea; --card:#fffdf8; --line:#e3d9c6; --navy:#12233a;
  --markbg:#fbf0d2;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;padding-left:214px;background:var(--paper);color:var(--ink);
  font-family:"Noto Sans SC","Heiti SC","Microsoft YaHei",sans-serif;
  -webkit-font-smoothing:antialiased;line-height:1.75}
a{color:inherit}
/* ---------- 顶部 ---------- */
header.hero{padding:56px 28px 34px;max-width:1300px;margin:0 auto}
.kicker{font-family:"Noto Sans SC",sans-serif;font-size:12px;letter-spacing:.28em;color:var(--gold);text-transform:uppercase}
h1{font-size:48px;line-height:1.25;margin:14px 0 10px;font-weight:900;letter-spacing:-.01em;
  font-family:"Noto Sans SC","Heiti SC","Microsoft YaHei",sans-serif}
.sub{color:var(--ink2);font-size:17px;max-width:780px;line-height:1.9}
.stats{display:flex;gap:34px;margin-top:26px;flex-wrap:wrap}
.stat b{display:block;font-size:31px;color:var(--navy);font-weight:900}
.stat span{font-family:"Noto Sans SC",sans-serif;font-size:12px;color:var(--ink2);letter-spacing:.08em}
/* ---------- 侧栏 ---------- */
aside.rail{position:fixed;inset:0 auto 0 0;width:214px;background:#fbf7ee;
  border-right:1px solid var(--line);display:flex;flex-direction:column;z-index:60}
.rail-brand{padding:22px 20px 15px;border-bottom:1px solid var(--line)}
.rail-brand b{display:block;font-size:15px;font-weight:900;color:var(--navy);letter-spacing:.02em}
.rail-brand span{font-family:"Noto Sans SC",sans-serif;font-size:10.5px;letter-spacing:.2em;color:#a8946f}
.rail-search{padding:12px 14px 4px}
.rail-search input{width:100%;font-family:"Noto Sans SC",sans-serif;font-size:12.5px;padding:7px 10px;
  border:1px solid var(--line);border-radius:4px;background:var(--card);color:var(--ink);outline:none}
.rail-search input:focus{border-color:var(--gold2)}
.rail-scroll{flex:1;overflow-y:auto;padding:4px 10px 16px}
.rail-h{font-family:"Noto Sans SC",sans-serif;font-size:10px;letter-spacing:.22em;color:#b3a181;margin:14px 8px 6px}
.ybtn{display:flex;align-items:baseline;justify-content:space-between;gap:6px;width:100%;text-align:left;
  font-family:"Noto Sans SC",sans-serif;font-size:13px;color:var(--ink2);background:none;border:0;
  border-left:2px solid transparent;border-radius:0 4px 4px 0;padding:6px 9px;cursor:pointer}
.ybtn i{font-style:normal;font-size:10.5px;color:#bdae92}
.ybtn:hover{background:#f3ecde;color:var(--ink)}
.ybtn.on{background:#fffdf8;border-left-color:var(--gold);color:var(--navy);font-weight:700;
  box-shadow:inset 0 0 0 1px var(--line)}
.fbtn{display:block;width:100%;text-align:left;font-family:"Noto Sans SC",sans-serif;font-size:12.5px;
  color:var(--ink2);background:none;border:0;border-radius:4px;padding:6px 9px;cursor:pointer}
.fbtn:hover{background:#f3ecde}
.fbtn.on{background:var(--navy);color:#f7f3ea}
.rail-foot{padding:10px 16px 14px;border-top:1px solid var(--line);font-family:"Noto Sans SC",sans-serif;
  font-size:10.5px;color:#b3a181;line-height:1.8}
/* ---------- 移动端顶部条 ---------- */
nav.topnav{display:none;position:sticky;top:0;z-index:55;background:rgba(247,243,234,.95);
  backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.nav-in{padding:9px 18px;display:flex;gap:10px;align-items:center;flex-wrap:wrap}
nav.topnav .years{display:flex;gap:5px;overflow-x:auto;padding:2px}
nav.topnav .ybtn{width:auto;display:inline-block;border-left:0;border-radius:999px;padding:5px 10px;font-size:12.5px}
nav.topnav .ybtn.on{background:var(--navy);color:#f7f3ea;box-shadow:none}
nav.topnav .ybtn i{display:none}
nav.topnav .filters{display:flex;gap:5px}
nav.topnav .fbtn{width:auto;display:inline-block;font-size:12px;padding:5px 10px;border-radius:999px;
  border:1px solid var(--line);background:var(--card)}
nav.topnav .fbtn.on{background:var(--gold);border-color:var(--gold);color:#fff}
nav.topnav .search{margin-left:auto}
nav.topnav .search input{font-family:"Noto Sans SC",sans-serif;font-size:12.5px;padding:6px 10px;width:150px;
  border:1px solid var(--line);border-radius:999px;background:var(--card);color:var(--ink);outline:none}
/* ---------- 年份段 ---------- */
main{max-width:1300px;margin:0 auto;padding:8px 28px 90px}
.year{padding-top:8px;scroll-margin-top:70px}
.year h2{display:flex;align-items:baseline;gap:12px;font-size:17.5px;letter-spacing:.2em;font-family:"Noto Sans SC",sans-serif;
  color:var(--gold);font-weight:600;margin:38px 0 4px;border-bottom:1px solid var(--line);padding-bottom:10px}
.year h2 em{font-style:normal;font-family:"Noto Sans SC",sans-serif;font-size:12px;letter-spacing:.1em;color:#9a8a6d}
/* ---------- 卡片 ---------- */
.card{background:var(--card);border:1px solid var(--line);border-left:3px solid var(--gold2);
  border-radius:3px;padding:26px 28px 18px;margin:16px 0;box-shadow:0 1px 0 rgba(0,0,0,.02)}
.card.hide{display:none}
.card-top{display:flex;align-items:center;gap:9px;flex-wrap:wrap;font-family:"Noto Sans SC",sans-serif}
.date{font-size:14.5px;letter-spacing:.1em;color:var(--gold);font-weight:500}
.tag{font-size:12.5px;padding:2px 8px;border-radius:2px;letter-spacing:.04em}
.tag.a{background:#e8eef4;color:#2c4a68}
.tag.b{background:#eef0e4;color:#55603c}
.tag.c{background:#f4e7e4;color:#7a4034}
.tag.plain{background:#f1ece0;color:#7b6a4f}
.words{margin-left:auto;font-size:13.5px;color:#a2957c}
.card h3{font-size:24.5px;margin:10px 0 2px;font-weight:700;letter-spacing:.01em;
  font-family:"Noto Sans SC","Heiti SC","Microsoft YaHei",sans-serif}
.src{margin:14px 0 18px;padding:14px 18px;background:#fbf7ee;border-left:2px solid var(--gold2)}
.src-h{display:block;font-family:"Noto Sans SC",sans-serif;font-size:13.5px;letter-spacing:.18em;
  color:#a8946f;margin-bottom:5px}
.src .dim{color:#33302b}
.src mark.key{background:#efe4fb;color:#4a2a72;font-weight:600;padding:0 3px;border-radius:2px;
  box-shadow:inset 0 -2px 0 #a67ae0;border:0}
.src p{margin:0;font-family:"Times New Roman",Georgia,serif;font-size:19.5px;line-height:1.75;color:#3f3628;
  text-align:justify}
.prompt{font-family:"Times New Roman",Georgia,serif;font-size:15.5px;color:#8b7c63;
  margin:0 0 14px;letter-spacing:.01em}
.body{display:grid;grid-template-columns:1fr 1fr;gap:26px;align-items:start}
.col p{margin:0 0 12px;text-align:justify;hyphens:auto}
.col.en{font-family:"Times New Roman",Times,Georgia,serif;font-size:21.5px;line-height:1.8;color:#1b2b3f}
.col.zh{font-size:18px;line-height:2.1;color:#55606e;border-left:1px dashed var(--line);padding-left:22px;
  font-family:"Noto Sans SC","Heiti SC","Microsoft YaHei",sans-serif}
.col.zh mark{font-family:"Times New Roman",Times,serif;font-weight:700;color:#3c3427}
mark{background:var(--markbg);color:inherit;padding:0 2px;border-radius:2px;
  border-bottom:1px solid #e6cf9a;font-weight:600}
.slot-box{margin-top:14px;border:1px solid var(--line);border-radius:3px;overflow:hidden;background:#fffefb}
.slot-h{font-family:"Noto Sans SC",sans-serif;font-size:14.5px;color:#7d6a47;background:#f6f1e4;
  padding:10px 14px;border-bottom:1px solid var(--line);letter-spacing:.04em}
.slot-h span{margin-left:14px;color:#a8946f;font-size:13px}
table.slot-tbl{width:100%;border-collapse:collapse;font-family:"Noto Sans SC",sans-serif}
table.slot-tbl th{font-size:13.5px;font-weight:500;color:#8f7d5c;text-align:left;letter-spacing:.08em;
  padding:9px 14px;border-bottom:1px solid var(--line);background:#fbf7ee}
table.slot-tbl td{font-size:16.5px;padding:10px 14px;border-bottom:1px solid #ede4d4;vertical-align:middle}
table.slot-tbl tr:last-child td{border-bottom:0}
table.slot-tbl tr:nth-child(even) td{background:#fdfaf2}
td.no{width:62px;color:var(--gold);font-weight:700;font-size:15px}
td.zhc{color:#4a5566}
td.enc{font-family:"Times New Roman",Times,serif;font-size:17px;color:#6f5f45}
.copy{position:relative;margin-top:14px;font-family:"Noto Sans SC",sans-serif;font-size:14.5px;
  background:none;border:1px solid var(--line);color:#8b7c63;padding:6px 14px;border-radius:2px;cursor:pointer}
.copy:hover{border-color:var(--gold2);color:var(--gold)}
.year,.card{content-visibility:auto;contain-intrinsic-size:auto 620px}
.card{box-shadow:0 1px 2px rgba(120,96,50,.05)}
.empty{display:none;text-align:center;color:#9a8a6d;padding:60px 0;font-family:"Noto Sans SC",sans-serif}
footer{max-width:1300px;margin:0 auto;padding:0 28px 60px;color:#9a8a6d;
  font-family:"Noto Sans SC",sans-serif;font-size:12px;line-height:2}
@media (max-width:980px){
  body{padding-left:0}
  aside.rail{display:none}
  nav.topnav{display:block}
}
@media (max-width:820px){
  h1{font-size:28px}
  .body{grid-template-columns:1fr;gap:10px}
  .col.zh{border-left:none;padding-left:0;border-top:1px dashed var(--line);padding-top:12px}
  .search input{width:130px}
  .search{margin-left:0;width:100%}
  header.hero{padding:38px 18px 26px}
  h1{font-size:26px}
  .sub{font-size:15.5px;line-height:1.85}
  .stats{gap:22px;margin-top:20px}
  .stat b{font-size:26px}
  .switch button{font-size:12.5px;padding:6px 13px}
  .switch-lab{font-size:11px}
}
</style>
</head>
<body>
<header class="hero">
  <div class="kicker">CET-4 · Writing · 2016.6 – 2024.6</div>
  <h1>49 道真题，一套骨架、四套收尾</h1>
  <p class="sub">每一篇都由同一套 9 句生成：你只需要换掉 7 个名词（高亮处）。骨架不动，只在三种题型上各换一句收尾——争议型照背，处境型（关系／挑战／变化）换“可以计划”，二选一换“三个检验”，好处型换“三个习惯”。2026 起模板句超 30% 会降档，所以填词请写具体的人、时间、数字，别写抽象名词。</p>
  <div class="stats">
    <div class="stat"><b>49</b><span>真题道数</span></div>
    <div class="stat"><b>43</b><span>两套可套</span></div>
    <div class="stat"><b>7</b><span>每篇只填</span></div>
    <div class="stat"><b>150–168</b><span>词数区间</span></div>
  </div>
</header>

<aside class="rail">
  <div class="rail-brand"><b>49 篇 · 模板套用</b><span>CET-4 WRITING</span></div>
  <div class="rail-search"><input class="qin" placeholder="搜关键词：图书馆"></div>
  <div class="rail-scroll">
    <div class="rail-h">分 类</div>
    <button class="fbtn on" data-f="all">全部 49 篇</button>
    <button class="fbtn" data-f="a">主干 9 句 · 28</button>
    <button class="fbtn" data-f="b">应用文壳 · 15</button>
    <button class="fbtn" data-f="c">广告·新闻稿 · 6</button>
    <div class="rail-h">年 份</div>
    __YEARS_RAIL__
  </div>
  <div class="rail-foot">高亮＝考场上<br>要替换的名词</div>
</aside>

<nav class="topnav">
  <div class="nav-in">
    <div class="years">__YEARS__</div>
    <div class="filters">
      <button class="fbtn on" data-f="all">全部</button>
      <button class="fbtn" data-f="a">主干</button>
      <button class="fbtn" data-f="b">应用文</button>
      <button class="fbtn" data-f="c">广告·新闻稿</button>
    </div>
    <div class="search"><input class="qin" placeholder="搜题目关键词"></div>
  </div>
</nav>

<main>
__SECTIONS__
<div class="empty" id="empty">没有匹配的题目，换个词试试。</div>
</main>

<footer>
  说明：英文用 Times New Roman，中文用宋体；高亮＝你考场上要替换的名词。应用文与广告、新闻稿的标题、称呼、落款按题目自行补一行。<br>
  数据来源：2016.6–2024.6 历年四级真题题干（重复卷已去重）。
</footer>

<script>
const cards=[...document.querySelectorAll('.card')];
const ybtns=[...document.querySelectorAll('.ybtn')];
const fbtns=[...document.querySelectorAll('.fbtn')];
const qins=[...document.querySelectorAll('.qin')];
const empty=document.getElementById('empty');
let filter='all';

ybtns.forEach(b=>b.addEventListener('click',()=>{
  document.getElementById(b.dataset.goto).scrollIntoView({behavior:'smooth',block:'start'});
  ybtns.forEach(x=>x.classList.remove('on'));b.classList.add('on');
}));

fbtns.forEach(b=>b.addEventListener('click',()=>{
  filter=b.dataset.f;
  fbtns.forEach(x=>x.classList.toggle('on',x.dataset.f===filter));
  render();
}));

qins.forEach(i=>i.addEventListener('input',()=>{qins.forEach(o=>{if(o!==i)o.value=i.value;});render();}));

function render(){
  const k=(qins[0].value||'').trim().toLowerCase();
  let n=0;
  cards.forEach(c=>{
    const okF=(filter==='all')||(c.dataset.cls===filter);
    const okK=!k||c.dataset.key.toLowerCase().includes(k);
    const show=okF&&okK;
    c.classList.toggle('hide',!show);
    if(show)n++;
  });
  document.querySelectorAll('.year').forEach(s=>{
    const vis=[...s.querySelectorAll('.card')].some(c=>!c.classList.contains('hide'));
    s.style.display=vis?'':'none';
  });
  empty.style.display=n?'none':'block';
}

document.querySelectorAll('.copy').forEach(btn=>btn.addEventListener('click',async()=>{
  const card=document.getElementById(btn.dataset.target);
  const txt=[...card.querySelectorAll('.col.en p')].map(p=>p.innerText.trim()).join('\\n\\n');
  try{await navigator.clipboard.writeText(txt);btn.textContent='已复制';}
  catch(e){btn.textContent='复制失败';}
  setTimeout(()=>btn.textContent='复制英文',1400);
}));

const obs=new IntersectionObserver(es=>{
  es.forEach(e=>{if(e.isIntersecting){
    const id=e.target.id;
    ybtns.forEach(x=>x.classList.toggle('on',x.dataset.goto===id));
    const on=document.querySelector('.rail .ybtn.on');
    if(on){const box=on.closest('.rail-scroll');
      if(box){const t=on.offsetTop-box.offsetTop;
        if(t<box.scrollTop||t>box.scrollTop+box.clientHeight-40)box.scrollTo({top:t-90,behavior:'smooth'});}}
  }});
},{rootMargin:'-45% 0px -50% 0px'});
document.querySelectorAll('.year').forEach(s=>obs.observe(s));
</script>
</body>
</html>"""

HTML = HTML.replace("__YEARS__", nav_years).replace("__YEARS_RAIL__", nav_years_rail).replace("__SECTIONS__", "".join(sections))
out = WS / "四级真题模板套用.html"
out.write_text(HTML, encoding="utf-8")
print("items:", len(ITEMS), "| size KB:", round(len(HTML.encode("utf-8")) / 1024, 1))
print("wc range:", min(i["wc"] for i in ITEMS), max(i["wc"] for i in ITEMS))
bad = [(i["y"], i["p"], i["wc"]) for i in ITEMS if i["wc"] > 180 or i["wc"] < 120]
print("out of range:", bad)
