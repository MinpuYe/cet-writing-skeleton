# -*- coding: utf-8 -*-
"""生成「默写模板」页：跟敲 → 默写 → 逐句对错。"""
import json, pathlib, re

ROOT = pathlib.Path(r"E:\考研\01_备考科目\四级")
OUT = ROOT / "github发布" / "默写模板.html"

A_P1 = "What looks like a question about {N1} is really a question about {N2}. It is less a test of will than a test of arrangement."
A_P2E = "The part people point to is {N3}. I saw it last term: {N8}. What it misses is the cost somebody else carries: {N4}. Closing it takes habit, not resolve: a resolve lasts a week, a habit lasts a term."
A_P2 = "The part people point to is {N3}. That is the easy thing to see, and it is where most advice stops. What it misses is the cost somebody else carries: {N4}. Closing it takes habit, not resolve: a resolve lasts a week, a habit lasts a term."
A_P3 = "The remedy is not a new slogan but three arrangements: {N5}, {N6}, and {N7}. None of them needs much money, and each fits into an ordinary week. Put that way, the argument about {N1} stops being a test of will and becomes something a timetable can settle."
A6_P1 = "What looks like a question about {N1} is really a question about {N2}. It is less a test of will than a test of arrangement, and arrangements can be written down."
C_P2E = "The part people point to is {N3}. I saw it last term: {N8}. What it misses is the cost somebody else carries: {N4}. Between a choice that looks brave in June and one that still works three years later, only the second is worth defending."
C_P3 = "I would take the second, and the reason is arithmetic rather than courage. The decision needs three tests: {N5}, {N6}, and {N7}. Each can be answered before the term ends. Put that way, the choice about {N1} stops being a bet on luck and becomes three questions you can answer."

A_Z1 = "看起来是一个关于{1}的问题，其实是关于{2}的问题。它不像意志的考验，更像安排的考验。"
A_Z2E = "大家最先指着的是{3}。我上学期就见过：{8}。它漏掉的是别人替我们承担的那一份代价：{4}。要补上这一块，靠的是习惯，不是决心：决心撑一周，习惯撑一学期。"
A_Z2 = "大家最先指着的是{3}。它摆在明面上，而多数建议也就停在这里。它漏掉的是别人替我们承担的那一份代价：{4}。要补上这一块，靠的是习惯，不是决心：决心撑一周，习惯撑一学期。"
A_Z3 = "解法不是一句新口号，而是三处安排：{5}、{6}、{7}。它们都不太花钱，而且每一处都能放进普通的一周里。这样看，关于{1}的争论就不再是意志的考验，而变成时间表上能解决的事。"
A6_Z1 = "看起来是一个关于{1}的问题，其实是关于{2}的问题。它不像意志的考验，更像安排的考验——而安排是可以写下来的。"
C_Z2 = "大家最先指着的是{3}。我上学期就见过：{8}。它漏掉的是别人替我们承担的那一份代价：{4}。在“六月里显得勇敢的选择”和“三年后还能成立的选择”之间，只有后者值得辩护。"
C_Z3 = "我会选后者，理由是算账，不是勇气。这个决定需要三个检验：{5}、{6}、{7}。每一条都能在这个学期结束前回答。这样看，关于{1}的选择就不再是赌运气，而是三个可以回答的问题。"

