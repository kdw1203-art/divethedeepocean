"""영어 페이지: /en/spot/<id>.html, /en/spot/index.html, /en/dive/<지역>.html, /en/dive/index.html"""
import os, re, json, collections
from common import *
from regions import REGIONS, members, is_pool, crumb_region
import gen_spot as K
import gen_dive as G
from season import season_months

COUNTRY = {'대한민국': 'South Korea', '일본': 'Japan', '필리핀': 'Philippines', '호주': 'Australia', '인도네시아': 'Indonesia', '대만': 'Taiwan', '태국': 'Thailand',
           '미국': 'United States', '말레이시아': 'Malaysia', '멕시코': 'Mexico', '몰디브': 'Maldives', '이집트': 'Egypt', '미국령': 'U.S. territory', '베트남': 'Vietnam',
           '팔라우': 'Palau', '네덜란드령': 'Caribbean Netherlands', '남아프리카공화국': 'South Africa', '프랑스령 폴리네시아': 'French Polynesia', '바하마': 'Bahamas',
           '영국령': 'British territory', '미크로네시아 연방': 'Micronesia', '피지': 'Fiji', '파푸아뉴기니': 'Papua New Guinea', '스페인': 'Spain', '온두라스': 'Honduras',
           '세이셸': 'Seychelles', '모리셔스': 'Mauritius', '모잠비크': 'Mozambique', '탄자니아': 'Tanzania', '통가': 'Tonga', '뉴질랜드': 'New Zealand', '에콰도르': 'Ecuador',
           '코스타리카': 'Costa Rica', '벨리즈': 'Belize', '아이슬란드': 'Iceland', '몰타': 'Malta', '그리스': 'Greece', '튀르키예': 'Türkiye', '스리랑카': 'Sri Lanka', '오만': 'Oman',
           '쿠바': 'Cuba', '도미니카 연방': 'Dominica', '세인트루시아': 'St. Lucia', '그레나다': 'Grenada', '콜롬비아': 'Colombia', '파나마': 'Panama', '아르헨티나': 'Argentina',
           '동티모르': 'Timor-Leste', '인도': 'India', '바누아투': 'Vanuatu', '솔로몬 제도': 'Solomon Islands', '쿡 제도': 'Cook Islands', '크로아티아': 'Croatia', '키프로스': 'Cyprus',
           '이탈리아': 'Italy', '포르투갈': 'Portugal', '노르웨이': 'Norway', '요르단': 'Jordan', '지부티': 'Djibouti', '카보베르데': 'Cape Verde', '케냐': 'Kenya',
           '마다가스카르': 'Madagascar', '남극': 'Antarctica'}
GRP = {'fish': 'Fish', 'crust': 'Crustaceans', 'nudi': 'Nudibranchs', 'echino': 'Echinoderms', 'turtle': 'Turtles', 'mammal': 'Marine mammals', 'ceph': 'Cephalopods',
       'other': 'Other invertebrates', 'jelly': 'Jellyfish', 'coral': 'Corals &amp; hydroids', 'shark': 'Sharks &amp; rays', 'reptile': 'Sea snakes'}
STAY = {'hotel': 'Hotel', 'guest_house': 'Guest house', 'resort': 'Resort', 'motel': 'Motel', 'apartment': 'Apartment', 'hostel': 'Hostel', 'chalet': 'Chalet'}
MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
LV = [('입문~', 'Beginner+'), ('입문', 'Beginner'), ('초급', 'Beginner'), ('중급', 'Intermediate'), ('상급', 'Advanced')]
E = {}
POOL_EN = {}


def load_dict():
    if not E:
        E.update(rj(os.path.join(ROOT, 'assets', 'en.json'), {}))
    return E


def t_full(s):
    return E.get(s, s)


def t_kind(s):
    if s in E:
        return E[s]
    out = []
    for p in s.split(' · '):
        if p not in E:
            return ''
        out.append(E[p])
    return ' · '.join(out)


def t_life(s):
    return ' · '.join(E[x] for x in s if x in E)


def t_lv(s):
    if s in E:
        return E[s]
    for a, b in LV:
        s = s.replace(a, b)
    return s


def t_temp(s):
    return s.replace('시설 확인', 'check with the pool').replace('약 ', 'about ')


def nm(s):
    return s['en'] or s['name']


