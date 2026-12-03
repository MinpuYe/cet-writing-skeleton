# -*- coding: utf-8 -*-
"""改完内容源.json 先跑这个，检查有没有漏填、写错语言。"""
import json
import pathlib
import re

P = pathlib.Path(__file__).with_name('内容源.json')


def has_cjk(s):
    return re.search(r'[\u4e00-\u9fff]', s) is not None


def check(rows, lv, slot_max):
    bad = []
    for r in rows:
        rid = r.get('id', '?')
        if not (r.get('标题') or '').strip():
            bad.append('%s 标题空' % rid)
        if not (r.get('题干英文') or '').strip():
            bad.append('%s 题干英文空' % rid)
        if not (r.get('中文题意') or '').strip():
            bad.append('%s 中文题意空' % rid)
        if has_cjk(r.get('题干英文') or ''):
            bad.append('%s 题干英文里有中文' % rid)
        slots = r.get('空位') or {}
        if not slots:
            bad.append('%s 一个空位都没有' % rid)
        for nm, v in slots.items():
            en = (v.get('英文') or '').strip()
            zh = (v.get('中文') or '').strip()
            if not en:
                bad.append('%s %s 英文空' % (rid, nm))
            elif has_cjk(en):
                bad.append('%s %s 英文里有中文' % (rid, nm))
            if not zh:
                bad.append('%s %s 中文空' % (rid, nm))
            elif not has_cjk(zh):
                bad.append('%s %s 中文里没有中文' % (rid, nm))
            if len(en.split()) > 26:
                bad.append('%s %s 英文太长（%d 词）' % (rid, nm, len(en.split())))
    print('%s：%d 条，问题 %d 处' % (lv, len(rows), len(bad)))
    for b in bad[:40]:
        print('  -', b)
    return len(bad)


def main():
    data = json.loads(P.read_text(encoding='utf-8'))
    n = check(data.get('四级') or [], '四级', 12)
    n += check(data.get('六级') or [], '六级', 8)
    print('结论：', '通过' if n == 0 else '有 %d 处要改' % n)


if __name__ == '__main__':
    main()
