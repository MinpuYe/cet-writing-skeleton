# -*- coding: utf-8 -*-
"""合并生成：四六级同一页，顶部切换。数据来自 build_site（四级）与 six_a/six_b（六级）。"""
import re
import build_site as B
from six_a import SIX
import six_b  # noqa: F401  触发追加
from zh_all import ZH6 as _ZH6

from padmap import REPL6 as _R6, apply as _ap6
_ap6(SIX, _R6)
from apply_content import apply6 as _apply6
_N6 = _apply6(SIX, _ZH6)


WS = B.WS
wc = B.wc
fill = B.fill

# ---------- 六级：同一套 9 句，按题型选收尾 ----------
def build_six():
    items = []
    for d in SIX:
        f, kind0, t_ = d["f"], d["kind"], d["typ"]
        kind = {"A": "A6", "A7": "A76"}.get(kind0, kind0)
        if kind0 == "A7":
            p1, p2, p3, zh_p1, zh_p3 = B.A7_P1, B.A7_P2, B.A7_P3, B.A_Z1, B.A7_Z3
        elif "二选一" in t_:
            p1, p2, p3, zh_p1, zh_p3 = B.A6_P1, B.C_P2, B.C_P3, B.A_Z1, B.C_Z3
        elif ("平衡" in t_) or ("关系" in t_) or ("挑战" in t_) or ("变化" in t_):
            p1, p2, p3, zh_p1, zh_p3 = B.A6_P1, B.A_P2, B.S_P3, B.A_Z1, B.S_Z3
        else:
            p1, p2, p3, zh_p1, zh_p3 = B.A6_P1, B.A_P2, B.A_P3, B.A_Z1, B.A_Z3
        if d["open"]:
            second = ("What matters is not the first try but the habit it leaves behind."
                      if kind0 == "A7" else "It is less a test of will than a test of arrangement, and arrangements can be written down.")
            p1 = "Behind it sits a question about {N2}. " + second
        en = "\n\n".join([p1, p2, p3])
        if d["open"]:
            en = d["open"] + " " + en
        en = fill(en, f)
        z = d["z"]
        sl = {str(i): z["N%d" % i] for i in range(1, 8)}
        def zf(s):
            for k, v in sl.items():
                s = s.replace("{" + k + "}", v)
            return s
        zh1 = zf(zh_p1)
        zh2 = zf(B.A_Z2)
        if kind0 == "A7":
            zh2 = "诚然，" + sl["3"] + "并非无关紧要。这一点是真的，谁也不想放弃它。它可能遮住的是别人替我们承担的那一份代价：" + sl["4"] + "。在“省下一分钟的捷径”和“省下一年的习惯”之间，值得教的只有后者。"
        elif "二选一" in t_:
            zh2 = "诚然，" + sl["3"] + "并非无关紧要。这一点是真的，而多数建议也就停在这里。它漏掉的是别人替我们承担的那一份代价：" + sl["4"] + "。在“六月看着很勇敢的选择”和“三年后仍然成立的选择”之间，值得辩护的只有后者。"
        if d["open"]:
            zh1 = "它背后是一个关于" + sl["2"] + "的问题。" + ("重要的不是第一次尝试，而是它留下的习惯。" if kind == "A7" else "它不像意志的考验，更像安排的考验。")
        zh = "\n\n".join([zh1, zh2, zf(zh_p3)])
        items.append(dict(y=d["y"], p=d["p"], cn=d["cn"], en_prompt=d["en"], typ=t_, kind=kind,
                          en=en, zh=zh, f=f, z=z, src=_sixsrc(d["en"]), name="", wc=wc(en),
                          src_z=_ZH6.get("%s|%s" % (d["y"], d["p"]), "")))
    return items


def _sixsrc(en):
    """六级题干片段补成完整句子（原来小写开头，像半句）。"""
    e = en.strip()
    low = e[:1]
    if e.startswith("a short essay"):
        return "Write " + e
    if e.startswith("an essay"):
        return "Write " + e
    if e.startswith("commenting on"):
        return "Write an essay " + e
    if e.startswith("comment on"):
        return "Write an essay to " + e
    return e