def has_en(s):
    return s['country'] in COUNTRY and s['country'] in K.ISO


def obs_panel(s, X):
    L = (X or {}).get('life') or {}
    top = L.get('top') or []
    if not top:
        return ''
    li = ''.join('<li><b>%s</b> <i>%s</i> <span class="small">%s · %s records</span></li>' % (esc(t.get('en') or t['sci']), esc(t['sci']), GRP.get(t.get('g'), 'Other invertebrates'), '{:,}'.format(t['n'])) for t in top[:20])
    out = '<div class="panel"><b>Marine life actually recorded here</b><p class="small" style="margin:4px 0 8px">Research-grade records within %s km: %s species, %s records. Most recorded:</p>' % (L.get('radius_km'), '{:,}'.format(L.get('species', 0)), '{:,}'.format(L.get('obs', 0)))
    out += K.PANEL_UL + li + '</ul>'
    mo = L.get('months') or []
    if mo and sum(mo):
        best = sorted(sorted(range(12), key=lambda k: -mo[k])[:3])
        out += '<p class="small" style="margin:8px 0 0">Most records in %s.</p>' % ', '.join(MON[k] for k in best)
    out += '<p class="small" style="margin:8px 0 0">Data: <a href="https://www.inaturalist.org/observations?lat=%s&amp;lng=%s&amp;radius=%s&amp;quality_grade=research" rel="nofollow">iNaturalist</a></p></div>' % (s['lat'], s['lon'], L.get('radius_km'))
    return out


def month_panel(X, DEX):
    L = (X or {}).get('life') or {}
    bym, bx = L.get('bym') or {}, L.get('bymx') or {}
    tops = {t['id']: t for t in (L.get('top') or [])}
    rows = []
    for m in range(1, 13):
        names = []
        for i, n in (bym.get(str(m)) or [])[:3]:
            x, t = bx.get(str(i)), tops.get(i)
            if x:
                names.append(x[2] or x[0])
            elif t:
                names.append(t.get('en') or t['sci'])
            elif DEX.get(i):
                names.append(DEX[i][2] or DEX[i][0])
        if names:
            rows.append('<li><b>%s</b> %s</li>' % (MON[m - 1], esc(', '.join(names))))
    if len(rows) < 6:
        return ''
    return '<div class="panel"><b>Most recorded each month</b><ul style="margin:6px 0 0;padding-left:18px;line-height:1.8">' + ''.join(rows) + '</ul><p class="small" style="margin:6px 0 0">Based on research-grade iNaturalist records from past years.</p></div>'


def sst_panel(X):
    t = (X or {}).get('sst') or {}
    mo = t.get('months') or []
    if len(mo) != 12 or any(v is None for v in mo):
        return ''
    th = ''.join('<th style="font-weight:600;font-size:12px;padding:4px 2px">%s</th>' % MON[k] for k in range(12))
    td = ''.join('<td style="text-align:center;padding:4px 2px;border-bottom:1px solid var(--line)">%d°</td>' % round(v) for v in mo)
    return ('<div class="panel"><b>Average sea-surface temperature by month</b><p class="small" style="margin:4px 0 8px">%.1f–%.1f°C through the year.</p><div style="overflow-x:auto"><table style="width:100%%;border-collapse:collapse;font-size:13px"><tr>%s</tr><tr>%s</tr></table></div>'
            '<p class="small" style="margin:8px 0 0">Data: Open-Meteo marine model (%s to %s average). Deeper water can be colder.</p></div>') % (min(mo), max(mo), th, td, t.get('from'), t.get('to'))


def _li(d, n, k_, web):
    return '<li><b>%s</b> <span class="small">%s · %.1fkm%s</span></li>' % (esc(n), k_, d, (' · <a href="%s" rel="nofollow noopener">website</a>' % esc(web)) if web and web.startswith('http') else '')


