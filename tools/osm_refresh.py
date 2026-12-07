"""Monthly OSM refresh for assets/sites.json.

Merges new dive centres / dive sites / dive resorts from OpenStreetMap (Overpass API)
into the existing list. Existing entries are never removed, so a failed or partial
Overpass run cannot shrink the data. Format: [lat, lon, name, type]
type 0 = 센터·샵, 1 = 포인트, 2 = 리조트·숙소
"""
import json, math, sys, time, urllib.request, urllib.parse

PATH = sys.argv[1] if len(sys.argv) > 1 else 'assets/sites.json'
EP = ['https://overpass-api.de/api/interpreter', 'https://overpass.kumi.systems/api/interpreter']
Q = """[out:json][timeout:180];
(
  nwr["shop"="scuba_diving"]({b});
  nwr["amenity"="dive_centre"]({b});
  nwr["leisure"="dive_centre"]({b});
  nwr["sport"="scuba_diving"]["name"]({b});
  nwr["scuba_diving:divespot"="yes"]["name"]({b});
  nwr["tourism"~"hotel|resort|guest_house"]["sport"="scuba_diving"]({b});
  nwr["sport"="free_diving"]["name"]({b});
  nwr["sport"="freediving"]["name"]({b});
  nwr["shop"="freediving"]({b});
  nwr["leisure"="swimming_pool"]["sport"~"scuba_diving|free_diving|freediving"]({b});
  nwr["leisure"="sports_centre"]["sport"~"scuba_diving|free_diving|freediving"]({b});
);
out center tags;"""
Q2 = """[out:json][timeout:170];
nwr["tourism"~"^(hotel|resort|guest_house|hostel|apartment)$"]["name"~"div(e|ing|er)|scuba|다이빙|다이브|ダイビング|潜水|plong|tauch|buceo|selam",i]({b});
out center tags;"""
TILES2 = [(la, lo, la + 15, lo + 30) for la in range(-45, 60, 15) for lo in range(-180, 180, 30)]
# 30x60 degree tiles keep each query small enough for public Overpass servers
TILES = [(la, lo, la + 30, lo + 60) for la in range(-60, 75, 30) for lo in range(-180, 180, 60)]

def kind(t):
    if t.get('scuba_diving:divespot') == 'yes' or t.get('leisure') == 'dive_site':
        return 1
    if t.get('tourism') in ('hotel', 'resort', 'guest_house', 'hostel', 'apartment'):
        return 2
    return 0

def extra(t):
    sp = t.get('sport', '')
    if t.get('leisure') == 'swimming_pool' or ('pool' in (t.get('name:en') or '').lower()) or any(k in (t.get('name') or '') for k in ('다이빙풀', '잠수풀')):
        return '다이빙풀'
    if 'free' in sp or t.get('shop') == 'freediving':
        return '프리다이빙'
    return None

def fetch(b, QQ=None):
    q = (QQ or Q).replace('{b}', '%s,%s,%s,%s' % b)
    data = urllib.parse.urlencode({'data': q}).encode()
    for ep in EP:
        for _ in range(2):
            try:
                req = urllib.request.Request(ep, data=data, headers={'User-Agent': 'divedeepocean-osm-refresh/1.0'})
                with urllib.request.urlopen(req, timeout=190) as r:
                    return json.load(r).get('elements', [])
            except Exception as e:
                print('retry', ep, b, e, file=sys.stderr)
                time.sleep(20)
    return None

def near(a, b):
    return abs(a[0] - b[0]) < 0.003 and abs(a[1] - b[1]) < 0.003

old = json.load(open(PATH, encoding='utf-8'))
grid = {}
for s in old:
    grid.setdefault((round(s[0], 1), round(s[1], 1)), []).append(s)
added, failed = [], 0
for b, QQ in [(b, None) for b in TILES] + [(b, Q2) for b in TILES2]:
    els = fetch(b, QQ)
    if els is None:
        failed += 1
        continue
    for e in els:
        t = e.get('tags', {})
        n = (t.get('name:ko') or t.get('name') or t.get('name:en') or '').strip()
        lat = e.get('lat') or (e.get('center') or {}).get('lat')
        lon = e.get('lon') or (e.get('center') or {}).get('lon')
        if not n or lat is None or lon is None:
            continue
        item = [round(lat, 4), round(lon, 4), n[:80], kind(t)]
        tag = extra(t) or ('다이빙 리조트' if QQ else None)
        if tag:
            item.append(tag)
        key = (round(item[0], 1), round(item[1], 1))
        if any(near(item, s) and s[2].lower() == item[2].lower() for s in grid.get(key, [])):
            continue
        grid.setdefault(key, []).append(item)
        added.append(item)
    if added:  # save after every tile so a timeout keeps what was found
        json.dump(old + added, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('tile', b, 'added so far', len(added), flush=True)
    time.sleep(5)
print('tiles failed', failed, 'added', len(added))
if added:
    json.dump(old + added, open(PATH, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
