# -*- coding: utf-8 -*-
"""生成「作文自测」单页：内联 103 篇题目 + 离线估分引擎。"""
import json, pathlib, re

ROOT = pathlib.Path(r"E:\考研\01_备考科目\四级")
OUT = ROOT / "github发布" / "作文自测.html"
SRC = ROOT / "github发布" / "内容源.json"

data = json.loads(SRC.read_text(encoding="utf-8"))
topics = []
for lv, key in (("4", "四级"), ("6", "六级")):
    for it in data[key]:
        topics.append({
            "i": it["id"], "l": lv, "y": it["年份"], "v": it["卷次"], "t": it["标题"],
            "k": it["题型"], "e": it["题干英文"], "z": it["中文题意"], "w": it.get("词数", 0),
        })

CSS = r"""
*{box-sizing:border-box}
:root{
  --paper:#f7f3ea; --card:#fffdf7; --ink:#16273d; --ink2:#4b5f76; --line:#e2d9c6;
  --gold:#a8823f; --gold2:#c9a76a; --navy:#1b3a5c; --red:#b3402f; --green:#2f6b4f;
}
body{margin:0;background:var(--paper);color:var(--ink);
  font-family:"Noto Sans SC","Microsoft YaHei",sans-serif;line-height:1.75}
a{color:var(--navy)}
.wrap{max-width:1020px;margin:0 auto;padding:26px 20px 70px}
.top{display:flex;align-items:baseline;justify-content:space-between;gap:14px;flex-wrap:wrap;
  border-bottom:2px solid var(--navy);padding-bottom:12px;margin-bottom:20px}
h1{font-family:"Times New Roman",serif;font-size:26px;margin:0;letter-spacing:.5px}
h1 small{font-family:"Noto Sans SC",sans-serif;font-size:12px;color:var(--gold);letter-spacing:.22em;margin-left:10px}
.back{font-size:13px;text-decoration:none;border:1px solid var(--line);padding:5px 11px;border-radius:4px;background:var(--card)}
.card{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:18px 20px;margin-bottom:16px;
  box-shadow:0 1px 0 #efe8d8}
.row{display:flex;gap:10px;align-items:center;flex-wrap:wrap}
select{font-family:inherit;font-size:13.5px;padding:7px 10px;border:1px solid var(--line);border-radius:4px;
  background:#fff;color:var(--ink);max-width:420px}
button{font-family:inherit;font-size:13.5px;padding:8px 16px;border-radius:4px;border:1px solid var(--navy);
  background:var(--navy);color:#f8f4ea;cursor:pointer;transition:.15s}
button:hover{filter:brightness(1.12)}
button.ghost{background:transparent;color:var(--navy)}
button.gold{background:var(--gold);border-color:var(--gold)}
button:disabled{opacity:.45;cursor:not-allowed}
.tag{display:inline-block;font-size:11.5px;letter-spacing:.06em;padding:2px 8px;border-radius:3px;
  background:#f0e7d4;color:#87683a;border:1px solid #e6d9bd}
.src{font-family:"Times New Roman",Georgia,serif;font-size:15.5px;line-height:1.95;color:#20334a;
  background:#fdfbf3;border-left:3px solid var(--gold2);padding:12px 14px;border-radius:0 4px 4px 0;margin:12px 0}
.src-zh{font-size:13.5px;color:var(--ink2);line-height:1.85;border-top:1px dashed #dfd3ba;padding-top:9px;margin-top:10px}
.src-zh b{color:var(--gold);font-weight:600;letter-spacing:.1em;margin-right:6px}
textarea{width:100%;min-height:330px;resize:vertical;font-family:"Times New Roman",Georgia,serif;
  font-size:16.5px;line-height:2.0;padding:16px 18px;border:1px solid var(--line);border-radius:6px;
  background:#fffef9;color:#1a2b3f;outline:none}
textarea:focus{border-color:var(--gold2);box-shadow:0 0 0 3px rgba(201,167,106,.15)}
.meta{display:flex;gap:18px;flex-wrap:wrap;font-size:12.5px;color:var(--ink2);margin-top:9px}
.meta b{color:var(--ink);font-family:"Times New Roman",serif;font-size:15px}
.meta .warn b{color:var(--red)}
#timer{font-family:"Times New Roman",serif;font-size:15px;min-width:52px;display:inline-block}
.res{display:none}
.res.on{display:block}
.big{display:flex;align-items:flex-end;gap:14px;flex-wrap:wrap;margin-bottom:4px}
.big .num{font-family:"Times New Roman",serif;font-size:62px;line-height:.95;color:var(--navy)}
.big .num small{font-size:22px;color:var(--ink2)}
.big .band{font-size:15px;color:var(--gold);font-weight:700;padding-bottom:8px}
.big .rep{font-size:12.5px;color:var(--ink2);padding-bottom:10px}
.bars{margin:14px 0 6px}
.bar{display:flex;align-items:center;gap:10px;font-size:12.5px;margin:6px 0;color:var(--ink2)}
.bar span{width:66px;flex:none}
.bar .track{flex:1;height:9px;background:#efe7d6;border-radius:5px;overflow:hidden}
.bar .fill{height:100%;background:linear-gradient(90deg,#c9a76a,#1b3a5c);border-radius:5px}
.bar i{font-style:normal;width:34px;text-align:right;font-family:"Times New Roman",serif;color:var(--ink)}
.item{border-left:3px solid var(--line);padding:9px 0 9px 12px;margin:9px 0;font-size:13.5px}
.item.err{border-color:var(--red)}
.item.warn{border-color:var(--gold)}
.item.tip{border-color:#8aa3bb}
.item .h{font-size:12px;color:var(--ink2);letter-spacing:.05em;margin-bottom:3px}
.item .q{font-family:"Times New Roman",Georgia,serif;color:#1a2b3f;background:#fdfbf3;padding:1px 4px;border-radius:3px}
.item .m{color:#33465c}
.item .m em{font-style:normal;color:var(--red)}
.item .m s{color:var(--green);text-decoration:none;font-family:"Times New Roman",serif}
h3{font-size:13px;letter-spacing:.2em;color:var(--gold);margin:18px 0 6px;font-weight:600}
.sec{font-size:13px;color:var(--ink2);background:#f7f2e5;border-radius:5px;padding:9px 12px;margin-top:12px}
.pill{display:inline-block;padding:1px 7px;border-radius:10px;font-size:11.5px;background:#eaf0f6;color:#2a4a6b;margin-right:6px}
footer{text-align:center;font-size:12px;color:#9a8d76;margin-top:34px}
@media(max-width:640px){.wrap{padding:16px 12px 50px}h1{font-size:21px}.big .num{font-size:48px}}
"""

