# -*- coding: utf-8 -*-
"""生成「填词助手」页：真题库空位 + 陌生题兜底 + 跑题自检。"""
import json, pathlib, re

ROOT = pathlib.Path(r"E:\考研\01_备考科目\四级")
OUT = ROOT / "github发布" / "填词助手.html"
SRC = ROOT / "github发布" / "内容源.json"

# ---------- 骨架（与 site 一致）----------
SK = {
    "A": {
        "p1": "What looks like a question about {N1} is really a question about {N2}. It is less a test of will than a test of arrangement.",
        "p2": "The part people point to is {N3}. I saw it last term: {N8}. What it misses is the cost somebody else carries: {N4}. Closing it takes habit, not resolve: a resolve lasts a week, a habit lasts a term.",
        "p3": "The remedy is not a new slogan but three arrangements: {N5}, {N6}, and {N7}. None of them needs much money, and each fits into an ordinary week. Put that way, the argument about {N1} stops being a test of will and becomes something a timetable can settle.",
        "z1": "看起来是一个关于{1}的问题，其实是关于{2}的问题。它不像意志的考验，更像安排的考验。",
        "z2": "大家最先指着的是{3}。我上学期就见过：{8}。它漏掉的是别人替我们承担的那一份代价：{4}。要补上这一块，靠的是习惯，不是决心：决心撑一周，习惯撑一学期。",
        "z3": "解法不是一句新口号，而是三处安排：{5}、{6}、{7}。它们都不太花钱，而且每一处都能放进普通的一周里。这样看，关于{1}的争论就不再是意志的考验，而变成时间表上能解决的事。",
        "need": "N1 N2 N3 N4 N5 N6 N7 N8",
    },
    "C": {
        "p1": "What looks like a question about {N1} is really a question about {N2}. It is less a test of will than a test of arrangement.",
        "p2": "The part people point to is {N3}. I saw it last term: {N8}. What it misses is the cost somebody else carries: {N4}. Between a choice that looks brave in June and one that still works three years later, only the second is worth defending.",
        "p3": "I would take the second, and the reason is arithmetic rather than courage. The decision needs three tests: {N5}, {N6}, and {N7}. Each can be answered before the term ends. Put that way, the choice about {N1} stops being a bet on luck and becomes three questions you can answer.",
        "z1": "看起来是一个关于{1}的问题，其实是关于{2}的问题。它不像意志的考验，更像安排的考验。",
        "z2": "大家最先指着的是{3}。我上学期就见过：{8}。它漏掉的是别人替我们承担的那一份代价：{4}。在“六月里显得勇敢的选择”和“三年后还能成立的选择”之间，只有后者值得辩护。",
        "z3": "我会选后者，理由是算账，不是勇气。这个决定需要三个检验：{5}、{6}、{7}。每一条都能在这个学期结束前回答。这样看，关于{1}的选择就不再是赌运气，而是三个可以回答的问题。",
        "need": "N1 N2 N3 N4 N5 N6 N7 N8",
    },
    "A7": {
        "p1": "What looks like a question about {N1} is really a question about {N2}. What matters is not the first try but the habit it leaves behind.",
        "p2": "The part people point to is {N3}. I saw it last term: {N8}. What it can hide is the cost somebody else carries: {N4}. Closing it takes habit, not resolve: a burst of effort lasts a week, a habit lasts a term.",
        "p3": "Its value is not a slogan but three habits: {N5}, {N6}, and {N7}. None of them needs much money, and each fits into an ordinary week. Put that way, the argument about {N1} is no longer about one good week but about the habit.",
        "z1": "看起来是一个关于{1}的问题，其实是关于{2}的问题。要紧的不是第一次尝试，而是它留下的习惯。",
        "z2": "大家最先指着的是{3}。我上学期就见过：{8}。它可能遮住的是别人替我们承担的那一份代价：{4}。要补上这一块，靠的是习惯，不是决心：一阵猛劲撑一周，习惯撑一学期。",
        "z3": "它的价值不是一句口号，而是三个习惯：{5}、{6}、{7}。它们都不太花钱，而且每一个都能装进普通的一周里。这样看，关于{1}的争论就不再是“这一周做得好不好”，而是“留下哪个习惯”。",
        "need": "N1 N2 N3 N4 N5 N6 N7 N8",
    },
    "A6": {
        "p1": "What looks like a question about {N1} is really a question about {N2}. It is less a test of will than a test of arrangement, and arrangements can be written down.",
        "p2": "The part people point to is {N3}. That is the easy thing to see, and it is where most advice stops. What it misses is the cost somebody else carries: {N4}. Closing it takes habit, not resolve: a resolve lasts a week, a habit lasts a term.",
        "p3": "The remedy is not a new slogan but three arrangements: {N5}, {N6}, and {N7}. None of them needs much money, and each fits into an ordinary week. Put that way, the argument about {N1} stops being a test of will and becomes something a timetable can settle.",
        "z1": "看起来是一个关于{1}的问题，其实是关于{2}的问题。它不像意志的考验，更像安排的考验——而安排是可以写下来的。",
        "z2": "大家最先指着的是{3}。它摆在明面上，而多数建议也就停在这里。它漏掉的是别人替我们承担的那一份代价：{4}。要补上这一块，靠的是习惯，不是决心：决心撑一周，习惯撑一学期。",
        "z3": "解法不是一句新口号，而是三处安排：{5}、{6}、{7}。它们都不太花钱，而且每一处都能放进普通的一周里。这样看，关于{1}的争论就不再是意志的考验，而变成时间表上能解决的事。",
        "need": "N1 N2 N3 N4 N5 N6 N7",
    },
}