TEMPLATES = [
    {"id": "l4a", "name": "四级 · 议论文九句", "tag": "31/52 篇",
     "note": "写作 9:10–9:40 最常用的一套，⑧ 句换成自己的真事。",
     "paras": [("第一段 · 亮观点", A_P1, A_Z1),
               ("第二段 · 举例与代价", A_P2E, A_Z2E),
               ("第三段 · 三条对策", A_P3, A_Z3)]},
    {"id": "l4c", "name": "四级 · 二选一（10 句）", "tag": "选择类",
     "note": "题目让你在两者之间选一个时用这套，第三段必须显式站队。",
     "paras": [("第一段 · 亮观点", A_P1, A_Z1),
               ("第二段 · 举例与代价", C_P2E, C_Z2),
               ("第三段 · 显式选择", C_P3, C_Z3)]},
    {"id": "l6a", "name": "六级 · 议论文九句", "tag": "7 空位",
     "note": "六级没有 ⑧ 句真事，第二段用“普遍看法”代替个人例子。",
     "paras": [("第一段 · 亮观点", A6_P1, A6_Z1),
               ("第二段 · 普遍看法与代价", A_P2, A_Z2),
               ("第三段 · 三条对策", A_P3, A_Z3)]},
]


def split_en(s):
    return [x.strip() for x in re.split(r"(?<=[.!?])\s+", s.strip()) if x.strip()]


def split_zh(s):
    return [x.strip() + "。" for x in s.strip().split("。") if x.strip()]


DATA = []
for t in TEMPLATES:
    paras = []
    for label, en_s, zh_s in t["paras"]:
        en, zh = split_en(en_s), split_zh(zh_s)
        assert len(en) == len(zh), (t["id"], len(en), len(zh))
        sents = [{"en": re.sub(r"\{N\d+\}", "___", a), "zh": b} for a, b in zip(en, zh)]
        paras.append({"label": label, "sent": sents})
    DATA.append({"id": t["id"], "name": t["name"], "tag": t["tag"], "note": t["note"], "paras": paras})

