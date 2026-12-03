# -*- coding: utf-8 -*-
"""顶部「万能骨架」区块：9 类空模板，整篇英文 + 中文对照，可替换处标红。"""

LAB = {"T": ("［标题名词］", "[the key noun]"),
       "G": ("［所带物品］", "[what was brought]"),
       "W": ("［谁来说］", "[who speaks]")}

CIRC = "①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳"

AD_TAIL_EN = ("It is in room 407 of the east dormitory. Call me any afternoon this week "
              "and I will bring it down.")
AD_TAIL_ZH = "东西在东区宿舍 407，这周任意下午都可以来看，或者留个言，我给你送下楼。"

TY = {
    "essay": {k: ("短", "phr") for k in ["N1", "N2", "N3", "N4", "N5", "N6", "N7"]},
    "news": {"N1": ("短", "phr"), "N2": ("句", "sent"), "N3": ("句", "sent"),
             "N4": ("to", "to"), "N5": ("短", "phr")},
    "ad": {"N1": ("词", "n"), "N2": ("时间", "time"), "N3": ("-ing", "-ing"),
           "N4": ("短", "phr"), "N5": ("短", "phr"), "N6": ("短", "phr"),
           "N7": ("价", "price")},
    "submission": {"N8": ("短", "phr"), "N10": ("句", "sent"), "N11": ("句", "sent"),
                   "N12": ("短", "phr"), "N9": ("句", "sent"), "N13": ("句", "sent")},
}
_DEF = {"N8": ("短", "phr"), "N9": ("句", "sent"),
        "N10": ("短", "phr"), "N11": ("短", "phr"),
        "N12": ("短", "phr"), "N13": ("-ing", "-ing")}


def _ty(kind, slot):
    if kind in TY:
        t = TY[kind].get(slot)
        if t:
            return t
    if slot == "N13" and kind == "submission":
        return ("句", "sent")
    return _DEF.get(slot, ("短", "phr"))

TABS = [("proposal", "提案"), ("submission", "投稿"), ("report", "报告"),
        ("letter", "推荐信"), ("apply", "申请信"), ("thanks", "感谢信"),
        ("ad", "广告"), ("news", "新闻稿")]


def _slots(text, zh=False, kind=None, sns=None):
    out = []
    i = 0
    seq = {}
    while i < len(text):
        if text.startswith("{NAME}", i):
            out.append('<b class="ph">%s</b>' % ("姓名" if zh else "Name"))
            i += 6
            continue
        if text.startswith("{TAIL}", i):
            out.append(AD_TAIL_ZH if zh else AD_TAIL_EN)
            i += 6
            continue
        if text[i] == "{" and text[i + 1:i + 2] in ("T", "G", "W"):
            j = text.index("}", i)
            key = text[i + 1:j]
            lab = LAB.get(key[0], (key, key))
            out.append('<b class="ph">%s</b>' % (lab[0] if zh else lab[1]))
            i = j + 1
            continue
        if text[i] == "{" and text[i + 1:i + 2] == "N":
            j = text.index("}", i)
            key = text[i + 1:j]
            if key not in seq:
                seq[key] = len(seq) + 1
            t = _ty(kind, key)
            sn = (sns or {}).get(key)
            lab = (t[0] if zh else t[1]) + ((" 第%d句" % sn) if (sn and zh) else ((" S%d" % sn) if sn else ""))
            out.append('<b class="ph">%s</b><i class="pt">%s</i>' % (CIRC[seq[key] - 1], lab))
            i = j + 1
            continue
        out.append(text[i])
        i += 1
    return "".join(out)


def _paras(text, zh=False, kind=None, sns=None):
    body = _slots(text, zh, kind, sns)
    return "".join("<p>" + x.strip() + "</p>" for x in body.split("\n\n") if x.strip())


def _shell(kind, B):
    if kind == "submission":
        return (B.SUBMIT, B.SUBMIT_Z)
    if kind in ("proposal", "report"):
        return (B.B_OPEN[kind] + "\n\n" + B.B_BODY + "\n\n" + B.B_TAIL,
                B.B_ZOPEN[kind] + "\n\n" + B.B_ZBODY + "\n\n" + B.B_ZTAIL)
    table = {
        "letter": (B.LETTER_REC, B.LETTER_REC_Z),
        "apply": (B.LETTER_APPLY, B.LETTER_APPLY_Z),
        "thanks": (B.THANKS, B.THANKS_Z),
        "ad": (B.AD_TECH, B.AD_TECH_Z),
        "news": (B.NEWS, B.NEWS_Z),
    }
    return table[kind]