data = json.loads(SRC.read_text(encoding="utf-8"))
BAD_TYPE = re.compile(r"应用文|广告|新闻稿|投稿|提案|报告|信")

topics = []
for lv, key in (("4", "四级"), ("6", "六级")):
    for it in data[key]:
        k = it["题型"]
        if BAD_TYPE.search(k):
            continue
        if lv == "6":
            kind = "A6"
        elif "二选一" in k:
            kind = "C"
        elif it.get("样式") == "A7":
            kind = "A7"
        else:
            kind = "A"
        slots = {n: it["空位"].get(n, {"英文": "", "中文": ""}) for n in ("N1", "N2", "N3", "N4", "N5", "N6", "N7", "N8")}
        topics.append({
            "id": it["id"], "lv": lv, "y": it["年份"], "v": it["卷次"], "t": it["标题"],
            "k": k, "kind": kind, "e": it["题干英文"], "z": it["中文题意"],
            "s": {n: [v["英文"], v["中文"]] for n, v in slots.items()},
        })

CSS = r"""
*{box-sizing:border-box}
:root{--paper:#f7f3ea;--card:#fffdf7;--ink:#16273d;--ink2:#4b5f76;--line:#e2d9c6;
--gold:#a8823f;--gold2:#c9a76a;--navy:#1b3a5c;--red:#b3402f;--green:#2f6b4f}
body{margin:0;background:var(--paper);color:var(--ink);font-family:"Noto Sans SC","Microsoft YaHei",sans-serif;line-height:1.75}
.wrap{max-width:1080px;margin:0 auto;padding:26px 20px 80px}
.top{display:flex;align-items:baseline;justify-content:space-between;gap:14px;flex-wrap:wrap;border-bottom:2px solid var(--navy);padding-bottom:12px;margin-bottom:16px}
h1{font-family:"Times New Roman",serif;font-size:26px;margin:0}
h1 small{font-family:"Noto Sans SC",sans-serif;font-size:12px;color:var(--gold);letter-spacing:.22em;margin-left:10px}
.nav{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:14px}
.tab{font-family:inherit;font-size:13px;padding:7px 15px;border-radius:20px;border:1px solid var(--line);background:#fff;color:var(--ink2);cursor:pointer}
.tab.on{background:var(--navy);border-color:var(--navy);color:#f8f4ea}
.card{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:18px 20px;margin-bottom:16px}
.pane{display:none}.pane.on{display:block}
select,input[type=text],textarea{font-family:inherit;font-size:13.5px;padding:7px 10px;border:1px solid var(--line);border-radius:4px;background:#fff;color:var(--ink);outline:none}
select{max-width:560px}
textarea{width:100%;min-height:96px;line-height:1.8}
button{font-family:inherit;font-size:13.5px;padding:8px 16px;border-radius:4px;border:1px solid var(--navy);background:var(--navy);color:#f8f4ea;cursor:pointer}
button.ghost{background:transparent;color:var(--navy)}
button.gold{background:var(--gold);border-color:var(--gold)}
button:hover{filter:brightness(1.1)}
.row{display:flex;gap:10px;flex-wrap:wrap;align-items:center}
.hint{font-size:12.5px;color:#8b7a5c;margin:6px 0 0}
.src{font-family:"Times New Roman",Georgia,serif;font-size:15px;line-height:1.9;color:#20334a;background:#fdfbf3;border-left:3px solid var(--gold2);padding:12px 14px;border-radius:0 4px 4px 0;margin:10px 0}
.src b{font-family:"Noto Sans SC";font-size:11px;letter-spacing:.12em;color:var(--gold);display:block;margin-bottom:4px}
table{width:100%;border-collapse:collapse;font-size:13px;margin-top:10px}
th{text-align:left;font-size:11.5px;letter-spacing:.1em;color:#8b7a5c;font-weight:600;padding:6px 8px;border-bottom:1px solid var(--line)}
td{padding:7px 8px;border-bottom:1px solid #f0e9d9;vertical-align:top}
td.n{font-family:"Times New Roman",serif;color:var(--gold);white-space:nowrap}
td input{width:100%;font-family:"Times New Roman",Georgia,serif;font-size:14px;border:1px solid #e8dfcb;border-radius:3px;padding:5px 7px;background:#fffef9}
td .zh{font-size:12px;color:#8b7a5c;margin-top:2px}
.out{font-family:"Times New Roman",Georgia,serif;font-size:16px;line-height:2;color:#1d3047;white-space:pre-wrap;background:#fdfbf3;border:1px dashed #e0d3b8;border-radius:6px;padding:16px 18px}
.out-zh{font-size:13px;color:var(--ink2);line-height:1.9;margin-top:12px;white-space:pre-wrap}
.chip{display:inline-block;font-size:12.5px;padding:5px 11px;margin:4px 6px 0 0;border:1px solid var(--line);border-radius:15px;background:#fff;cursor:pointer;color:var(--ink2)}
.chip.on{background:var(--navy);color:#f8f4ea;border-color:var(--navy)}
.check{border-left:3px solid var(--line);padding:9px 0 9px 12px;margin:9px 0;font-size:13.5px}
.check.ok{border-color:var(--green)}
.check.bad{border-color:var(--red)}
.check .h{font-size:12px;color:var(--ink2);letter-spacing:.06em;margin-bottom:3px}
.check .m{color:#33465c}
.tag{font-size:11px;padding:1px 7px;border-radius:9px;background:#eef3ee;color:#2f6b4f;margin-left:6px}
.tag.b{background:#f8ece9;color:#b3402f}
footer{text-align:center;font-size:12px;color:#9a8d76;margin-top:30px}
@media(max-width:680px){td:nth-child(3){display:none}}
"""