def stay_panel(s, X, SITES):
    if is_pool(s):
        return ''
    X = X or {}
    if X.get('dive_stay'):
        dive = [(d['km'], d['name'], d.get('en') or d['name'], STAY.get(d.get('kind'), 'Lodging'), d.get('web')) for d in X['dive_stay']]
    else:
        dive = []
        for r in SITES:
            if r[3] != 2:
                continue
            k = km(s['lat'], s['lon'], r[0], r[1])
            if k <= 25:
                dive.append((k, r[2], r[2], 'Resort', ''))
        dive.sort(key=lambda x: x[0])
    dn = {x[1] for x in dive}
    stay = [(d['km'], d['name'], d.get('en') or d['name'], STAY.get(d.get('kind'), 'Lodging'), d.get('web')) for d in (X.get('stay') or []) if d['name'] not in dn]
    if not dive and not stay:
        return ''
    out = '<div class="panel"><b>Dive resorts & places to stay nearby</b>'
    if dive:
        out += '<p class="small" style="margin:6px 0 2px">Dive resorts (within 25 km)</p>' + K.PANEL_UL + ''.join(_li(x[0], x[2], x[3], x[4]) for x in dive[:10]) + '</ul>'
    if stay:
        out += '<p class="small" style="margin:8px 0 2px">Lodging within 3 km</p>' + K.PANEL_UL + ''.join(_li(x[0], x[2], x[3], x[4]) for x in stay[:8]) + '</ul>'
    out += '<p class="small" style="margin:8px 0 0">© OpenStreetMap contributors · Check prices and opening with the property.</p></div>'
    return out


def wreck_panel(X):
    W = (X or {}).get('wrecks') or []
    if not W:
        return ''
    li = ''.join('<li><b>%s</b> <span class="small">%.1fkm%s%s</span></li>' % (esc(w.get('en') or w['name']), w['km'], (' · depth %s' % esc(w['depth'])) if w.get('depth') else '', (' · sank %s' % esc(w['sunk'])) if w.get('sunk') else '') for w in W[:8])
    return '<div class="panel"><b>Wrecks nearby</b><ul style="margin:6px 0 0;padding-left:18px;line-height:1.7">' + li + '</ul><p class="small" style="margin:8px 0 0">© OpenStreetMap contributors</p></div>'


def near_panels(s, SP):
    others = [x for x in SP if x['id'] != s['id'] and is_pool(x) == is_pool(s)]
    near = sorted(others, key=lambda x: km(s['lat'], s['lon'], x['lat'], x['lon']))[:6]
    nid = {x['id'] for x in near}
    same = [x for x in others if x['country'] == s['country'] and x['id'] not in nid][:8]
    out = ''
    if near:
        out += '<div class="panel"><b>Nearby</b><br>' + ' · '.join('<a href="/en/spot/%s">%s</a>' % (x['id'], esc(nm(x))) for x in near) + '</div>'
    if same:
        out += '<div class="panel"><b>More in %s</b><br>' % esc(COUNTRY[s['country']]) + ' · '.join('<a href="/en/spot/%s">%s</a>' % (x['id'], esc(nm(x))) for x in same) + '</div>'
    return out