I4 = B.ITEMS
I6 = build_six()

# 中文先修一遍「的的」：空位以「的」结尾时，"……的的问题" → "……的问题"
def _zhfix(items):
    for it in items:
        z = it.get("zh", "")
        while "的的" in z:
            z = z.replace("的的", "的")
        it["zh"] = z
    return items

_zhfix(I4)
_zhfix(I6)

LAB6 = {"A6": ("议论文 · 9 句", "a"), "A76": ("议论文 · 好处型", "b")}

def deck(items, lv):
    years = []
    for it in items:
        if it["y"] not in years:
            years.append(it["y"])
    cards = []
    for idx, it in enumerate(items):
        if lv == 4:
            lab, cls = B.KIND_LABEL[it["kind"]]
        else:
            lab, cls = LAB6[it["kind"]]
        phone = B.hi(it["en"], it["f"], it["kind"], False, it["z"], it["typ"]).replace("\n\n", "</p><p>")
        zhp = B.hi(it["zh"], it["z"], it["kind"], True, it["z"], it["typ"]).replace("\n\n", "</p><p>")
        pid = "c%s_%d" % (lv, idx)
        _zline = it.get("src_z") or ""
        srczh = ('<p class="src-zh">%s</p>' % B.esc(_zline)) if _zline else ""
        cards.append("""
<article class="card" id="%(id)s" data-y="%(y)s" data-cls="%(cls)s" data-key="%(key)s">
  <div class="card-top">
    <span class="date">%(y)s · %(p)s</span>
    <span class="tag %(cls)s">%(lab)s</span>
    <span class="tag plain">%(typ)s</span>
    <span class="words">%(wc)d 词</span>
  </div>
  <h3>%(cn)s</h3>
  <div class="src"><span class="src-h">原题 Directions<span class="src-tip">紫＝真正要你写的内容　黑＝每次都一样的套话</span></span><p>%(src)s</p>%(srczh)s</div>
  <div class="body">
    <div class="col en"><p>%(en)s</p></div>
    <div class="col zh"><p>%(zh)s</p></div>
  </div>
  %(chips)s
  <button class="copy" data-target="%(id)s">复制英文</button>
</article>""" % dict(id=pid, y=it["y"], cls=cls, key=B.esc(it["cn"] + it["en_prompt"] + it["typ"]),
                     p=it["p"], lab=lab, typ=it["typ"], wc=it["wc"], cn=B.esc(it["cn"]),
                     src=B.srchtml(it["src"]), en=phone, zh=zhp, srczh=srczh,
                     chips=B.slot_chips(it["f"], it["z"])))
    sections = []
    for y in years:
        group = [c for c, it in zip(cards, items) if it["y"] == y]
        sections.append('<section class="year" id="y%s_%d"><h2><span>%s</span><em>%d 篇</em></h2>%s</section>'
                        % (y.replace(".", "-"), lv, y, len(group), "".join(group)))
    cnt = {}
    for it in items:
        cnt[it["y"]] = cnt.get(it["y"], 0) + 1
    nav_top = "".join('<button class="ybtn" data-goto="y%s_%d">%s</button>' % (y.replace(".", "-"), lv, y) for y in years)
    nav_rail = "".join('<button class="ybtn" data-goto="y%s_%d"><span>%s</span><i>%d</i></button>'
                       % (y.replace(".", "-"), lv, y, cnt[y]) for y in years)
    return dict(sections="".join(sections), nav_top=nav_top, nav_rail=nav_rail,
                n=len(items), years=years,
                wc=(min(i["wc"] for i in items), max(i["wc"] for i in items)))

D4 = deck(I4, 4)
D6 = deck(I6, 6)

