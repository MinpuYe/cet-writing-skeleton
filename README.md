# 四六级作文一套骨架套用 52 套真题

一个单文件备考页面：把 2016.6–2024.6 的四级 52 套、六级 51 套作文真题，全部用同一副九句骨架写出来，句子级对齐、中英对照、逐句编号，换词处高亮。

目标很具体：**考场上只需要记一副骨架 + 会填 7 个名词**，就能应付当年任何一道作文题。

## 在线预览

- 豆包托管版：https://4mgrpr0fpxk28.doubao.link/app/app_17k6ke8zmm5 （`#cet4` / `#cet6` 直接切级别）
- GitHub Pages：开启后访问 `https://<你的用户名>.github.io/<仓库名>/`

## 目录结构

```
index.html          完整页面（单文件，含样式与脚本，直接双击就能开）
内容源.json          全部 103 篇的内容源：题干、中文题意、每个空位的英文与中文
内容源.md            同一份内容的人读版
使用说明.md          怎么改内容、怎么重建
内容源校验.py         改完先跑，查漏填、中英写反、空位写太长
重建页面.py          校验过再跑，重出 index.html
build/              生成器源码（Python，无第三方依赖）
.nojekyll           让 GitHub Pages 原样发布，不做 Jekyll 处理
```

## 页面里有什么

- 左侧年份导航，右侧卡片；顶部四/六级切换、题型筛选、关键词搜索
- 每张卡片：真题题干（紫色＝真正要你写的内容，灰色＝每次都一样的套话）＋中文题意
- 正文左右双栏：英文 / 中文逐句对齐，句中带「第 N 句」与 S1–S8 标注
- 顶部「万能骨架」面板：空骨架＋填词速查表＋官方评分档位＋冲 12 分三件套
- 每篇卡片底部：考场替换清单（中文空意 → 英文写法），可一键复制

## 骨架口径

九句固定，只填 7 个名词（四级议论文另有第 8 句真事例证）：

```
1  What looks like a question about {N1} is really a question about {N2}.
   It is less a test of will than a test of arrangement.
3  The part people point to is {N3}.
4  I saw it last term: {N8}.
5  What it misses is the cost somebody else carries: {N4}.
6  Closing it takes habit, not resolve: a resolve lasts a week, a habit lasts a term.
7  The remedy is not a new slogan but three arrangements: {N5}, {N6}, and {N7}.
8  None of them needs much money, and each fits into an ordinary week.
9  Put that way, the argument about {N1} stops being a test of will
   and becomes something a timetable can settle.
```

换题只换题型收尾：议论文 / 二选一 / 关系·挑战·变化 / 好处型 / 应用文壳（提案·投稿·广告·信·新闻·报告）。

## 改内容

内容全部在 `内容源.json`，一条一篇。改完：

```bash
python 内容源校验.py     # 查漏填、中英写反、空位过长
python 重建页面.py       # 重出 index.html
```

只想用生成器：

```bash
cd build
cp ../内容源.json .
python build_site2.py    # 输出 四六级模板套用.html
```

`build/` 里的脚本只依赖 Python 3 标准库，不需要 pip 装任何东西。

## 说明

- 真题题干来自公开的历年考试回忆与真题汇编，仅作学习用途；题干版权归考试主办方。
- 页内范文为按骨架自写的示例，不是考场高分原文，请当作结构示范，不要当背诵范文。
- 词数：四级 160–176 词、六级 171–188 词，都在 120–180 / 150–200 的官方区间内。