def spot_page(s, SP, M, SITES, DEX, CSSL):
    sid = s['id']
    ph = (M.get(sid) or {}).get('photos') or []
    img = (SITE + re.sub(r'\.webp$', '.jpg', ph[0]['src'])) if ph else SITE + '/assets/og.jpg'
    c = COUNTRY[s['country']]
    name = nm(s)
    desc = t_full(s['desc'])
    season, depth, temp, lv = t_full(s['season']), t_full(s['depth']), t_temp(s['temp']), t_lv(s['lv'])
    kind = t_kind(s['kind'])
    life = t_life(s['life'])
    T = '%s diving · %s' % (name, c)
    D = '%s (%s). %s Season %s, depth %s, water %s.' % (name, c, desc, season, depth, temp)
    U = SITE + '/en/spot/' + sid
    KU = SITE + '/spot/' + sid
    ld = {"@context": "https://schema.org", "@type": "TouristAttraction", "name": name, "alternateName": s['name'], "description": desc, "image": img,
          "geo": {"@type": "GeoCoordinates", "latitude": s['lat'], "longitude": s['lon']}, "address": {"@type": "PostalAddress", "addressCountry": K.ISO[s['country']]}, "url": KU}
    if is_pool(s):
        P = K.POOLX.get(sid) or {}
        PE = POOL_EN.get(sid) or {}
        ad = {"@type": "PostalAddress"}
        for k in ('streetAddress', 'addressRegion'):
            if PE.get(k):
                ad[k] = PE[k]
        ad['addressCountry'] = 'KR'
        ld = {"@context": "https://schema.org", "@type": ["SportsActivityLocation", "TouristAttraction"], "name": name, "alternateName": s['name'], "description": desc, "image": img,
              "geo": {"@type": "GeoCoordinates", "latitude": s['lat'], "longitude": s['lon']}, "address": ad, "url": KU}
        if P.get('t'):
            ld['telephone'] = P['t']
        if P.get('w'):
            ld['sameAs'] = [P['w']]
    rg = None if is_pool(s) else crumb_region(s)
    cr = ('/en/dive/' + rg[0], rg[2]) if rg else ('/en/spot', 'All dive spots')
    alt = '<link rel="alternate" hreflang="ko" href="%s"><link rel="alternate" hreflang="en" href="%s"><link rel="alternate" hreflang="x-default" href="%s">' % (KU, U, KU)
    X = rj(os.path.join(os.environ.get('DTDO_SPOTX') or os.path.join(ROOT, 'assets', 'spotx'), sid + '.json'))
    head = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s | Dive the deep ocean</title><meta name="description" content="%s"><link rel="canonical" href="%s">%s%s'
            '<meta property="og:type" content="article"><meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:image" content="%s"><meta name="twitter:card" content="summary_large_image">'
            '<link rel="icon" href="/assets/icon-192.png"><link rel="stylesheet" href="%s"><script type="application/ld+json">%s</script>%s<script type="application/ld+json">%s</script>%s</head>') % (
        esc(T), esc(D), U, alt, alt, esc(T), esc(D), img, CSSL, jd(ld), ADS, crumb_ld([('Home', SITE + '/en'), (cr[1], SITE + cr[0]), (name, U)]), RSS)
    figs = ''.join('<figure style="margin:0"><img src="%s" alt="%s" loading="lazy" style="width:100%%;border-radius:12px"><figcaption class="small"><a href="%s">%s · %s</a></figcaption></figure>' % (
        esc(p.get('thumb') or p['src']), esc(name), esc(p['page']), esc(p['author']), esc(p['license'])) for p in ph[:3])
    body = ('<body style="background:var(--bg);color:var(--ink)"><main style="max-width:860px;margin:0 auto;padding:24px 16px;display:flex;flex-direction:column;gap:16px"><a href="/?lang=en" style="font-weight:700;color:var(--sea)">Dive the deep ocean</a>'
            '<nav class="crumb" aria-label="breadcrumb" style="font-size:13px;color:var(--sub)"><a href="/en" style="color:var(--sub)">Home</a> › <a href="%s" style="color:var(--sub)">%s</a> › %s</nav>'
            '<h1 style="margin:0">%s</h1><p style="margin:0;color:var(--sub)">%s</p><div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:10px">%s</div><p>%s</p>'
            '<div class="panel"><b>Season</b> %s · <b>Depth</b> %s · <b>Water</b> %s · <b>Level</b> %s</div>') % (
        cr[0], esc(cr[1]), esc(name), esc(name), esc(c + (' · ' + kind if kind else '')), figs, esc(desc), esc(season), esc(depth), esc(temp), esc(lv))
    if life:
        body += '<div class="panel"><b>Marine life</b><br>%s</div>' % esc(life)
    body += obs_panel(s, X) + month_panel(X, DEX) + sst_panel(X) + stay_panel(s, X, SITES) + wreck_panel(X)
    body += '<a class="btn btn-pri" href="/?lang=en#spot-%s" style="align-self:flex-start">Open the map, reviews and dive centers</a><p class="small">General information only. Follow the local briefing on the day. <a href="/spot/%s">한국어</a></p>' % (sid, sid)
    body += near_panels(s, SP) + '</main></body></html>'
    return head + body


def main():
    load_dict()
    POOL_EN.update(rj(os.path.join(SRC, 'data', 'pool_en.json'), {}))
    K.POOLX.update(K.pool_info())
    SP = spots()
    M = rj(os.path.join(ROOT, 'assets', 'media', 'media.json'), {})
    SITES = rj(os.path.join(ROOT, 'assets', 'sites.json'), [])
    DEX = K.dex_ids()
    CSSL = css_href()
    n = 0
    for s in SP:
        if has_en(s):
            wr('en/spot/%s.html' % s['id'], spot_page(s, SP, M, SITES, DEX, CSSL))
            n += 1
    print('en spot pages', n)