css = B.HTML.split("<style>")[1].split("</style>")[0]
css += """
.src p.src-zh{margin:9px 0 0;padding-top:8px;border-top:1px dashed #e3d8c2;
  font-family:"Noto Sans SC","Microsoft YaHei",sans-serif;font-size:14.5px;line-height:1.8;color:#6f6250;
  text-align:left;letter-spacing:.01em}
.src p.src-zh::before{content:"题意";display:inline-block;margin-right:8px;padding:1px 7px;border-radius:3px;
  background:#efe4fb;color:#4a2a72;font-size:12px;letter-spacing:.12em}
.switch-row{display:flex;align-items:center;gap:12px;margin:2px 0 16px;flex-wrap:wrap}
.switch-lab{font-family:"Noto Sans SC",sans-serif;font-size:12px;letter-spacing:.22em;color:#a8946f}
.switch{display:inline-flex;background:#fffdf8;border:1px solid var(--line);border-radius:999px;padding:3px;
  box-shadow:0 1px 3px rgba(0,0,0,.04);gap:3px}
.switch button{font-family:"Noto Sans SC",sans-serif;font-size:13.5px;border:1px solid transparent;background:none;
  padding:6px 16px;border-radius:999px;cursor:pointer;letter-spacing:.06em;transition:.2s}
.switch button.b4{color:#3a5f8a;border-color:#cddcec;background:#f2f7fc}
.switch button.b6{color:#5b3f8f;border-color:#ded1f0;background:#f7f2fd}
.switch button.b4.on{color:#fff;border-color:transparent;background:linear-gradient(135deg,#2f5178,#5b8cbd);
  box-shadow:0 2px 8px rgba(47,81,120,.28)}
.switch button.b6.on{color:#fff;border-color:transparent;background:linear-gradient(135deg,#57388f,#9375c9);
  box-shadow:0 2px 8px rgba(87,56,143,.28)}
.switch button:hover{transform:translateY(-1px)}
[hidden]{display:none !important}
/* ---------- 骨架速览 ---------- */
.skel{max-width:1300px;margin:0 auto;padding:0 28px 10px}
.skel-in{background:linear-gradient(180deg,#fffdf8 0%,#fffbf2 100%);border:1px solid #e8dcc6;
  border-radius:14px;padding:26px 30px 24px;box-shadow:0 2px 12px rgba(120,96,50,.06)}
.skel-hd{display:flex;align-items:baseline;gap:12px;border-bottom:1px solid #efe4cf;
  padding-bottom:12px;margin-bottom:12px}
.skel-hd h2{margin:0;font-family:"Noto Serif SC","Songti SC",serif;font-size:19px;font-weight:700;
  color:#12233a;letter-spacing:.08em}
.skel-hd .tag{font-family:"Noto Sans SC",sans-serif;font-size:12px;letter-spacing:.18em;color:#a8823f}
.skel .hint{margin:0 0 16px;font-family:"Noto Sans SC",sans-serif;font-size:13px;color:#9a8a6d;line-height:1.9}
.skel .body{gap:30px}
.skel .col p{margin:0 0 14px}
.pt2{font-style:normal;font-size:0.62em;color:#b3a58b;margin-left:4px;letter-spacing:0;vertical-align:0.2em}
.ph{color:#c0392b;font-weight:700;border-bottom:1.5px solid #eeb3ac;padding:0 1px}
.skel .pt{font-style:normal;font-size:0.68em;color:#a9997d;margin:0 3px 0 1px;letter-spacing:0;vertical-align:0.12em;white-space:nowrap}
.sk-tabs{display:flex;flex-wrap:wrap;gap:8px;margin:2px 0 18px}
.sk-t{font-family:"Noto Sans SC",sans-serif;font-size:13px;letter-spacing:.04em;color:#6d6455;
  background:#fffdf8;border:1px solid #e8dcc6;border-radius:999px;padding:6px 15px;cursor:pointer;
  transition:.18s}
.sk-t.t1{background:linear-gradient(135deg,#12233a,#3a5a80);border-color:transparent;color:#fff}
.sk-t.t2{background:linear-gradient(135deg,#8a4a30,#b4714f);border-color:transparent;color:#fff}
.sk-t.t3{background:linear-gradient(135deg,#a8823f,#c9a86b);border-color:transparent;color:#fff}
.sk-t.t4{background:#f6efe1;border-color:#e2d3b6;color:#7a6f5c}
.sk-t:hover{filter:brightness(1.05);transform:translateY(-1px)}
.sk-t.on{outline:2px solid rgba(18,35,58,.26);outline-offset:2px;
  box-shadow:0 3px 10px rgba(18,35,58,.16)}
.sk-t.t4.on{outline-color:#a8823f;background:#efe3cb;color:#12233a}
.sk-pane{display:none}
.sk-pane.on{display:block}
.px-note{font-family:"Noto Sans SC",sans-serif;font-size:12.5px;color:#9a8a6d;margin:0 0 14px}
.skel-alt{margin-top:6px;padding-top:14px;border-top:1px dashed #e8dcc6}
.alt-h{font-family:"Noto Sans SC",sans-serif;font-size:12px;letter-spacing:.16em;color:#a8823f;margin-bottom:8px}
.exl{display:grid;gap:0}
.exl-r{display:grid;grid-template-columns:1.15fr 1fr;gap:24px;padding:9px 0;border-top:1px solid #f1e8d6}
.exl-r:first-child{border-top:none}
.exl-e{font-family:"Times New Roman",Times,Georgia,serif;font-size:16.5px;line-height:1.7;color:#1b2b3f}
.exl-z{font-family:"Noto Sans SC",sans-serif;font-size:13px;line-height:1.8;color:#5d6b7a}
.exl-t{display:inline-block;margin-left:8px;font-size:11px;color:#a8823f;letter-spacing:.06em}
.ft-wrap{overflow-x:auto}
table.ft{width:100%;border-collapse:collapse;font-family:"Noto Sans SC",sans-serif;font-size:12.5px}
table.ft th{font-weight:600;color:#8a6d3b;text-align:left;padding:7px 8px;border-bottom:1px solid #e8dcc6;
  font-size:11.5px;letter-spacing:.06em;white-space:nowrap}
table.ft td{padding:7px 8px;border-bottom:1px solid #f4ecdc;vertical-align:top;line-height:1.65;color:#4a5866}
table.ft tr:nth-child(even) td{background:#fffdf7}
table.ft td.ft-k{font-family:"Times New Roman",serif;font-size:14px;color:#b0463c;white-space:nowrap}
table.ft td.ft-t{color:#1b2b3f;font-weight:600;white-space:nowrap}
table.ft td.ft-ok{color:#2f6b4f}
table.ft td.ft-no{color:#a3473d}
table.rb td.rb-f{font-weight:700;color:#b0463c;white-space:nowrap;font-size:13px}
table.rb td.rb-n{color:#4a5866}
.up-g{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.up-b{background:#fffdf7;border:1px solid #f0e6d2;border-radius:8px;padding:11px 13px}
.up-t{font-family:"Noto Sans SC",sans-serif;font-size:11.5px;letter-spacing:.05em;color:#a8823f;margin-bottom:6px}
.up-e{font-family:"Times New Roman",Times,Georgia,serif;font-size:16px;line-height:1.7;color:#1b2b3f}
.up-z{font-family:"Noto Sans SC",sans-serif;font-size:12px;line-height:1.75;color:#7c8a99;margin-top:5px}
table.ft td.uw-w{font-family:"Times New Roman",serif;color:#a3473d;white-space:nowrap}
table.ft td.uw-n{color:#2f6b4f}
table.ft td.uw-z{color:#8b97a4;white-space:nowrap}
.alt-row{display:grid;grid-template-columns:1fr 1fr;gap:30px;padding:11px 0;border-top:1px solid #f1e8d6}
.alt-row.first{border-top:none}
.al-t{grid-column:1/-1;font-family:"Noto Sans SC",sans-serif;font-size:12px;color:#a8823f;
  letter-spacing:.08em;margin-bottom:3px}
.al-en{font-family:"Times New Roman",Times,Georgia,serif;font-size:17.5px;line-height:1.75;color:#1b2b3f;
  text-align:justify}
.al-zh{font-family:"Noto Sans SC",sans-serif;font-size:16px;line-height:1.95;color:#55606e;
  border-left:1px dashed var(--line);padding-left:22px}
@media (max-width:820px){
  .skel{padding:0 18px 8px}
  .skel-in{padding:18px 16px 16px;border-radius:12px}
  .skel-hd h2{font-size:17px}
  .skel .body{grid-template-columns:1fr;gap:10px}
  .skel .col.zh{border-left:none;padding-left:0;border-top:1px dashed var(--line);padding-top:12px}
  .alt-row{grid-template-columns:1fr;gap:8px}
  .al-zh{border-left:none;padding-left:0}
}

/* ---------- 顶部寄语 ---------- */
.lovebar{position:relative;z-index:5;padding:15px 28px 13px;text-align:center;
  font-family:"Noto Serif SC","Songti SC",serif;font-size:17px;letter-spacing:.5em;
  text-indent:.5em;color:#a8823f;background:linear-gradient(180deg,#fffaf0 0%,#f7f3ea 100%);
  border-bottom:1px solid #efe4cf}
@media (max-width:820px){
  .lovebar{padding:12px 18px 11px;font-size:15px;letter-spacing:.4em}
}

.switch button{font-size:13.5px}
"""