CSS = r"""
*{box-sizing:border-box}
:root{--paper:#f7f3ea;--card:#fffdf7;--ink:#16273d;--ink2:#4b5f76;--line:#e2d9c6;
--gold:#a8823f;--gold2:#c9a76a;--navy:#1b3a5c;--red:#b3402f;--green:#2f6b4f}
body{margin:0;background:var(--paper);color:var(--ink);font-family:"Noto Sans SC","Microsoft YaHei",sans-serif;line-height:1.75}
.wrap{max-width:1020px;margin:0 auto;padding:26px 20px 80px}
.top{display:flex;align-items:baseline;justify-content:space-between;gap:14px;flex-wrap:wrap;border-bottom:2px solid var(--navy);padding-bottom:12px;margin-bottom:18px}
h1{font-family:"Times New Roman",serif;font-size:26px;margin:0}
h1 small{font-family:"Noto Sans SC",sans-serif;font-size:12px;color:var(--gold);letter-spacing:.22em;margin-left:10px}
.back{font-size:13px;text-decoration:none;border:1px solid var(--line);padding:5px 11px;border-radius:4px;background:var(--card);color:var(--navy);margin-left:8px}
.card{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:18px 20px;margin-bottom:16px}
.tabs{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:10px}
.tab{font-family:inherit;font-size:13px;padding:7px 14px;border-radius:20px;border:1px solid var(--line);background:#fff;color:var(--ink2);cursor:pointer}
.tab.on{background:var(--navy);border-color:var(--navy);color:#f8f4ea}
.note{font-size:12.5px;color:#8b7a5c;margin:4px 0 0}
.stage{display:flex;align-items:center;gap:12px;margin:14px 0 2px;font-size:12.5px;color:var(--ink2);flex-wrap:wrap}
.stage b{color:var(--navy)}
.dotbar{display:flex;gap:6px;margin-left:auto}
.dot{width:9px;height:9px;border-radius:50%;background:#e6dcc7}
.dot.done{background:var(--green)}
.dot.bad{background:var(--red)}
.tpl{font-family:"Times New Roman",Georgia,serif;font-size:16.5px;line-height:2.05;color:#1d3047}
.tpl .p{margin:0 0 14px}
.tpl .lab{display:block;font-family:"Noto Sans SC",sans-serif;font-size:11px;letter-spacing:.16em;color:var(--gold);margin-bottom:3px}
.slot{color:var(--gold);font-family:"Times New Roman",serif;letter-spacing:1px}
.zh{font-size:13px;color:var(--ink2);border-left:3px solid var(--gold2);padding-left:12px;line-height:1.9;margin-top:6px}
.zh p{margin:0 0 8px}
.zh-in{margin:7px 0 0;font-size:12.5px;color:#8b7a5c;line-height:1.85;font-family:"Noto Sans SC",sans-serif;border-left:2px solid #ece1cb;padding-left:10px}
textarea{width:100%;min-height:300px;resize:vertical;font-family:"Times New Roman",Georgia,serif;font-size:16.5px;line-height:2.0;
padding:16px 18px;border:1px solid var(--line);border-radius:6px;background:#fffef9;color:#1a2b3f;outline:none}
textarea:focus{border-color:var(--gold2);box-shadow:0 0 0 3px rgba(201,167,106,.15)}
.row{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin-top:12px}
button{font-family:inherit;font-size:13.5px;padding:8px 16px;border-radius:4px;border:1px solid var(--navy);background:var(--navy);color:#f8f4ea;cursor:pointer}
button:hover{filter:brightness(1.12)}
button.ghost{background:transparent;color:var(--navy)}
button.gold{background:var(--gold);border-color:var(--gold)}
.meta{font-size:12.5px;color:var(--ink2);margin-left:auto}
.meta b{font-family:"Times New Roman",serif;font-size:15px;color:var(--ink)}
.res{display:none}.res.on{display:block}
.score{display:flex;align-items:flex-end;gap:16px;flex-wrap:wrap;margin-bottom:8px}
.score .n{font-family:"Times New Roman",serif;font-size:54px;line-height:1;color:var(--navy)}
.score .n small{font-size:20px;color:var(--ink2)}
.score .t{font-size:13px;color:var(--ink2);padding-bottom:8px}
.sent{border-left:3px solid var(--line);padding:8px 0 8px 12px;margin:9px 0;font-size:13.5px}
.sent.ok{border-color:var(--green)}
.sent.bad{border-color:var(--red)}
.sent .h{font-size:11.5px;letter-spacing:.08em;color:var(--ink2);margin-bottom:3px}
.sent .en{font-family:"Times New Roman",Georgia,serif;font-size:15px;color:#20334a;line-height:1.95}
.tag{font-size:11px;padding:1px 7px;border-radius:9px;background:#eef3ee;color:#2f6b4f}
.tag.b{background:#f8ece9;color:#b3402f}
mark.miss{background:#fbe3de;color:#a5352a;text-decoration:line-through;padding:0 1px}
.adv{font-size:13px;background:#f7f2e5;border-radius:5px;padding:9px 12px;margin-top:12px;color:#3c4f66}
footer{text-align:center;font-size:12px;color:#9a8d76;margin-top:30px}
@media(max-width:640px){.wrap{padding:16px 12px 60px}h1{font-size:21px}}
"""

HTML = r"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>默写模板 · 先跟敲，再默写</title>
<style>__CSS__</style>
</head>
<body>
<div class="wrap">
  <div class="top">
    <h1>默写模板<small>COPY · RECALL</small></h1>
    <div><a class="back" href="./index.html">模板页</a><a class="back" href="./作文自测.html">作文自测</a></div>
  </div>

  <div class="card">
    <div class="tabs" id="tabs"></div>
    <div class="note" id="tplnote"></div>
    <div class="stage">
      <span id="stagetxt"></span>
      <span class="meta" style="margin-left:0">共 <b id="ptot">9</b> 句</span>
      <div class="dotbar" id="dots"></div>
    </div>
  </div>

  <div class="card">
    <div class="tpl" id="target"></div>
    <div class="zh" id="zhbox" style="display:none"></div>
    <div class="row" id="tools"></div>
  </div>

  <div class="card">
    <textarea id="input" spellcheck="false" placeholder="在这里跟敲 / 默写。整篇打完再点“核对”（Ctrl+Enter 也能交）。"></textarea>
    <div class="row">
      <button class="gold" id="check">核对</button>
      <button class="ghost" id="reset">这篇重来</button>
      <span class="meta">词数 <b id="wc">0</b>　用时 <b id="timer">00:00</b></span>
    </div>
  </div>

  <div class="card res" id="res">
    <div class="score"><div class="n" id="acc">0<small>%</small></div><div class="t" id="accsub"></div></div>
    <div id="sents"></div>
    <div class="adv" id="adv"></div>
    <div class="row" id="resrow"></div>
  </div>

  <footer>空白处（___）是你要换的名词：现在只练骨架，不必填词。</footer>