def _pane(idx, en_html, zh_html, note):
    return ('<div class="sk-pane" data-sk="%d">'
            '<div class="px-note">%s</div>'
            '<div class="body"><div class="col en">%s</div>'
            '<div class="col zh">%s</div></div></div>' % (idx, note, en_html, zh_html))


EXLIB = [
    ("my cousin took the job first and came back to the exam two years later",
     "我表哥先工作，两年后又回来考研", "就业 / 考研 / 选择"),
    ("a classmate signed the offer in April and was gone by June",
     "同班同学四月签了约，六月就走了", "就业 / 实习 / 机会"),
    ("my roommate signed up three times and went to none",
     "我室友报了三次名，一次都没去", "习惯 / 拖延 / 报名"),
    ("a friend opened a shop and was job hunting again within a year",
     "朋友开了店，一年内又回去找工作", "创业 / 风险 / 选择"),
    ("the boy next door quit his internship and sat the exam again",
     "隔壁男生辞了实习，重新备考", "取舍 / 时间 / 代价"),
    ("a girl in my class went abroad for a year and came back to repeat it",
     "班里女生出国一年，回来重读", "留学 / 适应 / 代价"),
    ("my father keeps a list of books he never gets to on Sunday nights",
     "我爸有一张书单，周日晚上永远读不完", "读书 / 空闲 / 习惯"),
    ("a neighbour carries his mother's rice up four floors every evening after work",
     "邻居每天下班给母亲把米扛上四楼", "责任 / 社区 / 家庭"),
]


def _exlib():
    rows = "".join(
        '<div class="exl-r"><div class="exl-e">%s</div><div class="exl-z">%s<span class="exl-t">%s</span></div></div>'
        % (e, z, t) for e, z, t in EXLIB)
    return ('<div class="skel-alt"><div class="alt-h">例子库 ⑧　轮着用，连着两篇不许重复</div>'
            '<div class="exl">' + rows + '</div>'
            '<div class="px-note" style="margin:10px 0 0">每条都按“谁＋做了什么＋结果”写，'
            '12–15 词，接在“I saw it last term:”后面就能用。</div></div>')


RUBRIC = [
    ("14 分", "内容符合要求，包括提纲全部内容；语言流畅，层次分明，句式有变化；词汇丰富，"
              "句子结构和用词正确；长度符合要求", "冲不到，别追：要靠两句以上复杂结构＋词汇层级"),
    ("11 分", "内容符合要求；文字连贯，句式有一定变化，句子结构和用词无重大错误；长度符合要求",
     "我们现在的位置。全部照背就是这一档"),
    ("8 分", "内容符合多数要求；基本清楚表达主题；句子结构和用词有少量错误，个别是大错",
     "名词填得空泛、第二段没例子，就掉到这里"),
    ("5 分", "基本切题；文字连贯，语句可以理解；但有较多结构和用词错误，且大错较多",
     "出现两个谓语、时态乱、主谓不一致会掉到这里"),
    ("2 分", "思路混乱，条理不清，语句不通顺，词不达意", "跑题或只写三句半"),
]


def _rubric():
    rows = "".join('<tr><td class="rb-f">%s</td><td>%s</td><td class="rb-n">%s</td></tr>' % r for r in RUBRIC)
    return ('<div class="skel-alt"><div class="alt-h">评分细则　官方五档（满分 15，作文占 15%＝106.5）</div>'
            '<div class="ft-wrap"><table class="ft rb"><thead><tr>'
            '<th>档位</th><th>官方原文要求</th><th>对你的含义</th></tr></thead><tbody>'
            + rows + '</tbody></table></div>'
            '<div class="px-note" style="margin:10px 0 0">'
            '机构拆的量化线（非官方，只当参照）：高级词汇约 40%、复杂句约 50%、语法错误 ≤1 处才够 14 分档；'
            '11 分档只要求“连贯、有一定句式变化、无重大错误”。'
            '换档只按整档加 1 分或减 1 分，不给半分。</div></div>')


