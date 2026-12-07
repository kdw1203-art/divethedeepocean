"""위키데이터에 '다이빙 포인트'로 등록된 곳을 sites.json(포인트, type 1)에 더함.
위키데이터는 CC0. 이미 가까운 곳(약 600m)에 같은 이름이 있으면 건너뜀. 기존 항목은 지우지 않음.
위키백과 문서 링크는 assets/wd_sites.json 에 따로 저장 (지도 상세에서 '위키백과에서 보기')."""
import json, sys, time, urllib.request, urllib.parse, re
PATH = sys.argv[1] if len(sys.argv) > 1 else 'assets/sites.json'
OUTW = sys.argv[2] if len(sys.argv) > 2 else 'assets/wd_sites.json'
Q = '''SELECT ?item ?coord ?en ?ko ?wko ?wen WHERE {
  VALUES ?c { wd:Q2141554 wd:Q26205080 }
  ?item wdt:P31 ?c ; wdt:P625 ?coord .
  OPTIONAL { ?item rdfs:label ?en FILTER(lang(?en)="en") }
  OPTIONAL { ?item rdfs:label ?ko FILTER(lang(?ko)="ko") }
  OPTIONAL { ?wko schema:about ?item ; schema:isPartOf <https://ko.wikipedia.org/> }
  OPTIONAL { ?wen schema:about ?item ; schema:isPartOf <https://en.wikipedia.org/> }
}'''
d = None
for i in range(3):
    try:
        req = urllib.request.Request('https://query.wikidata.org/sparql?' + urllib.parse.urlencode({'query': Q}), headers={'Accept': 'application/sparql-results+json', 'User-Agent': 'divedeepocean-wikidata/1.0 (+https://www.divedeepocean.com)'})
        d = json.load(urllib.request.urlopen(req, timeout=120)); break
    except Exception as e:
        print('retry', e); time.sleep(20)
if not d: sys.exit('no data')
rows = {}
for b in d['results']['bindings']:
    m = re.match(r'Point\(([-\d.]+) ([-\d.]+)\)', b['coord']['value'])
    if not m: continue
    q = b['item']['value'].rsplit('/', 1)[1]
    r = rows.setdefault(q, {'q': q, 'lat': round(float(m.group(2)), 4), 'lon': round(float(m.group(1)), 4)})
    for k, src in (('en', 'en'), ('ko', 'ko'), ('wko', 'wko'), ('wen', 'wen')):
        if src in b and k not in r: r[k] = b[src]['value']
old = json.load(open(PATH, encoding='utf-8'))
norm = lambda s: re.sub(r'[^0-9a-z가-힣]', '', (s or '').lower())
grid = {}
for s in old: grid.setdefault((round(s[0]), round(s[1])), []).append(s)
add, W = [], {}
for r in rows.values():
    name = r.get('ko') or r.get('en')
    if not name or name.startswith('Q'): continue
    W['%.4f,%.4f' % (r['lat'], r['lon'])] = {k: r[k] for k in ('q', 'en', 'ko', 'wko', 'wen') if r.get(k)}
    near = [s for s in grid.get((round(r['lat']), round(r['lon'])), []) if abs(s[0] - r['lat']) < 0.006 and abs(s[1] - r['lon']) < 0.006]
    if any(norm(s[2]) in (norm(r.get('ko')), norm(r.get('en'))) for s in near) or any(s[3] == 1 and abs(s[0] - r['lat']) < 0.0015 and abs(s[1] - r['lon']) < 0.0015 for s in near): continue
    item = [r['lat'], r['lon'], name[:80], 1]
    grid.setdefault((round(r['lat']), round(r['lon'])), []).append(item); add.append(item)
json.dump(old + add, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
json.dump(W, open(OUTW, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('wikidata sites', len(rows), 'added', len(add), 'links', len(W))
