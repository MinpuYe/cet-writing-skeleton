# -*- coding: utf-8 -*-
"""把「内容源.json」里的内容覆盖回构建数据。构建时自动调用，不用手工跑。"""
import json
import pathlib

PATH = pathlib.Path(__file__).with_name('内容源.json')
_WARN = []


def load():
    if not PATH.exists():
        return None
    try:
        return json.loads(PATH.read_text(encoding='utf-8'))
    except Exception as e:  # noqa: BLE001
        print('!! 内容源.json 读不了（%s），本次按代码里的原始内容构建' % e, flush=True)
        return None


def _clean(v):
    return v.strip() if isinstance(v, str) else ''


def _flush():
    if _WARN:
        print('!! 内容源.json 有 %d 处对不上：' % len(_WARN), flush=True)
        for w in _WARN[:10]:
            print('   -', w, flush=True)
        _WARN.clear()


def apply4(D, PROMPTS, PROMPTS_ZH, ZMAP, EX_EN, EX_ZH, fixpaper):
    data = load()
    if not data:
        return 0
    rows = data.get('四级') or []
    idx = {}
    for d in D:
        idx['%s|%s' % (d['y'], fixpaper(d['y'], d['p']))] = d
    n = 0
    for r in rows:
        k = _clean(r.get('id'))
        d = idx.get(k)
        if d is None:
            _WARN.append('四级 找不到题目：%s' % k)
            continue
        y, pp = d['y'], fixpaper(d['y'], d['p'])
        if _clean(r.get('标题')):
            d['cn'] = _clean(r.get('标题'))
        if _clean(r.get('题型')):
            d['typ'] = _clean(r.get('题型'))
        if _clean(r.get('题干英文')):
            PROMPTS[k] = _clean(r.get('题干英文'))
        if _clean(r.get('中文题意')):
            PROMPTS_ZH[k] = _clean(r.get('中文题意'))
        if '开头句' in r:
            d['open'] = _clean(r.get('开头句')) or None
        if _clean(r.get('称呼英文')):
            d['name'] = _clean(r.get('称呼英文'))
        if _clean(r.get('称呼中文')):
            d['zn'] = _clean(r.get('称呼中文'))
        if _clean(r.get('广告结尾英文')):
            d['tail'] = _clean(r.get('广告结尾英文'))
        if _clean(r.get('广告结尾中文')):
            d['ztail'] = _clean(r.get('广告结尾中文'))
        zset = {}
        for nm, v in (r.get('空位') or {}).items():
            if not isinstance(v, dict):
                continue
            en, zh = _clean(v.get('英文')), _clean(v.get('中文'))
            if nm not in d['f']:
                if d['kind'] in ('A', 'A7') and nm == 'N8':
                    if en:
                        EX_EN[(y, pp)] = en
                    if zh:
                        EX_ZH[(y, pp)] = zh
                        ZMAP.setdefault(k, {})[nm] = zh
                    zset[nm] = zh
                    continue
                _WARN.append('%s 没有空位 %s（已忽略）' % (k, nm))
                continue
            if en:
                d['f'][nm] = en
            if zh:
                ZMAP.setdefault(k, {})[nm] = zh
                zset[nm] = zh
        n += 1
    print('内容源.json 生效：四级 %d 条' % n, flush=True)
    _flush()
    return n


def apply6(SIX, ZH6):
    data = load()
    if not data:
        return 0
    rows = data.get('六级') or []
    idx = {'%s|%s' % (d['y'], d['p']): d for d in SIX}
    n = 0
    for r in rows:
        k = _clean(r.get('id'))
        d = idx.get(k)
        if d is None:
            _WARN.append('六级 找不到题目：%s' % k)
            continue
        if _clean(r.get('标题')):
            d['cn'] = _clean(r.get('标题'))
        if _clean(r.get('题型')):
            d['typ'] = _clean(r.get('题型'))
        if _clean(r.get('题干英文')):
            d['en'] = _clean(r.get('题干英文'))
        if _clean(r.get('中文题意')):
            ZH6[k] = _clean(r.get('中文题意'))
        if '开头句' in r and _clean(r.get('开头句')):
            d['open'] = _clean(r.get('开头句'))
        for nm, v in (r.get('空位') or {}).items():
            if not isinstance(v, dict):
                continue
            en, zh = _clean(v.get('英文')), _clean(v.get('中文'))
            if nm not in d['f']:
                _WARN.append('%s 没有空位 %s（已忽略）' % (k, nm))
                continue
            if en:
                d['f'][nm] = en
            if zh:
                d['z'][nm] = zh
        n += 1
    print('内容源.json 生效：六级 %d 条' % n, flush=True)
    _flush()
    return n
