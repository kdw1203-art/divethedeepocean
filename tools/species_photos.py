"""도감 사진 채우기: 사진이 없는 생물(관찰 많은 순)에 iNaturalist 관찰 사진 중 CC BY / CC BY-SA / CC0 만 골라 연결.
결과: assets/sp_obs_photo.json  {inat_id: [사진id.확장자, 저작자 표기, 라이선스, 관찰id] 또는 [] (못 찾음, 다음 달 다시)}
도감 목록은 공개 읽기(species 표)라 사이트에 이미 공개된 publishable 키로 읽음. 사진 파일은 복사하지 않고 iNaturalist 공개 저장소 주소만 씀."""
import json, os, re, time, urllib.request, urllib.parse, datetime
OUT = 'assets/sp_obs_photo.json'
cfg = open('assets/cfg.js', encoding='utf-8').read()
URL = re.search(r'https://[a-z0-9]+\.supabase\.co', cfg).group(0)
KEY = re.search(r'sb_publishable_[A-Za-z0-9_-]+', cfg).group(0)
UA = {'User-Agent': 'divedeepocean-species-photos/1.0 (+https://www.divedeepocean.com)'}
LIC = {'cc-by': 'CC BY', 'cc-by-sa': 'CC BY-SA', 'cc0': 'CC0'}
try: done = json.load(open(OUT, encoding='utf-8'))
except Exception: done = {}
MAXMIN = float(os.environ.get('MAXMIN') or 95)
rows = []
for off in range(0, 20000, 1000):
    q = URL + '/rest/v1/species?' + urllib.parse.urlencode({'select': 'inat_id,obs', 'photo': 'is.null', 'inat_id': 'not.is.null', 'obs': 'gte.15', 'order': 'obs.desc'})
    req = urllib.request.Request(q, headers={'apikey': KEY, 'Authorization': 'Bearer ' + KEY, 'Range': '%d-%d' % (off, off + 999), **UA})
    try: d = json.load(urllib.request.urlopen(req, timeout=60))
    except Exception as e: print('species read stop', e); break
    rows += d
    if len(d) < 1000: break
# 포인트 화면에 나오는 생물 중 사진 없는 것을 먼저
spot_ids = []
if os.path.isdir('assets/spotx'):
    for f in sorted(os.listdir('assets/spotx')):
        if f in ('index.json', 'by_taxon.json') or not f.endswith('.json'): continue
        try: top = (json.load(open('assets/spotx/' + f, encoding='utf-8')).get('life') or {}).get('top') or []
        except Exception: continue
        spot_ids += [x['id'] for x in top if x.get('id') and not x.get('ph')]
seen = set(); order = []
for i in spot_ids + [r['inat_id'] for r in rows]:
    if i in seen: continue
    seen.add(i); order.append(i)
todo = [i for i in order if str(i) not in done or (done[str(i)] == [] and datetime.date.today().day <= 3)]
print('species without photo', len(rows), 'spot species', len(spot_ids), 'to try', len(todo), flush=True)
t0 = time.time(); n = hit = 0
for tid in todo:
    if time.time() - t0 > MAXMIN * 60: break
    u = 'https://api.inaturalist.org/v1/observations?' + urllib.parse.urlencode({'taxon_id': tid, 'photo_license': 'cc-by,cc-by-sa,cc0', 'quality_grade': 'research', 'order_by': 'votes', 'per_page': 3, 'photos': 'true'})
    d = None
    for a in range(3):
        try: d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60)); break
        except Exception as e: time.sleep(8 * (a + 1))
    if d is None: continue
    best = []
    for o in d.get('results', []):
        if (o.get('taxon') or {}).get('id') != tid and tid not in ((o.get('taxon') or {}).get('ancestor_ids') or []): continue
        for p in o.get('photos') or []:
            lic = LIC.get(p.get('license_code')); m = re.search(r'/photos/(\d+)/[a-z]+\.(\w+)', p.get('url') or '')
            if lic and m: best = [m.group(1) + '.' + m.group(2), (p.get('attribution') or '')[:100], lic, o['id']]; break
        if best: break
    done[str(tid)] = best; n += 1; hit += bool(best)
    if n % 200 == 0:
        json.dump(done, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); print(n, 'tried', hit, 'found', flush=True)
    time.sleep(1.0)
json.dump(done, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('tried', n, 'found', hit, 'total with photo', sum(1 for v in done.values() if v))