HTML = r"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>作文自测 · 出题 / 打字 / 改分</title>
<style>__CSS__</style>
</head>
<body>
<div class="wrap">
  <div class="top">
    <h1>作文自测<small>OUTLINE · TYPE · GRADE</small></h1>
    <a class="back" href="./index.html">← 回到模板页</a>
  </div>

  <div class="card">
    <div class="row">
      <select id="pick"></select>
      <button class="ghost" id="prev">上一题</button>
      <button class="ghost" id="next">下一题</button>
      <button class="ghost" id="rand">随机</button>
      <span class="tag" id="ktype"></span>
    </div>
    <div class="src" id="stem"></div>
    <div class="src-zh" id="stemzh"></div>
  </div>

  <div class="card">
    <div class="row" style="justify-content:space-between">
      <div class="row">
        <button class="gold" id="start">开始计时</button>
        <span class="meta" style="margin:0"><span>剩余 <b id="timer">30:00</b></span></span>
      </div>
      <div class="row"><span class="meta" style="margin:0">草稿自动保存</span></div>
    </div>
    <textarea id="essay" spellcheck="true" placeholder="在这里敲你的作文。分段请按回车空一行。"></textarea>
    <div class="meta">
      <span>词数 <b id="wc">0</b></span>
      <span>句数 <b id="sc">0</b></span>
      <span>段数 <b id="pc">0</b></span>
      <span id="wchint"></span>
    </div>
    <div class="row" style="margin-top:14px">
      <button id="grade">改分</button>
      <button class="ghost" id="copy">复制批改提示词</button>
      <button class="ghost" id="clear">清空</button>
    </div>
  </div>

  <div class="card res" id="res">
    <div class="big">
      <div class="num" id="score">0<small> /15</small></div>
      <div class="band" id="band"></div>
      <div class="rep" id="rep"></div>
    </div>
    <div class="bars" id="bars"></div>
    <div id="issues"></div>
    <div id="goods"></div>
    <div class="sec" id="advice"></div>
  </div>

  <footer>离线估分按四级写作五档标准折算，只评语言与结构，不替代真人阅卷。</footer>