HTML = r"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>填词助手 · 选词，不造词</title>
<style>__CSS__</style>
</head>
<body>
<div class="wrap">
  <div class="top">
    <h1>填词助手<small>PICK · NOT INVENT</small></h1>
    <div class="row">
      <a href="./index.html" style="font-size:13px;color:var(--navy)">模板页</a>
      <a href="./默写模板.html" style="font-size:13px;color:var(--navy)">默写</a>
      <a href="./作文自测.html" style="font-size:13px;color:var(--navy)">自测</a>
    </div>
  </div>

  <div class="nav">
    <button class="tab on" data-p="p1">① 真题填词（__NT__ 套）</button>
    <button class="tab" data-p="p2">② 陌生题兜底</button>
    <button class="tab" data-p="p3">③ 跑题自检</button>
  </div>

  <!-- ① 真题 -->
  <div class="pane on" id="p1">
    <div class="card">
      <div class="row"><select id="pick"></select><span class="tag" id="ktag"></span></div>
      <div class="src" id="stem"></div>
      <div class="hint" id="stemzh"></div>
    </div>
    <div class="card">
      <div class="hint" style="margin:0 0 4px">下面是这套题已经配好的空位。<b>只改英文格</b>，中文格是给你对意思用的。</div>
      <div class="hint" id="tip1" style="margin:0 0 8px"></div>
      <table id="slotTable"></table>
      <div class="row" style="margin-top:14px">
        <button class="gold" id="gen">生成整篇</button>
        <button class="ghost" id="resetSlots">恢复原填法</button>
        <span class="hint" style="margin:0">词数 <b id="wc">0</b>（目标 150–175）</span>
      </div>
    </div>
    <div class="card" id="outBox" style="display:none">
      <div class="out" id="out"></div>
      <div class="out-zh" id="outzh"></div>
    </div>
  </div>

  <!-- ② 陌生题 -->
  <div class="pane" id="p2">
    <div class="card">
      <div class="hint" style="margin:0 0 6px">把题干整段粘进来（含 For this part ... no more than 180 words 也行）。</div>
      <textarea id="rawStem" placeholder="粘贴题干"></textarea>
      <div class="row" style="margin-top:10px"><button id="pickN1">抽候选话题句</button><span class="hint" style="margin:0">点一句作为 N1</span></div>
      <div id="chips" style="margin-top:6px"></div>
    </div>
    <div class="card">
      <table id="slotTable2"></table>
      <div class="row" style="margin-top:14px"><button class="gold" id="gen2">生成整篇</button><span class="hint" style="margin:0">没把握的格子右列有兜底写法</span></div>
    </div>
    <div class="card" id="outBox2" style="display:none">
      <div class="out" id="out2"></div>
      <div class="out-zh" id="outzh2"></div>
    </div>
  </div>

  <!-- ③ 自检 -->
  <div class="pane" id="p3">
    <div class="card">
      <div class="row"><select id="pick3"></select></div>
      <textarea id="myEssay" placeholder="把你写的作文粘进来" style="margin-top:10px;min-height:220px"></textarea>
      <div class="row" style="margin-top:12px"><button id="runCheck">开始自检</button></div>
    </div>
    <div class="card" id="checkBox" style="display:none"><div id="checks"></div><div class="hint" id="fix" style="margin-top:10px"></div></div>
  </div>

  <footer>空位只换名词短语；填不出具体做法时用“兜底三件套”，不会跑题，只是平淡。</footer>