def page(lv, D, title, kicker, h1, sub, stats, filters):
    filt = "".join('<button class="fbtn%s" data-f="%s">%s</button>'
                   % (" on" if k == 0 else "", f, lab) for k, (f, lab) in enumerate(filters))
    filters_top = "".join('<button class="fbtn%s" data-f="%s">%s</button>'
                          % (" on" if k == 0 else "", f, short) for k, (f, short) in enumerate(filters))
    return """
<div class="lvwrap" id="lv%(lv)d">
<header class="hero">
  <div class="kicker">%(kicker)s</div>
  <h1>%(h1)s</h1>
  <div class="switch-row">
    <span class="switch-lab">切换考试</span>
    <div class="switch"><button class="b4 on" data-lv="4">四级 CET-4</button><button class="b6" data-lv="6">六级 CET-6</button></div>
  </div>
  <p class="sub">%(sub)s</p>
  <div class="stats">
    <div class="stat"><b>%(n)d</b><span>真题道数</span></div>
    <div class="stat"><b>%(yrs)d</b><span>覆盖年份</span></div>
    <div class="stat"><b>7</b><span>每篇只填</span></div>
    <div class="stat"><b>%(w0)d–%(w1)d</b><span>词数区间</span></div>
  </div>
</header>
<aside class="rail">
  <div class="rail-brand"><b>%(n)d 篇 · 模板套用</b><span>%(brand)s</span></div>
  <div class="rail-search"><input class="qin" placeholder="搜关键词"></div>
  <div class="rail-scroll">
    <div class="rail-h">分 类</div>
    %(filt)s
    <div class="rail-h">年 份</div>
    %(nav_rail)s
  </div>
  <div class="rail-foot">高亮＝考场上<br>要替换的名词</div>
</aside>
<nav class="topnav">
  <div class="nav-in">
    <div class="years">%(nav_top)s</div>
    <div class="filters">
      %(filters_top)s
    </div>
    <div class="search"><input class="qin" placeholder="搜题目关键词"></div>
  </div>
</nav>
<main>
%(sections)s
<div class="empty">没有匹配的题目，换个词试试。</div>
</main>
<footer>%(foot)s</footer>
</div>""" % dict(lv=lv, kicker=kicker, h1=h1, sub=sub, n=D["n"], yrs=len(D["years"]),
                w0=D["wc"][0], w1=D["wc"][1], brand=title, filt=filt, nav_rail=D["nav_rail"],
                nav_top=D["nav_top"], sections=D["sections"], foot=stats[5],
                filters_top=filters_top)