BLURB = {'korea': 'Jeju, the East Sea and the South Sea', 'jeju': 'from Seogwipo to Chagwido and Marado',
         'east-sea': 'from Goseong and Yangyang to Uljin, Ulleungdo and Dokdo', 'south-sea': 'from Busan, Geoje and Tongyeong to Geomundo, Wando and Hongdo'}


def blurb(slug, mem):
    return BLURB.get(slug) or ', '.join(nm(s) for s in mem[:3])


def region_page(r, SP, MED, CSSL, order):
    slug, ko, en, rule = r
    mem = members(rule, SP)
    n = len(mem)
    beg = [s for s in mem if G.beginner(s)]
    U = SITE + '/en/dive/' + slug
    KU = SITE + '/dive/' + slug
    T = '%s diving: %d dive spots by season, water temperature and level' % (en, n)
    D = '%d dive spots in %s (%s) compared by season, depth, water temperature and level, with how to get there. %d suit beginners.' % (n, en, blurb(slug, mem), len(beg))
    img = next((G.photo(MED, s['id']) for s in mem if G.photo(MED, s['id'])), SITE + '/assets/og.jpg')
    cnt = G.month_counts(mem)
    mx = max(cnt)
    bm = G.best_months(cnt, en=True)
    lo, hi = G.temp_range(mem)
    faq = [('When is the best time to dive in %s?' % en, 'Most of the %d spots here are in season in %s (at most %d at once). Seasons differ by spot, so check each one in the list.' % (n, bm, mx)),
           ('Can beginners dive in %s?' % en, ('Yes. Spots that suit beginners include %s.' % ', '.join(nm(s) for s in beg[:6])) if beg else 'Most spots here are for intermediate divers and up.')]
    if lo is not None:
        faq.append(('How warm is the water in %s?' % en, 'Roughly %d–%d°C depending on the spot and season. Follow the local dive shop on wetsuit thickness.' % (lo, hi)))
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": T, "description": D, "url": U, "inLanguage": "en",
          "mainEntity": {"@type": "ItemList", "numberOfItems": n, "itemListElement": [{"@type": "ListItem", "position": k + 1, "url": SITE + '/en/spot/' + s['id'], "name": nm(s)} for k, s in enumerate(mem)]}}
    fl = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    head = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s | Dive the deep ocean</title><meta name="description" content="%s">'
            '<link rel="canonical" href="%s"><link rel="alternate" hreflang="ko" href="%s"><link rel="alternate" hreflang="x-default" href="%s"><link rel="alternate" hreflang="en" href="%s">'
            '<meta property="og:type" content="article"><meta property="og:site_name" content="Dive the deep ocean"><meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:url" content="%s"><meta property="og:image" content="%s"><meta name="twitter:card" content="summary_large_image">'
            '<link rel="icon" href="/assets/icon-192.png">%s<link rel="stylesheet" href="%s"><script type="application/ld+json">%s</script><script type="application/ld+json">%s</script><script type="application/ld+json">%s</script><style>%s</style></head>') % (
        esc(T), esc(D), U, KU, KU, U, esc(T), esc(D), U, img, RSS, CSSL, jd(ld),
        crumb_ld([('Home', SITE + '/en'), ('Diving guides', SITE + '/en/dive'), (en, U)]), jd(fl), G.STYLE)
    bars = ''.join('<i style="height:%d%%" title="%d"></i>' % (max(3, round(c * 100 / mx)) if mx else 3, c) for c in cnt)
    body = ('<body style="background:var(--bg);color:var(--ink)"><main style="max-width:860px;margin:0 auto;padding:24px 16px 48px;display:flex;flex-direction:column;gap:16px"><a href="/?lang=en" style="font-weight:700;color:var(--sea);text-decoration:none">Dive the deep ocean</a>'
            '<nav class="crumb" aria-label="breadcrumb"><a href="/en">Home</a> › <a href="/en/dive">Diving guides</a> › %s</nav><h1 style="margin:0;word-break:keep-all">%s</h1>'
            '<p style="margin:0;color:var(--sub);word-break:keep-all">We put %d dive spots in %s on one page so you can compare the season, depth, water temperature and level. %s</p>') % (
        esc(en), esc(T), n, esc(en), ('%d of them suit beginners.' % len(beg)) if beg else 'They are mostly for intermediate divers and up.')
    body += ('<section class="panel"><h2 style="margin:0 0 4px">Spots in season by month</h2><p class="small" style="margin:0 0 10px">Most spots are in season in %s (at most %d of %d)</p>'
             '<div class="mbar" role="img" aria-label="%s">%s</div><div class="mlab">%s</div></section>') % (
        bm, mx, n, ', '.join('%s %d' % (MON[k], c) for k, c in enumerate(cnt)), bars, ''.join('<span>%s</span>' % x for x in 'JFMAMJJASOND'))
    if beg:
        body += '<section class="panel"><h2 style="margin:0 0 6px">Good for beginners</h2><p style="margin:0;line-height:1.9">%s</p></section>' % ' · '.join('<a href="/en/spot/%s">%s</a>' % (s['id'], esc(nm(s))) for s in beg)
    li = []
    for s in mem:
        X = G.sstx(s['id'])
        extra = []
        mo = (X.get('sst') or {}).get('months') or []
        if len(mo) == 12 and all(v is not None for v in mo):
            extra.append('surface %d–%d°C by month' % (round(min(mo)), round(max(mo))))
        sp_ = (X.get('life') or {}).get('species')
        if sp_:
            extra.append('%s species recorded' % '{:,}'.format(sp_))
        kd = t_kind(s['kind'])
        li.append('<li><a href="/en/spot/%s">%s</a>%s<br><span class="small">Season %s · Depth %s · Water %s · Level %s</span>%s</li>' % (
            s['id'], esc(nm(s)), (' <span class="small">· %s</span>' % esc(kd)) if kd else '', esc(t_full(s['season'])), esc(t_full(s['depth'])), esc(t_temp(s['temp'])), esc(t_lv(s['lv'])),
            ('<br><span class="small">%s</span>' % ' · '.join(extra)) if extra else ''))
    body += '<section><h2 style="margin:0 0 10px">All %d spots</h2><ul class="sl">%s</ul></section>' % (n, ''.join(li))
    lc = collections.Counter()
    for s in mem:
        for l in s['life']:
            if l in E:
                lc[E[l]] += 1
    if lc:
        body += '<section class="panel"><h2 style="margin:0 0 6px">Marine life you may see</h2><p style="margin:0">%s</p></section>' % ' · '.join('%s (%d)' % (esc(k), v) for k, v in lc.most_common(10))
    body += '<section class="panel"><h2 style="margin:0 0 6px">FAQ</h2>' + ''.join('<p style="margin:8px 0"><b>%s</b><br>%s</p>' % (esc(q), esc(a)) for q, a in faq) + '</section>'
    body += '<section class="panel"><h2 style="margin:0 0 6px">More diving guides</h2><p class="hubs" style="margin:0">%s</p></section>' % ' · '.join('<a href="/en/dive/%s">%s</a>' % (o[0], esc(o[2])) for o in order if o[0] != slug)
    body += '<a class="btn btn-pri" href="/?lang=en#map" style="align-self:flex-start">Open the dive map in the app</a><p class="small">General information only. Follow the local briefing on the day.</p></main></body></html>'
    return head + body


