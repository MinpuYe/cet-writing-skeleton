# -*- coding: utf-8 -*-
"""把当前构建结果导出成「内容源.json」+「内容源.md」。

之后改内容只改这两个文件（或让别的 AI 改 JSON），再跑 build_site2.py 重建页面。
"""
import json
import pathlib

import build_site as B
import build_site2 as M2
from zh_all import ZH4, ZH6

WS = pathlib.Path(__file__).parent
OUT_JSON = WS / '内容源.json'
OUT_MD = WS / '内容源.md'

HEAD = (
    '这个文件是四六级作文模板页面的唯一内容源。改这里，再跑 build_site2.py，页面就重建。\n'
    '规则：\n'
    '1) 只改「标题 / 题干英文 / 中文题意 / 空位里的英文和中文 / 开头句 / 称呼 / 广告结尾」这些字段；\n'
    '2) 不要改 id、空位编号（N1、N8 这些）、样式 三个字段，它们是程序认位置用的；\n'
    '3) 空位英文必须是名词短语或一句完整短句（第 ⑧ 句），不要写成长段落；\n'
    '4) 改完保存为 UTF-8，别改文件名。'
)


def _d_key(y, p):
    return "%s|%s" % (y, p)


def export4():
    rows = []
    by_key = {}
    for d in B.D:
        pp = B.fixpaper(d['y'], d['p'])
        by_key[_d_key(d['y'], pp)] = d
    for it in B.ITEMS:
        k = _d_key(it['y'], it['p'])
        d = by_key.get(k, {})
        slots = {}
        for n in range(1, 13):
            nm = 'N%d' % n
            if nm in it['f']:
                slots[nm] = {'英文': it['f'][nm], '中文': it['z'].get(nm, '')}
        rows.append({
            'id': k,
            '年份': it['y'],
            '卷次': it['p'],
            '标题': it['cn'],
            '题型': it['typ'],
            '样式': it['kind'],
            '题干英文': B.PROMPTS.get(k, ''),
            '中文题意': it.get('src_z', ''),
            '空位': slots,
            '开头句': d.get('open') or '',
            '称呼英文': d.get('name') or '',
            '称呼中文': d.get('zn') or '',
            '广告结尾英文': d.get('tail') or '',
            '广告结尾中文': d.get('ztail') or '',
            '词数': it['wc'],
        })
    rows.sort(key=lambda r: (r['年份'], r['卷次']))
    return rows


def export6():
    rows = []
    for it, d in zip(M2.I6, M2.SIX):
        k = _d_key(it['y'], it['p'])
        slots = {nm: {'英文': it['f'][nm], '中文': it['z'].get(nm, '')}
                 for nm in sorted(it['f'], key=lambda x: int(x[1:]))}
        rows.append({
            'id': k,
            '年份': it['y'],
            '卷次': it['p'],
            '标题': it['cn'],
            '题型': it['typ'],
            '样式': it['kind'],
            '题干英文': d.get('en', ''),
            '中文题意': ZH6.get(k, ''),
            '空位': slots,
            '开头句': d.get('open') or '',
            '词数': it['wc'],
        })
    return rows


def to_md(rows, lv):
    out = []
    for r in rows:
        out.append('### %s %s　%s' % (r['年份'], r['卷次'], r['标题']))
        out.append('')
        out.append('- 题型：%s　样式：%s　词数：%s' % (r['题型'], r['样式'], r['词数']))
        out.append('- 题干英文：%s' % r['题干英文'])
        out.append('- 中文题意：%s' % r['中文题意'])
        for nm, v in r['空位'].items():
            out.append('- %s：%s　／　%s' % (nm, v['英文'], v['中文']))
        if r.get('开头句'):
            out.append('- 开头句：%s' % r['开头句'])
        if r.get('广告结尾英文'):
            out.append('- 广告结尾：%s　／　%s' % (r['广告结尾英文'], r['广告结尾中文']))
        out.append('')
    return '\n'.join(out)


def main():
    data = {
        '版本': 1,
        '说明': HEAD,
        '四级': export4(),
        '六级': export6(),
    }
    OUT_JSON.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding='utf-8')
    md = ['# 四六级作文模板 · 内容源（人读版）', '', HEAD, '', '---', '', '## 四级 52 套', '']
    md.append(to_md(data['四级'], 4))
    md.append('\n## 六级 51 套\n')
    md.append(to_md(data['六级'], 6))
    OUT_MD.write_text('\n'.join(md), encoding='utf-8')
    print('四级 %d 条 / 六级 %d 条' % (len(data['四级']), len(data['六级'])))
    print('json %.1f KB / md %.1f KB' % (OUT_JSON.stat().st_size / 1024, OUT_MD.stat().st_size / 1024))


if __name__ == '__main__':
    main()
