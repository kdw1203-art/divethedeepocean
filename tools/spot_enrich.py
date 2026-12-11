"""포인트별 자료 모으기 → assets/spotx/<id>.json
- 관찰된 바다 생물: iNaturalist 연구등급 관찰(포인트 반경 5km, 적으면 15km)을 생물 무리별로 세어 상위 40종
- 월별 평균 수온: Open-Meteo Marine API 해수면 온도(최근 2년) → 달마다 평균
- 주변 숙소: OpenStreetMap 숙소(호텔·리조트·게스트하우스 등) 반경 3km, 가까운 순 12곳 (이름·종류·등급·웹사이트·전화 — OSM에 공개된 값만)
- 근처 난파선: OpenStreetMap historic=wreck(이름 있는 것) 반경 30km, 가까운 순 10곳
입력: assets/spots_min.json (사이트 빌드가 만들어 둠). 잠수풀은 건너뜀. 실패한 항목은 이전 값을 그대로 둠."""
import json, os, sys, time, math, urllib.request, urllib.parse, datetime, re
OUT = 'assets/spotx'; os.makedirs(OUT, exist_ok=True)
SP = [s for s in json.load(open('assets/spots_min.json', encoding='utf-8')) if not s.get('pool')]
ONLY = [x for x in (os.environ.get('ONLY') or '').split(',') if x]
if ONLY: SP = [s for s in SP if s['id'] in ONLY]
UA = {'User-Agent': 'divedeepocean-spot-enrich/1.0 (+https://www.divedeepocean.com)'}
HANGUL = re.compile('[가-힣]')