</div>

<script id="app">
const TOPICS = __TOPICS__;
const SK = __SK__;
const $ = id => document.getElementById(id);
const SLOTS = ["N1","N2","N3","N4","N5","N6","N7","N8"];
const LABEL = {N1:"话题", N2:"真问题", N3:"看得见的好处", N4:"被忽略的代价", N5:"做法一", N6:"做法二", N7:"做法三", N8:"一件真事"};
const FALLBACK = {
  N2: ["who ends up paying for it", "which failure you could survive", "what it costs to keep going"],
  N5: "a weekly hour that is written into the timetable",
  N6: "the money it quietly takes",
  N7: "someone who checks whether it happened",
  N8: "a classmate of mine tried it for one term and stopped after the first month"
};

function fill(tpl, s){
  return tpl.replace(/\{N(\d)\}/g, (m, d) => {
    const v = (s["N" + d] || "").trim();
    return v || "___";
  });
}
function fillZh(tpl, s, zhMap){
  return tpl.replace(/\{(\d)\}/g, (m, d) => {
    const n = "N" + d;
    if (zhMap && zhMap[n]) return zhMap[n];
    const pair = s[n];
    if (Array.isArray(pair)) return pair[1] || "（空位）";
    return "（空位）";
  });
}
function essay(kind, slots, zhMap){
  const k = SK[kind] || SK.A;
  const en = [k.p1, k.p2, k.p3].map(x => fill(x, slots)).join("\n\n");
  const zh = [k.z1, k.z2, k.z3].map(x => fillZh(x, slots, zhMap)).join("\n\n");
  return {en, zh, n: (en.match(/[A-Za-z][A-Za-z'’\-]*/g) || []).length};
}

/* ---------- ① 真题 ---------- */
let cur = 0;
function initPick(){
  const sel = $("pick"), sel3 = $("pick3");
  let y = "", g1 = null, g3 = null;
  TOPICS.forEach((t, i) => {
    if (t.y !== y){
      y = t.y;
      g1 = document.createElement("optgroup"); g1.label = y; sel.appendChild(g1);
      g3 = document.createElement("optgroup"); g3.label = y; sel3.appendChild(g3);
    }
    const label = `${t.v} · ${t.t}`;
    const o = document.createElement("option"); o.value = i; o.textContent = label; g1.appendChild(o);
    const o3 = document.createElement("option"); o3.value = i; o3.textContent = label; g3.appendChild(o3);
  });
}
function loadTopic(i){
  cur = i;
  const t = TOPICS[i];
  $("stem").innerHTML = `<b>题干</b>${t.e}`;
  $("stemzh").textContent = t.z;
  $("ktag").textContent = (t.lv === "4" ? "四级" : "六级") + " · " + t.k + " · " + t.kind;
  const k = SK[t.kind] || SK.A;
  const need = k.need.split(" ");
  $("tip1").innerHTML = `这套用 <b>${t.kind}</b> 骨架，要填 ${need.length} 个空位（${need.join(" / ")}）。` +
    `下面已经是配好的填法，<b>先把它们当答案读一遍</b>，再试着改成你自己的东西。`;
  const rows = need.map(n => {
    const v = t.s[n] || ["", ""];
    return `<tr><td class="n">${n}</td><td style="color:#8b7a5c;font-size:12px">${LABEL[n] || ""}</td>` +
      `<td><input data-n="${n}" value="${(v[0] || "").replace(/"/g, "&quot;")}" placeholder="填英文名词短语">` +
      `<div class="zh">${v[1] || ""}</div></td></tr>`;
  }).join("");
  $("slotTable").innerHTML = `<tr><th>位</th><th>该填什么</th><th>英文 / 中文</th></tr>` + rows;
  $("outBox").style.display = "none";
}
function readSlots(){
  const s = {};
  $("slotTable").querySelectorAll("input[data-n]").forEach(inp => { s[inp.dataset.n] = inp.value; });
  return s;
}
function gen1(){
  const t = TOPICS[cur], s = readSlots();
  const zhMap = {};
  SLOTS.forEach(n => { zhMap[n] = (t.s[n] || [])[1] || ""; });
  const r = essay(t.kind, s, zhMap);
  $("out").textContent = r.en;
  $("outzh").textContent = r.zh;
  $("wc").textContent = r.n;
  $("outBox").style.display = "block";
  window.__curEssay = r.en;
}

/* ---------- ② 陌生题 ---------- */
const STOPW = new Set(("for this part you are allowed minutes to write an essay suppose that your should least more than words no " +
"the and or of in on at to from by with about as is are be been being was were will would can could may must it its this that these those such " +
"which who whom whose what when where while whether there here i we you they he she my our us them their one two some many much").split(/\s+/));

function pickCandidates(){
  const raw = $("rawStem").value.replace(/\s+/g, " ").trim();
  if (raw.length < 10){ alert("先粘题干。"); return; }
  const cand = [];
  const push = s => {
    s = (s || "").trim().replace(/^["“]|["”]$/g, "").replace(/[.,;]$/, "").trim();
    if (!s || s.split(/\s+/).length < 2) return;
    if (cand.some(x => x.toLowerCase() === s.toLowerCase())) return;
    cand.push(s);
  };
  let m = raw.match(/essay (?:on|about) (?:the importance of |the value of |the benefits of )?([^.;]+)/i);
  if (m) push(m[1].replace(/^["“]|["”]$/g, ""));
  m = raw.match(/(whether [^.;]+)/i);
  if (m) push(m[1].split(/\s+(?:some people|others|write|you should|what is your)\b/i)[0]);
  raw.split(/(?<=[.;])\s+/).forEach(s => {
    if (!/you are allowed|no more than|at least \d+ words|for this part|write an essay/i.test(s)) push(s);
  });
  const list = cand.slice(0, 5);
  $("chips").innerHTML = list.map((s, i) => `<span class="chip" data-i="${i}">${s.length > 110 ? s.slice(0, 108) + "…" : s}</span>`).join("");
  $("chips").querySelectorAll(".chip").forEach(c => c.onclick = () => {
    $("chips").querySelectorAll(".chip").forEach(x => x.classList.remove("on"));
    c.classList.add("on");
    window.__n1 = list[+c.dataset.i];
    const inp = document.querySelector('#slotTable2 input[data-n2="N1"]');
    if (inp) inp.value = window.__n1;
  });
  renderSlot2();
}
function renderSlot2(){
  const defs = {
    N1: "", N2: "who ends up paying for it", N3: "the benefit everyone already sees",
    N4: "the cost that arrives later", N5: "a habit written into the timetable",
    N6: "the money it quietly takes", N7: "someone who checks whether it happened",
    N8: "a classmate of mine tried it for one term and stopped after the first month"
  };
  $("slotTable2").innerHTML = `<tr><th>位</th><th>该填什么</th><th>英文</th><th style="width:26%">兜底写法（照抄不会错）</th></tr>` +
    ["N1","N2","N3","N4","N5","N6","N7","N8"].map(n =>
      `<tr><td class="n">${n}</td><td style="color:#8b7a5c;font-size:12px">${LABEL[n]}</td>` +
      `<td><input data-n2="${n}" value="${n === "N1" ? "" : defs[n]}" placeholder="${n === "N1" ? "先点上面一句候选" : "英文"}"></td>` +
      `<td style="font-size:11.5px;color:#a08f70;font-family:'Times New Roman',serif">${
        n === "N1" ? "必须用题干里的那句" : defs[n]}</td></tr>`).join("");
}
function gen2(){
  const s = {};
  document.querySelectorAll("#slotTable2 input[data-n2]").forEach(i => { s[i.dataset.n2] = i.value; });
  if (!s.N1){ alert("先选一句作 N1，或自己填。"); return; }
  const r = essay("A", s, null);
  $("out2").textContent = r.en;
  $("outzh2").textContent = "陌生题没有配好的中文。把你填进去的英文逐句读一遍：读得懂、和题干问的是同一件事，就不用改。";
  $("outBox2").style.display = "block";
}

/* ---------- ③ 自检 ---------- */
function coreWords(stem){
  const w = (stem.toLowerCase().match(/[a-z][a-z'\-]{2,}/g) || []).filter(x => !STOPW.has(x));
  const seen = new Set(), out = [];
  for (const x of w){ if (!seen.has(x)){ seen.add(x); out.push(x); } }
  return out.slice(0, 12);
}
function runCheck(){
  const t = TOPICS[+$("pick3").value];
  const text = $("myEssay").value.trim();
  if (text.length < 40){ alert("先粘作文。"); return; }
  const low = " " + text.toLowerCase().replace(/[^a-z'\-]+/g, " ") + " ";
  const ws = (text.match(/[A-Za-z][A-Za-z'\-]*/g) || []).length;
  const keys = coreWords(t.e);
  const hit = keys.filter(k => low.includes(" " + k.slice(0, Math.min(6, k.length))));
  const firstPara = text.split(/\n+/)[0] || text.slice(0, 240);
  const firstHit = keys.some(k => firstPara.toLowerCase().includes(k.slice(0, Math.min(6, k.length))));

  const rows = [];
  rows.push({ok: firstHit, h:"① 第一段有没有题干原词", m: firstHit
    ? `有：${hit.slice(0,4).join(" / ")}`
    : `没有。<b>这是最容易判跑题的地方</b>：把 ${keys.slice(0,3).join(" / ")} 原词放进第一句。`});
  rows.push({ok: hit.length / Math.max(1, keys.length) >= 0.4, h:"② 题干实词覆盖", m:
    `命中 ${hit.length}/${keys.length}：${hit.join(" / ") || "一个都没命中"}`});

  let task = {ok:true, h:"③ 有没有回答题目问的那件事", m:"看起来回应了。"};
  if (/是否|该不该|whether/i.test(t.k + " " + t.e)){
    const stance = /(should|should not|shouldn't|ought to|must|i (do not |don't )?(think|believe)|in my (view|opinion)|i (agree|disagree)|it is (necessary|wise))/i.test(text);
    task = {ok:stance, h:"③ 有没有明确表态（这题问的是“该不该”）", m: stance ? "有立场词。" : "全文没有表态。至少写一句 <i>I think universities should ...</i>。"};
  } else if (/二选一|choice|which/i.test(t.k + " " + t.e)){
    const pick = /(i would (take|choose|prefer)|i (choose|prefer)|my choice|i'd rather)/i.test(text);
    task = {ok:pick, h:"③ 有没有显式选一个（这题是二选一）", m: pick ? "有选择句。" : "没选。加一句 <i>I would take the second...</i>。"};
  }
  rows.push(task);

  const wc = {ok: ws >= 120 && ws <= 200, h:`④ 词数 ${ws}`, m: ws < 120 ? `差 ${120-ws} 词，官方按档扣分。` : ws > 200 ? "超了 180 上限，删到 180 内。" : "在 120–180 安全区。"};
  rows.push(wc);

  const paras = text.split(/\n+/).filter(x => x.trim()).length;
  rows.push({ok: paras >= 3, h:`⑤ 段数 ${paras}`, m: paras >= 3 ? "三段完整。" : "少于三段，直接掉档，补成三段。"});

  $("checks").innerHTML = rows.map(r =>
    `<div class="check ${r.ok ? "ok" : "bad"}"><div class="h">${r.h}${r.ok ? '<span class="tag">过</span>' : '<span class="tag b">不过</span>'}</div><div class="m">${r.m}</div></div>`).join("");
  const bad = rows.filter(r => !r.ok).length;
  $("fix").innerHTML = bad === 0
    ? "五条全过：这篇不会被判跑题。剩下只看语言错误。"
    : `有 ${bad} 条不过。先补第 ① 条和第 ③ 条，这两条决定会不会被判跑题；②④⑤ 只影响档位。`;
  $("checkBox").style.display = "block";
}

/* ---------- 绑定 ---------- */
if (typeof document !== "undefined"){
document.addEventListener("DOMContentLoaded", () => {
  initPick();
  loadTopic(0);
  renderSlot2();
  document.querySelectorAll(".tab").forEach(b => b.onclick = () => {
    document.querySelectorAll(".tab").forEach(x => x.classList.remove("on"));
    document.querySelectorAll(".pane").forEach(x => x.classList.remove("on"));
    b.classList.add("on"); $(b.dataset.p).classList.add("on");
  });
  $("pick").onchange = e => loadTopic(+e.target.value);
  $("gen").onclick = gen1;
  $("resetSlots").onclick = () => loadTopic(cur);
  $("pickN1").onclick = pickCandidates;
  $("gen2").onclick = gen2;
  $("runCheck").onclick = runCheck;
  $("pick3").onchange = () => {};
});
}
</script>
</body>
</html>
"""

html = HTML.replace("__CSS__", CSS).replace("__NT__", str(len(topics))).replace("__TOPICS__", json.dumps(topics, ensure_ascii=False, separators=(",", ":"))).replace("__SK__", json.dumps(SK, ensure_ascii=False, separators=(",", ":")))
OUT.write_text(html, encoding="utf-8")
print("WROTE", OUT, OUT.stat().st_size, "topics", len(topics))
