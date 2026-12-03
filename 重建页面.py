# -*- coding: utf-8 -*-
"""重建页面：读本目录的 内容源.json，调 build/ 里的生成器，输出 index.html。"""
import pathlib
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
BUILD = HERE / 'build'

if not (HERE / '内容源.json').exists():
    print('找不到 内容源.json')
    sys.exit(1)
shutil.copy(HERE / '内容源.json', BUILD / '内容源.json')

r = subprocess.run([sys.executable, 'build_site2.py'], cwd=BUILD)
if r.returncode != 0:
    print('构建失败，看上面的报错；index.html 没有更新。')
    sys.exit(r.returncode)

shutil.copy(BUILD / '四六级模板套用.html', HERE / 'index.html')
print('已重建：', HERE / 'index.html')