</div>

<script id="app">
const TOPICS = __TOPICS__;

/* ---------- 基础统计 ---------- */
function words(t){ return (t.match(/[A-Za-z][A-Za-z'’\-]*/g) || []); }
function sents(t){
  const out = []; let m; const re = /[^.!?]+[.!?]*/g;
  while ((m = re.exec(t)) !== null){ const s = m[0].trim(); if (s) out.push({t:s, at:m.index}); }
  return out;
}
function paras(t){ return t.split(/\n+/).map(s => s.trim()).filter(Boolean); }

/* ---------- 题干关键词 ---------- */
const STOP = new Set(("the and or of in on at to from by with about into onto over under for as is are be been being was were will would shall should can could may might must " +
 "it its this that these those such which who whom whose what when where while whether there here now then than also most many much more less some few very just only even still " +
 "you your yours yourself we our us they them their he she his her him i my me " +
 "one two three four five six seven eight nine ten first second third " +
 "have has had do does did done make makes made take takes took taken give gives gave get gets got need needs want wants like likes " +
 "write writes wrote written essay essays word words minute minutes part parts allow allowed suppose imagine comment commenting remark saying statement view views opinion opinions " +
 "explain explains explained reason reasons choose chose choice choices option options decide decision upon between other another according recently recent survey conducted " +
 "class classes student students university universities college colleges school schools people person someone " +
 "following follow question questions answer answers idea ideas thing things way ways time times " +
 "30 60 120 150 180 200 100 250 least most more than at in by of or to as it is be do so if no up we us my he me there their them then but how best short try well beginning asked include help new after coming inviting impresses state").split(/\s+/));

function topicKeys(topic){
  const txt = (topic.e || "");
  const out = []; const seen = new Set();
  function push(w){
    w = String(w).toLowerCase().replace(/[^a-z'\-]/g, "");
    if (w.length < 3 || STOP.has(w)) return;
    const st = w.slice(0, 6);
    if (seen.has(st)) return;
    seen.add(st); out.push(w);
  }
  const tail = txt.match(/\b(?:about|on|entitled|regarding|concerning|comment(?:ing)?\s+on)\b\s+(?:the\s+)?["“]?([A-Za-z][A-Za-z\s,'\-]{2,70})/i);
  if (tail) tail[1].split(/[\s,'\-]+/).forEach(push);
  (txt.match(/\b[A-Za-z][a-z'\-]{2,}/g) || []).forEach(push);
  return out.slice(0, 12);
}
function matchedKeys(text, keys){
  const low = " " + text.toLowerCase().replace(/[^a-z'\-]+/g, " ") + " ";
  const pre = k => " " + k.slice(0, Math.min(6, k.length));
  const hit = keys.filter(k => low.includes(pre(k)));
  const core = keys.slice(0, 4);
  const coreHit = core.filter(k => low.includes(pre(k)));
  return {hit, coreHit, ratio: keys.length ? hit.length / keys.length : 0,
          coreRatio: core.length ? coreHit.length / core.length : 0};
}

/* ---------- 错误规则 ---------- */
const RULES = [
  [/there\s+(have|has)\b/gi, "语法", "there be 句型里不能出现 have：应写成 there are / there is。"],
  [/\b(he|she|it)\s+(don't|have|go|make|need|want|like|look|seem|take)\b/gi, "语法", "第三人称单数主谓不一致：he doesn't / has / goes。"],
  [/\b(people|students|children|they|we)\s+(is|was|has)\b/gi, "语法", "复数主语配单数谓语：应为 are / were / have。"],
  [/\bone of the\s+[a-z]+\s+(is|was)\b/gi, "语法", "one of the + 复数名词 + are。"],
  [/\b(informations|advices|equipments|furnitures|knowledges|homeworks|researches)\b/gi, "语法", "这些是不可数名词，不能加 s：information / advice / equipment。"],
  [/\balthough\b[^.!?]{0,80}\bbut\b/gi, "语法", "although 与 but 不能同时用，删一个。"],
  [/\bbecause\b[^.!?]{0,80}\bso\b/gi, "语法", "because 与 so 不能同时用，删一个。"],
  [/\bmore\s+(better|worse|easier|harder|bigger|faster|slower)\b/gi, "语法", "比较级重复：more better → better。"],
  [/\b(is|are|was|were)\s+(go|come|make|take|have|do|write|need|want|study)\b/gi, "语法", "be 动词后不能直接跟动词原形：改 doing 或去掉 be。"],
  [/\ba\s+[aeiou][a-z]+/gi, "冠词", "元音音素前用 an（注意 a university / a useful 是例外）。"],
  [/\ban\s+[bcdfgjklmnpqrstvwxyz][a-z]+/gi, "冠词", "辅音音素前用 a。"],
  [/\b(in the same time|according to me|on the other hand of)\b/gi, "搭配", "固定搭配错：at the same time / in my opinion。"],
  [/\b(can not)\b/gi, "拼写", "规范写法是 cannot。"],
  [/\b(discuss about|emphasize on|contact with me|marry with)\b/gi, "搭配", "及物动词后不加介词：discuss sth / emphasize sth / contact me。"],
];

/* ---------- 打分 ---------- */
function grade(text, topic){
  const ws = words(text), n = ws.length;
  const ss = sents(text), ps = paras(text);
  const low = text.toLowerCase();
  const issues = [], goods = [];

  // 1 切题
  const isApp = /应用文|广告|新闻|投稿|提案|信|通知/.test(topic.k || "");
  const keys = topicKeys(topic), mk = matchedKeys(text, keys);
  const firstSent = (ss[0] ? ss[0].t : "").toLowerCase();
  const firstHit = keys.some(k => firstSent.includes(k.slice(0, Math.min(6, k.length))));
  let content = Math.min(1, Math.max(mk.ratio / 0.40, mk.coreRatio / 0.50));
  if (n && !firstHit) content *= 0.86;
  if (isApp) content = Math.max(content, 0.62);
  const offTopic = !isApp && mk.coreRatio <= 0.25 && mk.ratio < 0.30;
  if (offTopic){
    content = Math.min(content, 0.32);
    issues.push({lv:"err", tag:"切题", at:"全篇", q:keys.slice(0,4).join(" / "),
      m:`题干的核心词基本没出现，阅卷会判跑题。<em>${keys.slice(0,3).join("、")||"题干关键词"}</em> 这些原词必须进第一段。`});
  }
  if (mk.ratio >= 0.45 || mk.coreRatio >= 0.6) goods.push(`题干关键词命中 ${mk.hit.length}/${keys.length}，切题没问题。`);
  else if (mk.coreRatio === 0 && mk.ratio < 0.15 && !isApp) issues.push({lv:"err", tag:"切题", at:"全篇", q:keys.slice(0,5).join(" / "),
    m:`题干的实词几乎没出现。至少把 <em>${keys.slice(0,3).join("、")||"题干关键词"}</em> 原词写进第一段。`});
  if (isApp){
    if (!/^\s*dear\b/im.test(text))
      issues.push({lv:"warn", tag:"应用文", at:"开头", q:"", m:"缺称呼。开头写 <em>Dear Sir or Madam,</em> 或 <em>Dear Professor Li,</em>"});
    if (!/(yours (sincerely|faithfully)|sincerely yours|best regards)/i.test(text))
      issues.push({lv:"warn", tag:"应用文", at:"结尾", q:"", m:"缺落款。结尾另起一行写 <em>Yours sincerely,</em> 再写名字。"});
  }

  // 2 结构
  let structure = ps.length >= 3 ? 1 : ps.length === 2 ? 0.6 : 0.3;
  if (ps.length >= 3 && words(ps[ps.length-1]).length < 12){ structure -= 0.12; }
  if (ps.length < 3) issues.push({lv:"err", tag:"结构", at:`全文 ${ps.length} 段`,
    q:"", m:`四级要求三段式，现在只有 ${ps.length} 段。<em>只写一两段会直接掉档</em>，改成“开头—举例—对策”三段。`});

  if (structure >= 0.95) goods.push("三段结构完整，结尾有独立段落。");

  // 3 骨架
  const SK = [
    [/what looks like/i, "开头“表面是 A 其实是 B”"],
    [/is really a question about/i, "开头点出真正的问题"],
    [/the part people point to|i saw it last term/i, "第二段举例入题"],
    [/what it misses|cost somebody else|carries/i, "第二段点出被忽略的成本"],
    [/the remedy is not|takes habit, not resolve|not a new slogan/i, "第三段给对策"],
    [/put that way/i, "收尾句 Put that way"],
    [/three (arrangements|tests|things)/i, "三个并列的空位"],
    [/i would take the second/i, "二选一显式站队句"],
  ];
  const skHit = SK.filter(p => p[0].test(text));
  let skeleton = Math.min(1, skHit.length / 5);
  if (skHit.length >= 4) goods.push(`骨架命中 ${skHit.length} 处：${skHit.map(p=>p[1]).join("、")}。`);
  else if (skHit.length === 0 && /作文|letter|notice|proposal/i.test(topic.k)) skeleton = 0.6;

  // 4 语言
  let accuracy = 1, errCount = 0, warnCount = 0;
  for (const [re, tag, msg] of RULES){
    const m = text.match(re);
    if (!m) continue;
    errCount += m.length;
    const idx = text.search(re);
    let at = "全篇";
    for (const s of ss){ if (idx >= s.at) at = s.t.slice(0, 46); }
    issues.push({lv:"err", tag, at, q:m[0].slice(0,60), m:msg});
  }
  // 首字母小写
  ss.forEach((s, k) => {
    const c = s.t[0];
    if (c && /[a-z]/.test(c)){
      warnCount++;
      issues.push({lv:"warn", tag:"书写", at:`第 ${k+1} 句`, q:s.t.slice(0,46), m:"句首字母没大写。"});
    }
  });
  // 末句无标点
  if (text.trim() && !/[.!?。！？]$/.test(text.trim())){
    warnCount++;
    issues.push({lv:"warn", tag:"书写", at:"最后一句", q:text.trim().slice(-40), m:"结尾少标点。"});
  }
  // 逗号粘连（低置信度）
  const splice = text.match(/,\s*(I|we|you|they|he|she|it|this|there)\s+[a-z]+/g);
  if (splice && splice.length >= 3){
    warnCount++;
    issues.push({lv:"warn", tag:"句法", at:"多处", q:splice[0], m:`出现 ${splice.length} 处逗号直接接主谓，可能把两个完整句用逗号连起来了：换成句号，或加 and / because。`});
  }
  accuracy = Math.max(0.2, 1 - errCount*0.09 - warnCount*0.035);
  if (errCount === 0) goods.push("没检出语法硬错。");

  // 5 表达
  const sentLens = ss.map(s => words(s.t).length).filter(x => x > 0);
  const avg = sentLens.length ? sentLens.reduce((a,b)=>a+b,0)/sentLens.length : 0;
  const sd = sentLens.length > 1 ? Math.sqrt(sentLens.reduce((a,b)=>a+(b-avg)**2,0)/sentLens.length) : 0;
  const clauses = (text.match(/\b(which|that|who|whom|whose|because|although|though|while|when|if|unless|since|after|before|where|as)\b/gi)||[]).length;
  const density = ss.length ? clauses / ss.length : 0;
  const longWords = ws.filter(w => w.length >= 9).length / Math.max(1, n);
  const conn = (text.match(/\b(first|second|third|finally|besides|moreover|however|therefore|thus|meanwhile|instead)\b/gi)||[]).length;
  let variety = 0;
  variety += Math.min(1, density / 0.45) * 0.4;
  variety += (avg >= 12 && avg <= 22 ? 1 : avg > 22 ? 0.55 : avg > 8 ? 0.6 : 0.3) * 0.25;
  variety += Math.min(1, sd / 4) * 0.2;
  variety += Math.min(1, longWords / 0.09) * 0.15;
  if (conn >= 2) goods.push(`衔接词 ${conn} 处，段落之间能接住。`);
  if (density < 0.2 && ss.length >= 6) issues.push({lv:"tip", tag:"句式", at:"全篇", q:"",
    m:"句子几乎全是简单句。至少让两句带上 which / because / although 这类从句。"});
  if (avg > 26) issues.push({lv:"warn", tag:"句式", at:"全篇", q:"", m:`平均句长 ${avg.toFixed(0)} 词，句子太长容易失控，拆成两句。`});

  // 重复用词
  const freq = {};
  ws.forEach(w => { const k = w.toLowerCase(); if (k.length > 3 && !STOP.has(k)) freq[k] = (freq[k] || 0) + 1; });
  const dup = Object.entries(freq).filter(([, v]) => v >= 4).sort((a, b) => b[1] - a[1]).slice(0, 2);
  const lazy = ["very", "good", "bad", "thing", "things", "nice", "a lot"].reduce((a, w) => a + ((text.match(new RegExp("\\b" + w + "\\b", "gi")) || []).length), 0);
  if (dup.length) issues.push({lv:"tip", tag:"用词", at:"全篇", q:dup.map(([k, v]) => `${k}×${v}`).join("　"),
    m:"同一个词反复出现，第二次换成具体说法或同义词。"});
  if (lazy >= 4) issues.push({lv:"tip", tag:"用词", at:"全篇", q:`very / good / thing 共 ${lazy} 次`,
    m:"这些是空词。very good → 具体一点：reliable / workable / solid。"});

  // 词数
  let total = content*0.30 + structure*0.15 + skeleton*0.15 + accuracy*0.25 + variety*0.15;
  if (offTopic) total = Math.min(total, 0.42);
  let raw = Math.max(2, Math.min(15, total * 15));
  const DEDUCT = n>=110?1 : n>=100?2 : n>=90?3 : n>=80?4 : n>=70?5 : n>=60?6 : n>=50?7 : 9;
  if (n < 120){
    raw = Math.max(2, raw - DEDUCT);
    issues.push({lv:"err", tag:"字数", at:`${n} 词`, q:"", m:`不足 120 词，按官方标准扣 ${DEDUCT} 分。补到 150 词以上最稳。`});
  } else if (n > 200){
    issues.push({lv:"warn", tag:"字数", at:`${n} 词`, q:"", m:"超过 180 词上限太多，错误概率上升，删到 180 以内。"});
  } else goods.push(`词数 ${n}，在 120–180 的安全区。`);

  // 档位
  let band, lo, hi;
  if (raw >= 13 && (errCount > 0 || variety < 0.72 || content < 0.8 || n < 125)) raw = 12.6;
  if (raw >= 13) { band = "14 分档"; lo = 13; hi = 15; }
  else if (raw >= 10) { band = "11 分档"; lo = 10; hi = 12; }
  else if (raw >= 7) { band = "8 分档"; lo = 7; hi = 9; }
  else if (raw >= 4) { band = "5 分档"; lo = 4; hi = 6; }
  else { band = "2 分档"; lo = 1; hi = 3; }
  const score = Math.min(hi, Math.max(lo, Math.round(raw)));
  const rep = Math.round(106.5 * score / 15);

  const order = {err:0, warn:1, tip:2};
  issues.sort((a,b) => order[a.lv] - order[b.lv]);

  return {score, band, lo, hi, rep, n,
    dims:[["切题", content], ["结构", structure], ["骨架", skeleton], ["语言", accuracy], ["表达", variety]],
    issues, goods, avg, sd, errCount, warnCount};
}

/* ---------- UI ---------- */
const $ = id => document.getElementById(id);
const STORE = "cet_practice_v1";
let state = {idx:0, drafts:{}, left:1800, running:false, t0:0};

if (typeof document !== "undefined"){
document.addEventListener("DOMContentLoaded", () => {
  try { const s = JSON.parse(localStorage.getItem(STORE) || "null"); if (s) state = Object.assign(state, s); } catch(e){}
  const pick = $("pick");
  let curYear = "";
  TOPICS.forEach((tp, k) => {
    if (tp.y !== curYear){
      curYear = tp.y;
      const g = document.createElement("optgroup"); g.label = tp.y; pick.appendChild(g);
    }
    const o = document.createElement("option");
    o.value = k; o.textContent = `${tp.v} · ${tp.t}（${tp.k}）`;
    pick.lastChild.appendChild(o);
  });
  if (state.idx >= TOPICS.length) state.idx = 0;
  pick.value = state.idx;

  function load(k){
    state.idx = k;
    const tp = TOPICS[k];
    $("stem").textContent = tp.e;
    $("stemzh").innerHTML = `<b>题意</b>${tp.z}`;
    $("ktype").textContent = (tp.l === "4" ? "四级" : "六级") + " · " + tp.k + (tp.w ? ` · 范文 ${tp.w} 词` : "");
    $("essay").value = state.drafts[tp.i] || "";
    $("res").classList.remove("on");
    $("timer").textContent = "30:00";
    state.left = 1800; state.running = false;
    refresh();
    try { localStorage.setItem(STORE, JSON.stringify(state)); } catch(e){}
  }
  function refresh(){
    const t = $("essay").value;
    const n = words(t).length;
    $("wc").textContent = n;
    $("sc").textContent = sents(t).filter(s => words(s.t).length).length;
    $("pc").textContent = paras(t).length;
    $("wchint").innerHTML = n < 120 ? `<span style="color:#b3402f">还差 ${120-n} 词到下限</span>`
      : n > 180 ? `<span style="color:#b3402f">超上限 ${n-180} 词</span>` : `<span style="color:#2f6b4f">区间内</span>`;
  }
  $("essay").addEventListener("input", () => {
    state.drafts[TOPICS[state.idx].i] = $("essay").value;
    refresh();
    clearTimeout(window.__sv);
    window.__sv = setTimeout(() => { try { localStorage.setItem(STORE, JSON.stringify(state)); } catch(e){} }, 400);
  });
  pick.addEventListener("change", e => load(+e.target.value));
  $("prev").onclick = () => { const k = (state.idx - 1 + TOPICS.length) % TOPICS.length; pick.value = k; load(k); };
  $("next").onclick = () => { const k = (state.idx + 1) % TOPICS.length; pick.value = k; load(k); };
  $("rand").onclick = () => { const k = Math.floor(Math.random() * TOPICS.length); pick.value = k; load(k); };

  $("start").onclick = () => {
    if (state.running) return;
    state.running = true; state.t0 = Date.now();
    $("start").textContent = "计时中";
    const tick = () => {
      if (!state.running) return;
      const left = Math.max(0, 1800 - Math.floor((Date.now() - state.t0)/1000));
      $("timer").textContent = String(Math.floor(left/60)).padStart(2,"0") + ":" + String(left%60).padStart(2,"0");
      if (left === 0){ state.running = false; $("start").textContent = "时间到"; return; }
      requestAnimationFrame(tick);
    };
    tick();
  };

  $("grade").onclick = () => {
    const t = $("essay").value.trim();
    if (words(t).length < 20){ alert("先写点东西再改分。"); return; }
    const r = grade(t, TOPICS[state.idx]);
    $("score").innerHTML = r.score + '<small> /15</small>';
    $("band").textContent = `${r.band}（${r.lo}–${r.hi} 分）`;
    $("rep").textContent = `折算报道分 ≈ ${r.rep} / 106.5　|　${r.n} 词　平均句长 ${r.avg.toFixed(1)}`;
    $("bars").innerHTML = r.dims.map(([k,v]) =>
      `<div class="bar"><span>${k}</span><div class="track"><div class="fill" style="width:${Math.round(v*100)}%"></div></div><i>${Math.round(v*100)}</i></div>`).join("");
    $("issues").innerHTML = r.issues.length
      ? `<h3>问题（按严重程度）</h3>` + r.issues.map(it =>
        `<div class="item ${it.lv}"><div class="h">${it.tag}　${it.at ? "· " + escapeHtml(it.at) : ""}</div>` +
        (it.q ? `<div class="q">${escapeHtml(it.q)}</div>` : "") +
        `<div class="m">${it.m}</div></div>`).join("")
      : `<h3>问题</h3><div class="item tip">没查出硬错。</div>`;
    $("goods").innerHTML = r.goods.length ? `<h3>过关项</h3>` + r.goods.map(g=>`<div class="item tip">${g}</div>`).join("") : "";
    $("advice").innerHTML = advice(r);
    $("res").classList.add("on");
    $("res").scrollIntoView({behavior:"smooth", block:"start"});
  };

  $("copy").onclick = async () => {
    const tp = TOPICS[state.idx];
    const prompt = buildPrompt(tp, $("essay").value);
    try { await navigator.clipboard.writeText(prompt); }
    catch(e){ const ta = document.createElement("textarea"); ta.value = prompt; document.body.appendChild(ta); ta.select(); document.execCommand("copy"); ta.remove(); }
    $("copy").textContent = "已复制";
    setTimeout(() => $("copy").textContent = "复制批改提示词", 1600);
  };

  $("clear").onclick = () => {
    if (!confirm("清空本题草稿？")) return;
    delete state.drafts[TOPICS[state.idx].i];
    $("essay").value = ""; refresh();
    try { localStorage.setItem(STORE, JSON.stringify(state)); } catch(e){}
  };

  load(state.idx);
});

function escapeHtml(s){ return String(s).replace(/[&<>"]/g, c => ({ "&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;" }[c])); }

function advice(r){
  const out = [];
  if (r.errCount >= 3) out.push("先把标红色的问题逐条改掉，语法错是压分最快的东西。");
  if (r.dims[0][1] < 0.6) out.push("切题不足：第一句就写题干原词，别用同义改写。");
  if (r.dims[1][1] < 0.8) out.push("段落数不对，先改成三段再谈分数。");
  if (r.dims[2][1] < 0.5) out.push("骨架没套上：对照模板页把九句的骨架句用回来，只换名词。");
  if (r.dims[4][1] < 0.5) out.push("表达单薄：把两个简单句合成一句带 which / because 的，句长拉开 8–25 词。");
  if (!out.length) out.push("这篇已经够 11 分档以上，接下来只做一件事：把词数压到 160–175，句子更紧。");
  return `<b>下一步</b><br>` + out.map((s,i)=>`${i+1}. ${s}`).join("<br>");
}

function buildPrompt(tp, essay){
  return `你是大学英语四级阅卷老师。请按官方五档（14/11/8/5/2 分档）批改下面这篇作文。

【题目】${tp.e}

【中文题意】${tp.z}

【学生作文】
${essay}

请输出：
1. 档位 + 15 分制分数 + 折算 106.5 分制（给区间，不要只给一个数）；
2. 逐句批改：抄出原句 → 指出错在哪（语法/搭配/切题/结构）→ 给改法；
3. 三段结构是否完整、词数是否达标（120–180）；
4. 如果我套用了固定骨架，指出哪些骨架句用得不自然；
5. 最后给一版 11 分档的改写，保持我的论点不变。`;
}
}
</script>
</body>
</html>
"""

html = HTML.replace("__CSS__", CSS).replace("__TOPICS__", json.dumps(topics, ensure_ascii=False, separators=(",", ":")))
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(html, encoding="utf-8")
print("WROTE", OUT, OUT.stat().st_size, "topics", len(topics))