_CIRC = "①②③④⑤⑥⑦⑧"
def _en(t):
    return t.format(N1="①", N2="②", N3="③", N4="④", N5="⑤", N6="⑥", N7="⑦", N8="⑧")
def _zh(t):
    for i, c in enumerate(_CIRC, 1):
        t = t.replace("{%d}" % i, c)
    return t
def _mark(t, zh=False, kind="A"):
    _en_ty = {"短": "phr", "句": "sent", "词": "n", "时间": "time", "-ing": "-ing", "to": "to", "价": "price"}
    ty = {k: {"zh": z, "en": _en_ty.get(z, z)} for (_c, z, k) in B.slot_types(kind)}
    sn = B.slot_sent(kind)
    for i, c in enumerate(_CIRC, 1):
        key = "N%d" % i
        n = sn.get(key)
        _t = ty.get(key, {"zh": "短", "en": "phr"})
        tag = _t["zh"] if zh else _t["en"]
        lab = tag + ((" 第%d句" % n) if (n and zh) else ((" S%d" % n) if n else ""))
        t = t.replace(c, '<b class="ph">%s</b><i class="pt">%s</i>' % (c, lab))
    return t

_ALTS = [("处境型 · 关系/挑战/变化", B.S_P3, B.S_Z3, "A"),
         ("二选一 · 两个方案择一（多一句显式选择，全篇 10 句）", B.C_P3, B.C_Z3, "A"),
         ("好处型 · 某工具/做法的好处", B.A7_P3, B.A7_Z3, "A7"),
         ("高档收尾 · 倒装（冲 12 分用，换掉第三段最后一句）",
          "Only when {N5} is written into a timetable does the argument about {N1} stop being a test of will.",
          "只有当⑤被写进课表，关于①的争论才不再是意志的考验。", "A")]