</div>

<script id="app">
const DATA = __DATA__;
const $ = id => document.getElementById(id);
const S = { tpl: 0, stage: 1, done: false, revealed: 0, hints: 0, results: [] };

/* ---------- 文本 ---------- */
function tokens(s){ return s.match(/[A-Za-z0-9'’\-]+|_+|…+|\S/g) || []; }
function norm(t){
  if (/^_+$/.test(t) || /^…+$/.test(t)) return "___";
  return t.toLowerCase();
}
function lcs(a, b){
  const n = a.length, m = b.length;
  const dp = Array.from({length:n+1}, () => new Int32Array(m+1));
  for (let i=n-1;i>=0;i--) for (let j=m-1;j>=0;j--)
    dp[i][j] = a[i]===b[j] ? dp[i+1][j+1]+1 : Math.max(dp[i+1][j], dp[i][j+1]);
  const ops = []; let i=0,j=0;
  while (i<n && j<m){
    if (a[i]===b[j]) { ops.push({t:"eq",a:i}); i++; j++; }
    else if (dp[i+1][j] >= dp[i][j+1]) { ops.push({t:"del",a:i}); i++; }
    else { j++; }
  }
  while (i<n) { ops.push({t:"del",a:i}); i++; }
  return ops;
}
function flat(){
  const out = [];
  DATA[S.tpl].paras.forEach((p, pi) => p.sent.forEach((s, si) => out.push({pi, si, en:s.en, zh:s.zh})));
  return out;
}
function markSentence(str, statuses){
  let out = "", last = 0, k = 0, m;
  const re = /[A-Za-z0-9'’\-]+|_+|…+|\S/g;
  while ((m = re.exec(str)) !== null){
    out += str.slice(last, m.index);
    const tok = m[0], st = statuses[k++] || "eq";
    if (/^_+$/.test(tok)) out += '<span class="slot">___</span>';
    else if (st === "del") out += '<mark class="miss">' + tok + '</mark>';
    else out += tok;
    last = m.index + tok.length;
  }
  return out + str.slice(last);
}

/* ---------- 渲染 ---------- */
function render(){
  const tp = DATA[S.tpl];
  const SENT = flat();
  $("tplnote").textContent = tp.note;
  $("tabs").innerHTML = DATA.map((t,i) =>
    `<button class="tab${i===S.tpl?" on":""}" data-k="${i}">${t.name} <span style="opacity:.62">${t.tag}</span></button>`).join("");
  $("tabs").querySelectorAll(".tab").forEach(b => b.onclick = () => {
    S.tpl = +b.dataset.k; S.stage = 1; S.done = false; S.revealed = 0; S.hints = 0; S.results = [];
    $("input").value = ""; $("wc").textContent = 0; $("res").classList.remove("on"); render(); startTimer();
  });
  $("ptot").textContent = SENT.length;

  if (!S.done && S.stage === 1){
    $("stagetxt").innerHTML = "<b>① 跟敲</b> · 照着打一遍，标点和大小写都要对上";
    $("target").innerHTML = tp.paras.map(p =>
      `<div class="p"><span class="lab">${p.label}</span>` +
      p.sent.map(s => s.en.replace(/___+/g, '<span class="slot">___</span>')).join(" ") +
      `<div class="zh-in">${p.sent.map(s => s.zh).join("")}</div></div>`).join("");
    $("zhbox").style.display = "none";
    $("tools").innerHTML = "";
  } else if (!S.done && S.stage === 2){
    $("stagetxt").innerHTML = "<b>② 默写</b> · 骨架已收起，靠中文和记忆写出来";
    const rev = Math.min(S.revealed, SENT.length);
    $("target").innerHTML = rev === 0
      ? `<div class="p" style="color:#9aa6b2;font-family:'Noto Sans SC';font-size:14px;line-height:1.9">骨架已收起：${SENT.length} 句，${SENT.reduce((a,s)=>a+tokens(s.en).length,0)} 个词。想不起来点“露下一句”。</div>`
      : SENT.slice(0, rev).map((s,k) =>
        `<div class="p"><span class="lab">第 ${k+1} 句</span>${s.en.replace(/___+/g,'<span class="slot">___</span>')}</div>`).join("");
    $("zhbox").style.display = "block";
    $("zhbox").innerHTML = tp.paras.map(p => `<p>${p.sent.map(s=>s.zh).join("")}</p>`).join("");
    $("tools").innerHTML = `<button class="ghost" id="reveal">露下一句（${rev}/${SENT.length}）</button>` +
      `<span class="meta" style="margin-left:0">提示 <b>${S.hints}</b> 次</span>`;
    $("reveal").onclick = () => { if (S.revealed < SENT.length){ S.revealed++; S.hints++; render(); } };
  } else {
    $("stagetxt").innerHTML = "<b>③ 核对结果</b> · 红色删除线是漏掉的词";
    $("target").innerHTML = "";
    $("zhbox").style.display = "none";
    $("tools").innerHTML = "";
  }
  drawDots();
}

function drawDots(){
  const n = flat().length;
  let html = "";
  for (let i=0;i<n;i++){
    const r = S.results[i];
    html += `<span class="dot${r ? (r.ok ? " done" : " bad") : ""}"></span>`;
  }
  $("dots").innerHTML = html;
}

/* ---------- 核对 ---------- */
function grade(){
  const SENT = flat();
  const userRaw = $("input").value.trim();
  if (tokens(userRaw).length < 5){ alert("先写点东西再核对。"); return; }

  const ta = tokens(SENT.map(s => s.en).join(" ")).map(norm);
  const ua = tokens(userRaw).map(norm);
  const ops = lcs(ta, ua);
  const st = new Array(ta.length).fill("del");
  ops.forEach(o => { if (o.t === "eq") st[o.a] = "eq"; });
  const eqN = st.filter(x => x === "eq").length;
  const acc = ta.length ? eqN / ta.length : 0;

  let cur = 0;
  const rows = SENT.map((s, k) => {
    const toks = tokens(s.en);
    const seg = st.slice(cur, cur + toks.length);
    cur += toks.length;
    const okN = seg.filter(x => x === "eq").length;
    const a = toks.length ? okN / toks.length : 0;
    return {k, acc:a, ok:a >= (S.stage === 1 ? 0.96 : 0.90), seg, en:s.en, zh:s.zh, label:DATA[S.tpl].paras[s.pi].label};
  });

  S.results = rows.map(r => ({ok:r.ok}));
  S.done = true;
  const passed = rows.filter(r => r.ok).length;

  $("res").classList.add("on");
  $("acc").innerHTML = Math.round(acc*100) + "<small>%</small>";
  $("accsub").textContent = `${passed} / ${rows.length} 句达标　·　用时 ${$("timer").textContent}` +
    (S.stage === 2 ? `　·　提示 ${S.hints} 次` : "");
  $("sents").innerHTML = rows.map(r => {
    const cls = r.ok ? "ok" : "bad";
    const tag = r.ok ? '<span class="tag">过</span>' : `<span class="tag b">${Math.round(r.acc*100)}%</span>`;
    return `<div class="sent ${cls}"><div class="h">${r.label} · 第 ${r.k+1} 句 ${tag}</div>
      <div class="en">${markSentence(r.en, r.seg)}</div>
      <div class="zh-in">${r.zh}</div></div>`;
  }).join("");

  const bad = rows.length - passed;
  $("adv").innerHTML = bad === 0
    ? (S.stage === 1 ? "全句对上了。下一步把骨架收起来，进默写。" : "全篇默写达标，这套骨架可以带去考场了。")
    : `有 ${bad} 句没过线。红色删除线是你漏的词，先抄三遍那几句，再点“只重练错句”。`;

  const btns = [];
  if (S.stage === 1) btns.push('<button id="torecall">进入默写阶段</button>');
  if (S.stage === 2) btns.push('<button id="again">再默一次</button>');
  if (bad > 0) btns.push('<button class="ghost" id="redo">只重练错句</button>');
  btns.push('<button class="ghost" id="restart">这篇重来</button>');
  $("resrow").innerHTML = btns.join("");

  if ($("torecall")) $("torecall").onclick = () => {
    S.stage = 2; S.done = false; S.revealed = 0; S.hints = 0; S.results = [];
    $("input").value = ""; $("wc").textContent = 0; $("res").classList.remove("on"); render(); startTimer();
  };
  if ($("again")) $("again").onclick = () => {
    S.done = false; S.results = []; $("input").value = ""; $("wc").textContent = 0;
    $("res").classList.remove("on"); render(); startTimer();
  };
  if ($("redo")) $("redo").onclick = () => {
    const bad = rows.filter(r => !r.ok).map(r => r.en).join(" ");
    S.done = false; S.results = rows.map(r => ({ok:r.ok})); S.revealed = 0;
    $("input").value = ""; $("wc").textContent = 0; $("res").classList.remove("on"); render();
    $("tools").innerHTML = `<span class="meta" style="margin-left:0">这次只打这 ${rows.filter(r=>!r.ok).length} 句：</span>`;
    $("target").innerHTML = `<div class="p" style="color:#8b7a5c">${bad.replace(/___+/g,'<span class="slot">___</span>')}</div>`;
  };
  $("restart").onclick = () => {
    S.stage = 1; S.done = false; S.results = []; S.revealed = 0; S.hints = 0;
    $("input").value = ""; $("wc").textContent = 0; $("res").classList.remove("on"); render(); startTimer();
  };
  drawDots();
}

/* ---------- 计时 ---------- */
let t0 = 0, tid = null;
function startTimer(){
  t0 = Date.now();
  clearInterval(tid);
  tid = setInterval(() => {
    const s = Math.floor((Date.now()-t0)/1000);
    $("timer").textContent = String(Math.floor(s/60)).padStart(2,"0") + ":" + String(s%60).padStart(2,"0");
  }, 500);
}

/* ---------- 绑定 ---------- */
if (typeof document !== "undefined"){
document.addEventListener("DOMContentLoaded", () => {
  render(); startTimer();
  $("input").addEventListener("input", () => { $("wc").textContent = tokens($("input").value).length; });
  $("check").onclick = grade;
  $("reset").onclick = () => {
    if (!confirm("这篇重来？")) return;
    S.done = false; S.results = []; S.revealed = 0; S.hints = 0;
    $("input").value = ""; $("wc").textContent = 0; $("res").classList.remove("on"); render(); startTimer();
  };
  $("input").addEventListener("keydown", e => {
    if (e.key === "Enter" && (e.ctrlKey || e.metaKey)){ e.preventDefault(); grade(); }
  });
});
}
</script>
</body>
</html>
"""

html = HTML.replace("__CSS__", CSS).replace("__DATA__", json.dumps(DATA, ensure_ascii=False, separators=(",", ":")))
OUT.write_text(html, encoding="utf-8")
n = sum(len(p["sent"]) for t in DATA for p in t["paras"])
print("WROTE", OUT, OUT.stat().st_size, "sentences", n)