def dive_index(SP, CSSL, order):
    T = 'Diving guides by region and country'
    D = 'Dive spots grouped by Korean region and by country, with season, water temperature and level.'
    U = SITE + '/en/dive'
    KU = SITE + '/dive'
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": T, "description": D, "url": U, "inLanguage": "en"}
    head = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s | Dive the deep ocean</title><meta name="description" content="%s">'
            '<link rel="canonical" href="%s"><link rel="alternate" hreflang="ko" href="%s"><link rel="alternate" hreflang="en" href="%s"><link rel="alternate" hreflang="x-default" href="%s">'
            '<meta property="og:type" content="article"><meta property="og:site_name" content="Dive the deep ocean"><meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:url" content="%s"><meta property="og:image" content="%s/assets/og.jpg"><meta name="twitter:card" content="summary_large_image">'
            '<link rel="icon" href="/assets/icon-192.png">%s<link rel="stylesheet" href="%s"><script type="application/ld+json">%s</script><script type="application/ld+json">%s</script><style>%s</style></head>') % (
        esc(T), esc(D), U, KU, U, KU, esc(T), esc(D), U, SITE, RSS, CSSL, jd(ld), crumb_ld([('Home', SITE + '/en'), ('Diving guides', U)]), G.STYLE)

    def li(r):
        mem = members(r[3], SP)
        return '<li><a href="/en/dive/%s">%s</a> <span class="small">· %d spots</span><br><span class="small">%s</span></li>' % (r[0], esc(r[2]), len(mem), esc(blurb(r[0], mem)))
    body = ('<body style="background:var(--bg);color:var(--ink)"><main style="max-width:860px;margin:0 auto;padding:24px 16px 48px;display:flex;flex-direction:column;gap:16px"><a href="/?lang=en" style="font-weight:700;color:var(--sea);text-decoration:none">Dive the deep ocean</a>'
            '<h1 style="margin:0;word-break:keep-all">%s</h1><p style="margin:0;color:var(--sub);word-break:keep-all">%s</p>') % (esc(T), esc(D))
    body += '<section class="panel"><h2 style="margin:0 0 8px">Korea</h2><ul class="sl">%s</ul></section>' % ''.join(li(r) for r in order if r[0] in G.KOREA)
    body += '<section class="panel"><h2 style="margin:0 0 8px">By country</h2><ul class="sl">%s</ul></section>' % ''.join(li(r) for r in order if r[0] not in G.KOREA)
    body += '<p class="small"><a href="/en/spot">All dive spots</a></p></main></body></html>'
    return head + body