UP_WORDS = [
    ("important", "what actually decides it", "重要的"),
    ("many people", "most of us in the same week", "很多人"),
    ("good", "worth defending", "好的"),
    ("bad", "the part that costs somebody else", "坏的"),
    ("very hard", "three hours a night", "很难"),
    ("I think", "I would argue", "我认为"),
    ("help", "make it possible", "帮助"),
    ("problem", "what goes wrong first", "问题"),
    ("big", "the size of a whole term", "大的"),
    ("difficult", "the part nobody volunteers for", "难的"),
    ("always", "every week without fail", "总是"),
    ("because", "and that is why", "因为"),
]


def _upgrade():
    rows = "".join('<tr><td class="uw-w">%s</td><td class="uw-n">%s</td><td class="uw-z">%s</td></tr>' % r
                   for r in UP_WORDS)
    return ('<div class="skel-alt"><div class="alt-h">冲 12 分三件套　只加选项，不动骨架</div>'
            '<div class="up-g">'
            '<div class="up-b"><div class="up-t">① 开头换个高级句式（一篇只用一次）</div>'
            '<div class="up-e">Not only is {N1} a matter of planning; it is a matter of habit.</div>'
            '<div class="up-z">不只是①的规划问题，还是①的习惯问题。倒装＋分号并列，替掉第一段第二句。</div></div>'
            '<div class="up-b"><div class="up-t">② 低调衔接词（替掉 Firstly / Moreover）</div>'
            '<div class="up-e">In practice, the remedy is not a new slogan but three arrangements.<br>'
            'In effect, the argument about {N1} stops being a test of will.</div>'
            '<div class="up-z">in practice＝实际操作中；in effect＝实际上。放在第三段开头，一篇只用一次，'
            '比 Firstly 自然，也不像模板。</div></div>'
            '</div>'
            '<div class="ft-wrap" style="margin-top:10px"><table class="ft"><thead><tr>'
            '<th>弱词</th><th>换成</th><th>意思</th></tr></thead><tbody>' + rows + '</tbody></table></div>'
            '<div class="px-note" style="margin:10px 0 0">'
            '替换只换“形容词/程度词”，专有名词和动词原样保留。一篇里最多换 4 处，全篇都换反而不自然。</div></div>')


FILL_ROWS = [
    ("① ②", "phr／短", "名词短语，2–6 个词", "看前面的 about / is", "a job or graduate school；a local farm", "写成完整句子 → 一句话两个谓语"),
    ("③", "phr／短", "名词短语", "is 后面", "the salary the first offer brings", "写成一个名词 → 太空泛但不算错"),
    ("④", "phr／短", "名词短语", "冒号后面、句末", "the three years that cannot be recovered", "写成句子 → 冒号后从句堆叠"),
    ("⑤ ⑥ ⑦", "phr／短", "三个并列名词短语", "three arrangements: … , … , and …", "a reading list finished before June", "三项词性不一致 → 并列断裂"),
    ("⑧", "sent／句", "完整句子：谁＋做了什么＋结果", "冒号后面，独立成句", "my cousin took the job first and came back two years later", "只写短语 → 缺主谓"),
    ("①广告", "词", "单个名词", "a / the 后面", "laptop；bicycle", "写成短语 → 读起来不像物品名"),
    ("-ing 位", "-ing", "动名词短语", "for / used for 后面", "riding to the lab and back", "写成 to do → 介词后不能跟 to do"),
    ("价", "价", "数字＋货币单位", "What it costs:", "1,800 yuan", "写汉字或漏单位"),
    ("to 位", "to", "to＋动词原形", "was meant to …", "to show where food comes from", "写成 -ing → 语法错"),
    ("时间", "时间", "一个时间点或时段", "in / on / last 后面", "last spring；the spring of last year", "写成时间段从句 → 啰嗦"),
]