_alt_rows = "".join(
    '<div class="alt-row"><div class="al-t">%s</div><div class="al-en">%s</div><div class="al-zh">%s</div></div>'
    % (lab, _mark(_en(e), False, kd), _mark(_zh(z), True, kd)) for lab, e, z, kd in _ALTS)

import skel as _skel_mod
SKEL = _skel_mod.build(B, I4, _mark, _en, _zh, _alt_rows, B.A_P2E, B.A_Z2E)
SKEL6 = _skel_mod.build(B, I4, _mark, _en, _zh, _alt_rows)

P4 = page(4, D4, "CET-4 WRITING", "CET-4 · Writing · 2016.6 – 2024.6",
          "52 道真题，一套骨架、四套收尾",
          "每一篇都由同一套 9 句生成：只换 7 个名词和 1 句你自己的例子（高亮处）。骨架不动，只在题型上换一句收尾——争议型照背，处境型（关系／挑战／变化）换“可以计划”，二选一换“三个检验”，好处型换“三个习惯”。2026 起模板句超 30% 会降档，填词请写具体的人、时间、数字。",
          [0, "", "", "", 52,
           "数据来源：2016.6–2024.6 历年四级真题题干；2022.12 三套按公开真题补录。"],
          [("all", "全部 52 篇"), ("a", "主干 9 句 · 31"), ("b", "应用文壳 · 15"), ("c", "广告·新闻稿 · 6")])

P6 = page(6, D6, "CET-6 WRITING", "CET-6 · Writing · 2016.6 – 2023.12",
          "51 道六级真题，同一套骨架",
          "六级字数 150–200，骨架仍是那 9 句，只是话题更抽象：谚语评论、图表、现象＋措施。填词照样只换 7 个名词。图表题先用一句话报数，再进骨架；给了开头句的题，第一句照抄题目。",
          [0, "", "", "", 51,
           "数据来源：2016.6–2023.12 历年六级真题题干；2024.6 为扫描版暂未收。"],
          [("all", "全部 51 篇"), ("a", "议论文 · 9 句"), ("b", "好处型")])