def spot_index(SP, CSSL, order):
    L0 = [s for s in SP if has_en(s)]
    n = len(L0)
    T = 'All %d dive spots and pools by country' % n
    D = 'Season, depth, water temperature and access for %d dive spots and dive pools worldwide, grouped by country.' % n
    U = SITE + '/en/spot'
    KU = SITE + '/spot'
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": T, "description": D, "url": U, "inLanguage": "en"}
    head = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s | Dive the deep ocean</title><meta name="description" content="%s">'
            '<link rel="canonical" href="%s"><link rel="alternate" hreflang="ko" href="%s"><link rel="alternate" hreflang="en" href="%s"><link rel="alternate" hreflang="x-default" href="%s">'
            '<meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:image" content="%s/assets/og.jpg"><link rel="stylesheet" href="%s"><script type="application/ld+json">%s</script>%s</head>') % (
        esc(T), esc(D), U, KU, U, KU, esc(T), esc(D), SITE, CSSL, jd(ld), ADS)
    body = ('<body style="background:var(--bg);color:var(--ink)"><main style="max-width:860px;margin:0 auto;padding:24px 16px;display:flex;flex-direction:column;gap:16px"><a href="/?lang=en" style="font-weight:700;color:var(--sea)">Dive the deep ocean</a>'
            '<h1 style="margin:0">%s</h1><p style="margin:0;color:var(--sub)">%s</p>') % (esc(T), esc(D))
    body += '<section class="panel" id="hubs"><h2 style="margin:0 0 8px">Compare by region</h2><p style="margin:0;line-height:2">%s</p></section>' % ' · '.join('<a href="/en/dive/%s">%s</a>' % (r[0], esc(r[2])) for r in order)
    by = {}
    for s in L0:
        by.setdefault(COUNTRY[s['country']], []).append(s)
    for c in sorted(by, key=lambda c: (c != 'South Korea', c)):
        L = sorted(by[c], key=lambda s: nm(s))
        body += '<section class="panel"><h2 style="margin:0 0 8px">%s <span class="small">%d</span></h2><p style="margin:0;line-height:1.9">%s</p></section>' % (
            esc(c), len(L), ' · '.join('<a href="/en/spot/%s">%s</a>%s' % (s['id'], esc(nm(s)), ' <span class="small">(pool)</span>' if is_pool(s) else '') for s in L))
    body += '<a class="btn btn-pri" href="/?lang=en#map" style="align-self:flex-start">Open the map in the app</a></main></body></html>'
    return head + body


def main_all():
    main()
    SP = spots()
    MED = rj(os.path.join(ROOT, 'assets', 'media', 'media.json'), {})
    CSSL = css_href()
    order = G.region_order(SP)
    for r in REGIONS:
        wr('en/dive/%s.html' % r[0], region_page(r, SP, MED, CSSL, order))
    wr('en/dive/index.html', dive_index(SP, CSSL, order))
    wr('en/spot/index.html', spot_index(SP, CSSL, order))
    print('en dive pages', len(REGIONS) + 1, '+ en spot index')


if __name__ == '__main__':
    main_all()