def _filltable():
    rows = "".join(
        '<tr><td class="ft-k">%s</td><td class="ft-t">%s</td><td>%s</td><td>%s</td><td class="ft-ok">%s</td><td class="ft-no">%s</td></tr>'
        % r for r in FILL_ROWS)
    return ('<div class="skel-alt"><div class="alt-h">填词速查表　拿不准就看这一行</div>'
            '<div class="ft-wrap"><table class="ft"><thead><tr>'
            '<th>圈号</th><th>类型</th><th>该填什么</th><th>看哪里决定</th><th>正确例子</th><th>常见错法</th>'
            '</tr></thead><tbody>' + rows + '</tbody></table></div>'
            '<div class="px-note" style="margin:10px 0 0">'
            '保命规则：拿不准就填名词短语（phr／短）。骨架 8 个空里有 7 个是名词短语，只有 ⑧ 是句子。'
            '填完从空位前后各读三个词，读不通就是词性错了。</div></div>')


def build(B, I4, mark, en, zh, alt_rows, p2=None, z2=None):
    counts = {}
    for it in I4:
        k = it.get("kind")
        k = "essay" if k in ("A", "A7") else k
        counts[k] = counts.get(k, 0) + 1
    order = sorted(TABS, key=lambda t: -counts.get(t[0], 0))

    def tier(n):
        if n >= 20:
            return "t1"
        if n >= 5:
            return "t2"
        if n >= 3:
            return "t3"
        return "t4"

    tabs = '<button class="sk-t t1 on" data-sk="0">议论文 · %d</button>' % counts.get("essay", 0)
    panes = ""
    for i, (kind, label) in enumerate(order, 1):
        n = counts.get(kind, 0)
        tabs += ('<button class="sk-t %s" data-sk="%d">%s · %d</button>'
                 % (tier(n), i, label, n))
        s_en, s_zh = _shell(kind, B)
        _sns = B.slot_sent({"essay": "A", "report": "proposal", "apply": "letter"}.get(kind, kind))
        panes += _pane(i, _paras(s_en, False, kind, _sns), _paras(s_zh, True, kind, _sns),
                       "%s　真题里出现 %d 次　红字＝按题目换，圈号后的灰字＝这里填词、短语还是整句" % (label, n))

    head = (
        '<section class="skel"><div class="skel-in">'
        '<div class="skel-hd"><h2>万能骨架</h2>'
        '<span class="tag">9 类 · 整篇对照</span></div>'
        '<p class="hint">红字＝考场上要换掉的地方，其余整段照背；'
        '议论文第三段按题型换一种收尾。圈号后面的小灰字是它的类型：'
        '<b>短</b>＝名词短语（2–6 个词，如 a local farm）；<b>句</b>＝完整句子（有主谓，如 the bus now leaves every twenty minutes）；'
        '<b>词</b>＝单个名词（如 laptop）；<b>-ing</b>＝动名词短语（如 riding to class）；'
        '<b>价</b>＝价格；<b>to</b>＝to＋动词原形；<b>时间</b>＝一个时间（如 last spring）。'
        '每个标记后面还有<b>第 N 句</b>，是这个空在骨架里的句号，和下面每篇作文里的 S1、S2 一一对应。'
        '<b>⑧</b> 是要你换成自己的真事：谁、在哪、做了什么，一句话就够——这一句是 11 分档往 12 分走的差别。</p>'
        '<div class="sk-tabs">' + tabs + '</div>'
    )
    main = (
        '<div class="sk-pane on" data-sk="0">'
        '<div class="px-note">议论文　红字＝7 个名词＋1 句真事（⑧），其余照背；第三段按题型换收尾</div>'
        '<div class="body"><div class="col en"><p>' + mark(en(B.A_P1), False) + '</p><p>' +
        mark(en(p2 or B.A_P2), False) + '</p><p>' + mark(en(B.A_P3), False) + '</p></div>'
        '<div class="col zh"><p>' + mark(zh(B.A_Z1), True) + '</p><p>' +
        mark(zh(z2 or B.A_Z2), True) + '</p><p>' + mark(zh(B.A_Z3), True) + '</p></div></div>'
        + _filltable()
        + _rubric()
        + _upgrade()
        + '<div class="skel-alt"><div class="alt-h">第三段换个收尾</div>' + alt_rows + '</div>'
        + (_exlib() if p2 else '') +
        '</div>'
    )
    return head + main + panes + '</div></section>'