def get(u, data=None, tries=3, timeout=90, sleep=1.1):
    for i in range(tries):
        try:
            req = urllib.request.Request(u, data=data, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                b = r.read(); time.sleep(sleep); return json.loads(b)
        except Exception as e:
            print('  retry', i + 1, u[:90], type(e).__name__, str(e)[:80], flush=True); time.sleep(6 * (i + 1))
    return None

def km(a, b, c, d):
    x = math.radians(c - a); y = math.radians(d - b) * math.cos(math.radians((a + c) / 2)); return round(6371 * math.hypot(x, y), 2)

def load(sid):
    try: return json.load(open(f'{OUT}/{sid}.json', encoding='utf-8'))
    except Exception: return {}

# ---- 1) 생물 무리 (iNaturalist 분류 id를 이름으로 찾아 둠) ----
GROUPS = [('Actinopterygii', 'fish'), ('Elasmobranchii', 'shark'), ('Cephalopoda', 'ceph'), ('Nudibranchia', 'nudi'), ('Cheloniidae', 'turtle'), ('Dermochelyidae', 'turtle'),
          ('Cetacea', 'mammal'), ('Sirenia', 'mammal'), ('Pinnipedia', 'mammal'), ('Anthozoa', 'coral'), ('Hydrozoa', 'coral'), ('Scyphozoa', 'jelly'), ('Asteroidea', 'echino'), ('Echinoidea', 'echino'),
          ('Holothuroidea', 'echino'), ('Crinoidea', 'echino'), ('Ophiuroidea', 'echino'), ('Decapoda', 'crust'), ('Stomatopoda', 'crust'), ('Ascidiacea', 'other'), ('Porifera', 'other'), ('Polycladida', 'other'), ('Hydrophiinae', 'reptile')]
GID = {}
for name, g in GROUPS:
    d = get('https://api.inaturalist.org/v1/taxa?' + urllib.parse.urlencode({'q': name, 'per_page': 10}))
    for t in (d or {}).get('results', []):
        if t.get('name', '').lower() == name.lower() and t.get('rank') != 'species':
            GID[t['id']] = g; break
print('taxon groups', len(GID), flush=True)
# 민물고기는 빼기 (해안 포인트 반경에 강·저수지가 걸리는 경우)
FRESH = ['Cypriniformes', 'Siluriformes', 'Characiformes', 'Gymnotiformes', 'Osteoglossiformes', 'Esociformes', 'Percopsiformes', 'Lepisosteiformes', 'Amiiformes', 'Polypteriformes',
         'Cichlidae', 'Centrarchidae', 'Percidae', 'Salmonidae', 'Poeciliidae', 'Osphronemidae', 'Channidae', 'Odontobutidae', 'Gasterosteidae', 'Cyprinodontidae', 'Rhinogobius', 'Tridentiger', 'Adrianichthyidae', 'Synbranchidae']
EXCL = set()
for name in FRESH:
    d = get('https://api.inaturalist.org/v1/taxa?' + urllib.parse.urlencode({'q': name, 'per_page': 10}))
    for t in (d or {}).get('results', []):
        if t.get('name', '').lower() == name.lower(): EXCL.add(t['id']); break
print('freshwater groups excluded', len(EXCL), flush=True)
TAXA = ','.join(str(i) for i in GID)

def life(s):
    best = None
    for rad in (5, 15):
        top = []; total = 0
        for page in (1, 2):
            d = get('https://api.inaturalist.org/v1/observations/species_counts?' + urllib.parse.urlencode({'lat': s['lat'], 'lng': s['lon'], 'radius': rad, 'quality_grade': 'research', 'taxon_id': TAXA, 'per_page': 50, 'page': page, 'locale': 'ko'}))
            if not d: return None
            total = d.get('total_results', 0)
            for r in d.get('results', []):
                t = r.get('taxon') or {}
                anc = set(t.get('ancestor_ids') or [])
                grp = next((GID[a] for a in anc if a in GID), None) or GID.get(t.get('id'))
                if not grp or (anc & EXCL): continue
                cn = t.get('preferred_common_name') or ''
                ph = t.get('default_photo') or {}
                top.append({'id': t.get('id'), 'sci': t.get('name'), 'ko': cn if HANGUL.search(cn) else '', 'en': '' if HANGUL.search(cn) else cn, 'n': r.get('count', 0), 'g': grp,
                            'ph': ph.get('square_url') if (ph.get('license_code') or '') in ('cc-by', 'cc-by-sa', 'cc0') else '', 'pha': ph.get('attribution', '')[:120] if (ph.get('license_code') or '') in ('cc-by', 'cc-by-sa', 'cc0') else ''})
            if len(d.get('results', [])) < 50: break
        obs = sum(x['n'] for x in top)
        top.sort(key=lambda x: -x['n']); pick = top[:40]; have = {x['id'] for x in pick}
        for g in ('shark', 'turtle', 'mammal', 'ceph', 'reptile', 'coral', 'echino', 'crust', 'nudi', 'fish'):
            ext = [x for x in top if x['g'] == g and x['id'] not in have][:max(0, 4 - sum(1 for x in pick if x['g'] == g))]
            pick += ext; have |= {x['id'] for x in ext}
        best = {'radius_km': rad, 'species': total, 'obs': obs, 'top': pick}
        if obs >= 40: break
    return best

def hist(s, rad):
    d = get('https://api.inaturalist.org/v1/observations/histogram?' + urllib.parse.urlencode({'lat': s['lat'], 'lng': s['lon'], 'radius': rad, 'quality_grade': 'research', 'taxon_id': TAXA, 'date_field': 'observed', 'interval': 'month_of_year'}))
    m = ((d or {}).get('results') or {}).get('month_of_year')
    return [int(m.get(str(i), 0)) for i in range(1, 13)] if m else None

# ---- 2) 월별 평균 수온 (Open-Meteo Marine, 최근 2년) ----
def sst(s):
    end = datetime.date.today().replace(day=1) - datetime.timedelta(days=1)
    for yrs in (2, 1):
        start = end.replace(year=end.year - yrs) + datetime.timedelta(days=1)
        for dla, dlo in ((0, 0), (0.08, 0), (-0.08, 0), (0, 0.08), (0, -0.08), (0.15, 0.15), (-0.15, -0.15), (0.15, -0.15), (-0.15, 0.15)):
            d = get('https://marine-api.open-meteo.com/v1/marine?' + urllib.parse.urlencode({'latitude': round(s['lat'] + dla, 3), 'longitude': round(s['lon'] + dlo, 3), 'hourly': 'sea_surface_temperature', 'start_date': start.isoformat(), 'end_date': end.isoformat(), 'timezone': 'GMT', 'cell_selection': 'sea'}), tries=2, sleep=0.4)
            h = (d or {}).get('hourly') or {}
            T, V = h.get('time') or [], h.get('sea_surface_temperature') or []
            acc = {}
            for t, v in zip(T, V):
                if v is None: continue
                m = int(t[5:7]); day = t[:10]
                acc.setdefault(m, {}).setdefault(day, []).append(v)
            if sum(len(x) for x in acc.values()) < 200: continue
            months = []
            for m in range(1, 13):
                days = acc.get(m, {})
                months.append(round(sum(sum(v) / len(v) for v in days.values()) / len(days), 1) if len(days) >= 15 else None)
            if sum(1 for x in months if x is not None) >= 8:
                return {'months': months, 'from': start.isoformat(), 'to': end.isoformat(), 'at': [round(s['lat'] + dla, 3), round(s['lon'] + dlo, 3)]}
    return None

# ---- 3) 주변 숙소·난파선 (OpenStreetMap, 15곳씩 묶어 한 번에) ----
EP = ['https://overpass-api.de/api/interpreter', 'https://overpass.private.coffee/api/interpreter', 'https://maps.mail.ru/osm/tools/overpass/api/interpreter', 'https://overpass.kumi.systems/api/interpreter']
RR = [0]
def overpass(q):
    data = urllib.parse.urlencode({'data': '[out:json][timeout:50];' + q}).encode()
    for k in range(len(EP)):
        ep = EP[(RR[0] + k) % len(EP)]
        d = get(ep, data=data, tries=1, timeout=60, sleep=1.5)
        if d is not None and 'elements' in d:
            RR[0] = (RR[0] + k + 1) % len(EP); return d.get('elements', [])
    return None
def pos(e): return (e.get('lat') or (e.get('center') or {}).get('lat'), e.get('lon') or (e.get('center') or {}).get('lon'))
STAY = {'hotel': '호텔', 'resort': '리조트', 'guest_house': '게스트하우스', 'hostel': '호스텔', 'apartment': '레지던스', 'motel': '모텔', 'chalet': '펜션·샬레'}
def places(batch):
    q = '(' + ''.join('nwr(around:3000,%f,%f)["tourism"~"^(hotel|resort|guest_house|hostel|apartment|motel|chalet)$"]["name"];nwr(around:20000,%f,%f)["historic"="wreck"]["name"];' % (s['lat'], s['lon'], s['lat'], s['lon']) for s in batch) + ');out center tags 400;'
    E = overpass(q)
    if E is None: return None
    res = {}
    for s in batch:
        st, wr, dv = [], [], []
        for e in E:
            la, lo = pos(e)
            if la is None: continue
            t = e.get('tags', {}); d = km(s['lat'], s['lon'], la, lo)
            if t.get('historic') == 'wreck':
                if d <= 20: wr.append({'name': t.get('name:ko') or t.get('name'), 'en': t.get('name:en') or '', 'lat': round(la, 5), 'lon': round(lo, 5), 'km': d, 'depth': t.get('wreck:depth') or t.get('depth') or t.get('seamark:wreck:depth') or '', 'sunk': t.get('wreck:date_sunk') or t.get('wreck:date') or '', 'osm': e['type'][0] + str(e['id'])})
            elif t.get('tourism') in STAY and d <= 25 and re.search('div(e|ing|er)|scuba|다이빙|다이브|ダイビング|潜水|plong|tauch|buceo|selam', (t.get('name') or '') + ' ' + (t.get('name:en') or ''), re.I):
                dv.append({'name': t.get('name:ko') or t.get('name'), 'en': t.get('name:en') or '', 'kind': t.get('tourism'), 'stars': t.get('stars') or '', 'web': t.get('website') or t.get('contact:website') or '', 'tel': t.get('phone') or t.get('contact:phone') or '', 'lat': round(la, 5), 'lon': round(lo, 5), 'km': d, 'osm': e['type'][0] + str(e['id'])})
                if d <= 3: st.append(dict(dv[-1]))
            elif t.get('tourism') in STAY and d <= 3:
                st.append({'name': t.get('name:ko') or t.get('name'), 'en': t.get('name:en') or '', 'kind': t.get('tourism'), 'stars': t.get('stars') or '', 'web': t.get('website') or t.get('contact:website') or '', 'tel': t.get('phone') or t.get('contact:phone') or '', 'lat': round(la, 5), 'lon': round(lo, 5), 'km': d, 'osm': e['type'][0] + str(e['id'])})
        uniq = lambda L: list({x['osm']: x for x in sorted(L, key=lambda x: x['km'])}.values())
        res[s['id']] = {'stay': uniq(st)[:12], 'wrecks': uniq(wr)[:10], 'dive_stay': uniq(dv)[:15]}
    return res

PL = {}; t_pl = time.time(); BUDGET = float(os.environ.get('PLACES_MIN') or 35) * 60
for i in range(0, len(SP)):
    if os.environ.get('SKIPOSM') or time.time() - t_pl > BUDGET: break
    if os.environ.get('RESUME') and load(SP[i]['id']).get('osm_at') == datetime.date.today().isoformat(): continue
    r = places(SP[i:i + 1]); print('places', i, SP[i]['id'], 'ok' if r is not None else 'FAIL', flush=True)
    if r: PL.update(r)

today = datetime.date.today().isoformat(); IDX = {}; BYT = {}
for k, s in enumerate(SP):
    old = load(s['id']); new = dict(old); new['id'] = s['id']; new['v'] = 1
    if os.environ.get('RESUME') and old.get('life_at') == today and old.get('sst_at') == today:
        L = None; T = None
    else:
        L = life(s)
        if L is not None:
            H = hist(s, L['radius_km'])
            if H: L['months'] = H
            # 달마다 자주 기록된 생물(bym·bymx)은 따로 모은 자료라 새로 모을 때도 지우지 않음
            for k2 in ('bym', 'bymx'):
                if k2 in (old.get('life') or {}) and k2 not in L: L[k2] = old['life'][k2]
            new['life'] = L; new['life_at'] = today
        T = sst(s)
        if T is not None: new['sst'] = T; new['sst_at'] = today
    if s['id'] in PL: new.update(PL[s['id']]); new['osm_at'] = today
    json.dump(new, open(f"{OUT}/{s['id']}.json", 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    lf = new.get('life') or {}; m = [x for x in ((new.get('sst') or {}).get('months') or []) if x is not None]
    IDX[s['id']] = {'sp': lf.get('species', 0), 'obs': lf.get('obs', 0), 'tmin': min(m) if m else None, 'tmax': max(m) if m else None, 'stay': len(new.get('stay') or []), 'dstay': len(new.get('dive_stay') or []), 'wreck': len(new.get('wrecks') or [])}
    for x in lf.get('top') or []: BYT.setdefault(str(x['id']), []).append([s['id'], x['n']])
    print(k + 1, '/', len(SP), s['id'], 'life', (L or {}).get('obs'), 'sst', bool(T), 'stay', len(new.get('stay') or []), 'wreck', len(new.get('wrecks') or []), flush=True)
# 영어 이름 채우기 (한국어로 물어본 결과에는 영어 이름이 빠짐)
need = {}
for f in os.listdir(OUT):
    if not f.endswith('.json') or f in ('index.json', 'by_taxon.json'): continue
    d = json.load(open(f'{OUT}/{f}', encoding='utf-8'))
    for x in ((d.get('life') or {}).get('top') or []):
        if not x.get('en') and x.get('id'): need.setdefault(x['id'], []).append(f)
EN = {}
ids = list(need)
for i in range(0, len(ids), 30):
    d = get('https://api.inaturalist.org/v1/taxa/' + ','.join(map(str, ids[i:i + 30])) + '?locale=en')
    for t in (d or {}).get('results', []):
        if t.get('preferred_common_name') and not HANGUL.search(t['preferred_common_name']): EN[t['id']] = t['preferred_common_name']
for f in {f for L in need.values() for f in L}:
    d = json.load(open(f'{OUT}/{f}', encoding='utf-8')); ch = False
    for x in ((d.get('life') or {}).get('top') or []):
        if not x.get('en') and EN.get(x.get('id')): x['en'] = EN[x['id']]; ch = True
    if ch: json.dump(d, open(f'{OUT}/{f}', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('english names', len(EN), 'of', len(ids))
if not ONLY:
    json.dump({'at': today, 'spots': IDX}, open(f'{OUT}/index.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    json.dump({k: sorted(v, key=lambda x: -x[1])[:20] for k, v in BYT.items()}, open(f'{OUT}/by_taxon.json', 'w', encoding='utf-8'), separators=(',', ':'))
print('done', len(SP))
