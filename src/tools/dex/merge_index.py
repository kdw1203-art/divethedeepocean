"""build_dex.py가 만든 새 종(built.json)을 assets/dex/index.json에 덧붙임. 페이지는 python3 src/build_pages.py로."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common2 import W, REPO
B = json.load(open(os.path.join(W, 'built.json')))
p = os.path.join(REPO, 'assets', 'dex', 'index.json')
ix = json.load(open(p)); have = {r[0] for r in ix}
new = [r for r in B['rows'] if r[0] not in have]
json.dump(ix + new, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('index', len(ix) + len(new), 'new', len(new))