JS = r"""
const wrappers=[...document.querySelectorAll('.lvwrap')];
let lv='4', filter='all';
const act=()=>document.getElementById('lv'+lv);
function render(){
  const box=act(); if(!box) return;
  const k=(box.querySelector('.qin').value||'').trim().toLowerCase();
  let n=0;
  box.querySelectorAll('.card').forEach(c=>{
    const okF=(filter==='all')||(c.dataset.cls===filter);
    const okK=!k||c.dataset.key.toLowerCase().includes(k);
    const show=okF&&okK; c.classList.toggle('hide',!show); if(show)n++;
  });
  box.querySelectorAll('.year').forEach(s=>{
    const vis=[...s.querySelectorAll('.card')].some(c=>!c.classList.contains('hide'));
    s.style.display=vis?'':'none';
  });
  const e=box.querySelector('.empty'); if(e) e.style.display=n?'none':'block';
}
let obs=null;
function bindScroll(){
  if(obs) obs.disconnect();
  const box=act(); if(!box) return;
  obs=new IntersectionObserver(es=>{
    es.forEach(e=>{ if(e.isIntersecting){
      const id=e.target.id;
      box.querySelectorAll('.ybtn').forEach(x=>x.classList.toggle('on',x.dataset.goto===id));
      const on=box.querySelector('.rail .ybtn.on');
      if(on){const sc=on.closest('.rail-scroll');
        if(sc){const t=on.offsetTop-sc.offsetTop;
          if(t<sc.scrollTop||t>sc.scrollTop+sc.clientHeight-40) sc.scrollTo({top:t-90,behavior:'smooth'});}}
    }});
  },{rootMargin:'-45% 0px -50% 0px'});
  box.querySelectorAll('.year').forEach(s=>obs.observe(s));
}
function setLv(v){
  lv=v;
  wrappers.forEach(w=>{w.hidden=(w.id!=='lv'+v);});
  document.querySelectorAll('.switch button').forEach(b=>b.classList.toggle('on',b.dataset.lv===v));
  filter='all'; act().querySelectorAll('.fbtn').forEach(b=>b.classList.toggle('on',b.dataset.f==='all'));
  location.hash=v==='6'?'cet6':'cet4';
  bindScroll(); render(); window.scrollTo({top:0});
}
document.addEventListener('click',e=>{
  const yb=e.target.closest('.ybtn');
  if(yb){const t=document.getElementById(yb.dataset.goto); if(t)t.scrollIntoView({behavior:'smooth',block:'start'});
    const box=act(); box.querySelectorAll('.ybtn').forEach(x=>x.classList.remove('on')); yb.classList.add('on'); return;}
  const fb=e.target.closest('.fbtn');
  if(fb){filter=fb.dataset.f; const box=act();
    box.querySelectorAll('.fbtn').forEach(x=>x.classList.toggle('on',x.dataset.f===filter)); render(); return;}
  const sw=e.target.closest('.switch button');
  if(sw){setLv(sw.dataset.lv); return;}
  const cp=e.target.closest('.copy');
  if(cp){const card=document.getElementById(cp.dataset.target);
    const txt=[...card.querySelectorAll('.col.en p')].map(p=>p.innerText.trim()).join('\n\n');
    navigator.clipboard.writeText(txt).then(()=>{cp.textContent='已复制';})
      .catch(()=>{cp.textContent='复制失败';});
    setTimeout(()=>{cp.textContent='复制英文';},1400); return;}
});
document.addEventListener('input',e=>{
  if(e.target.classList.contains('qin')){
    const box=act(); box.querySelectorAll('.qin').forEach(o=>{if(o!==e.target)o.value=e.target.value;});
    render();
  }
});
document.addEventListener('click', function(e){
  const t = e.target.closest('.sk-t'); if(!t) return;
  const box = t.closest('.skel');
  box.querySelectorAll('.sk-t').forEach(b=>b.classList.toggle('on', b===t));
  box.querySelectorAll('.sk-pane').forEach(p=>p.classList.toggle('on', p.dataset.sk===t.dataset.sk));
});
setLv(location.hash==='#cet6'?'6':'4');
"""

P4 = P4.replace('<aside class="rail">', SKEL + '<aside class="rail">', 1)
P6 = P6.replace('<aside class="rail">', SKEL6 + '<aside class="rail">', 1)

HTML = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>四六级写作 · 真题模板套用</title>
<style>%s</style>
</head>
<body>
<div class="lovebar">我爱你</div>
%s
%s
<script>%s</script>
</body>
</html>""" % (css, P4, P6, JS)

out = WS / "四六级模板套用.html"
out.write_text(HTML, encoding="utf-8")
print("CET4", D4["n"], D4["wc"], "| CET6", D6["n"], D6["wc"])
print("size KB", round(len(HTML.encode()) / 1024, 1))
bad6 = [(i["y"], i["p"], i["wc"]) for i in I6 if i["wc"] < 150 or i["wc"] > 200]
print("CET6 out of 150-200:", bad6)

