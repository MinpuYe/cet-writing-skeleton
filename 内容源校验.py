# -*- coding: utf-8 -*-
"""校验本目录的 内容源.json：有没有漏填、中英写反、空位塞太长。"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
F = HERE / '内容源.json'


def has_cjk(s):
    return re.search(r'[\u4e00-\u9fff]', s) is not None


def check(rows, lv):
    bad = []
    for r in rows:
        rid = r.get('id', '?')
        for f in ('标题', '题干英文', '中文题意'):
            if not (r.get(f) or '').strip():
                bad.append('%s %s 是空的' % (rid, f))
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
    if not F.exists():
        print('找不到 内容源.json，检查是不是放错了目录。')
        sys.exit(1)
    try:
        data = json.loads(F.read_text(encoding='utf-8'))
    except Exception as e:  # noqa: BLE001
        print('JSON 语法错误，多半是少了个逗号或引号：')
        print(' ', e)
        sys.exit(1)
    n = check(data.get('四级') or [], '四级')
    n += check(data.get('六级') or [], '六级')
    if n == 0:
        print('结论：通过，可以重建。')
    else:
        print('结论：有 %d 处要改，改完再跑一次。' % n)
        sys.exit(2)


if __name__ == '__main__':
    main()
