"""포인트 페이지 /spot/<id>.html (한국어)"""
import os, re, sys
from common import *
from regions import crumb_region, is_pool

ISO = {'일본': 'JP', '지부티': 'DJ', '몰디브': 'MV', '대한민국': 'KR', '네덜란드령': 'BQ', '팔라우': 'PW', '필리핀': 'PH', '인도네시아': 'ID',
       '말레이시아': 'MY', '호주': 'AU', '아이슬란드': 'IS', '케냐': 'KE', '탄자니아': 'TZ', '파푸아뉴기니': 'PG', '프랑스령 폴리네시아': 'PF',
       '미국': 'US', '태국': 'TH', '피지': 'FJ', '스페인': 'ES', '바하마': 'BS', '몰타': 'MT', '동티모르': 'TL', '콜롬비아': 'CO', '대만': 'TW',
       '이집트': 'EG', '요르단': 'JO', '인도': 'IN', '미국령': 'GU', '그리스': 'GR', '이탈리아': 'IT', '미크로네시아 연방': 'FM', '뉴질랜드': 'NZ',
       '도미니카 연방': 'DM', '마다가스카르': 'MG', '코스타리카': 'CR', '통가': 'TO', '모잠비크': 'MZ', '오만': 'OM', '튀르키예': 'TR', '멕시코': 'MX',
       '카보베르데': 'CV', '노르웨이': 'NO', '벨리즈': 'BZ', '온두라스': 'HN', '바누아투': 'VU', '키프로스': 'CY', '솔로몬 제도': 'SB', '베트남': 'VN',
       '세인트루시아': 'LC', '모리셔스': 'MU', '아르헨티나': 'AR', '영국령': 'KY', '파나마': 'PA', '에콰도르': 'EC', '남아프리카공화국': 'ZA',
       '쿡 제도': 'CK', '남극': 'AQ', '스리랑카': 'LK', '세이셸': 'SC', '쿠바': 'CU', '포르투갈': 'PT', '크로아티아': 'HR', '그레나다': 'GD'}
GRP = {'fish': '어류', 'crust': '갑각류', 'nudi': '갯민숭달팽이', 'echino': '극피동물', 'turtle': '바다거북', 'mammal': '해양 포유류', 'ceph': '두족류',
       'other': '기타 무척추', 'jelly': '해파리', 'coral': '산호·히드라', 'shark': '상어·가오리', 'reptile': '바다뱀'}
KO_FIX = {'Dugong dugon': '듀공'}
STAY = {'hotel': '호텔', 'guest_house': '게스트하우스', 'resort': '리조트', 'motel': '모텔', 'apartment': '레지던스', 'hostel': '호스텔', 'chalet': '펜션·샬레'}
PANEL_UL = '<ul style="margin:0;padding-left:18px;line-height:1.7">'


def life_slug(sci):
    return re.sub(r'[^a-z0-9]+', '-', sci.lower()).strip('-')


def dex_ids():
    """도감 목록: id → (학명, 한글, 영어, 그룹)"""
    ix = rj(os.path.join(ROOT, 'assets', 'dex', 'index.json'), [])
    return {r[0]: (r[1], r[2], r[3], r[4]) for r in ix}


def sp_name(sci, ko, en, KON):
    """생물 이름: 관찰 기록의 한글 이름 → 한글 이름 목록(species_about n) → 영어 이름 → 학명"""
    return ko or KON.get(sci) or KO_FIX.get(sci) or en or sci


def obs_panel(s, X, DEX, KON):
    L = (X or {}).get('life') or {}
    top = L.get('top') or []
    if not top:
        return ''
    li = []
    for t in top[:20]:
        dx = DEX.get(t['id'])
        nm = sp_name(t['sci'], t.get('ko'), t.get('en'), KON)
        g = t.get('g')
        b = ('<a href="/life/%s">%s</a>' % (life_slug(t['sci']), esc(nm))) if dx else esc(nm)
        li.append('<li><b>%s</b> <i>%s</i> <span class="small">%s · 기록 %s건</span></li>' % (b, esc(t['sci']), GRP.get(g, '기타 무척추'), '{:,}'.format(t['n'])))
    out = '<div class="panel"><b>이 바다에서 실제 관찰된 생물</b><p class="small" style="margin:4px 0 8px">반경 %skm 안 연구등급 관찰 기록 %s종 · %s건. 많이 기록된 생물:</p>' % (L.get('radius_km'), '{:,}'.format(L.get('species', 0)), '{:,}'.format(L.get('obs', 0)))
    out += PANEL_UL + ''.join(li) + '</ul>'
    mo = L.get('months') or []
    if mo and sum(mo):
        best = sorted(sorted(range(12), key=lambda k: -mo[k])[:3])
        out += '<p class="small" style="margin:8px 0 0">기록이 많은 달: %s.</p>' % ', '.join('%d월' % (k + 1) for k in best)
    out += '<p class="small" style="margin:8px 0 0">자료: <a href="https://www.inaturalist.org/observations?lat=%s&amp;lng=%s&amp;radius=%s&amp;quality_grade=research" rel="nofollow">iNaturalist</a></p></div>' % (s['lat'], s['lon'], L.get('radius_km'))
    return out


def month_panel(X, DEX, KON):
    L = (X or {}).get('life') or {}
    bym, bx = L.get('bym') or {}, L.get('bymx') or {}
    tops = {t['id']: t for t in (L.get('top') or [])}
    rows = []
    for m in range(1, 13):
        e = bym.get(str(m)) or []
        nm = []
        for i, n in e[:3]:
            x, t = bx.get(str(i)), tops.get(i)
            if x:
                nm.append(sp_name(x[0], x[1], x[2], KON))
            elif t:
                nm.append(sp_name(t['sci'], t.get('ko'), t.get('en'), KON))
            elif DEX.get(i):
                d_ = DEX[i]
                nm.append(sp_name(d_[0], d_[1], d_[2], KON))
        if nm:
            rows.append('<li><b>%d월</b> %s</li>' % (m, esc(', '.join(nm))))
    if len(rows) < 6:
        return ''
    return '<div class="panel"><b>달마다 자주 기록된 생물</b><ul style="margin:6px 0 0;padding-left:18px;line-height:1.8">' + ''.join(rows) + '</ul><p class="small" style="margin:6px 0 0">지난 몇 해 iNaturalist 연구등급 기록 기준이에요.</p></div>'


def sst_panel(X):
    t = (X or {}).get('sst') or {}
    mo = t.get('months') or []
    if len(mo) != 12 or any(v is None for v in mo):
        return ''
    th = ''.join('<th style="font-weight:600;font-size:12px;padding:4px 2px">%d</th>' % (k + 1) for k in range(12))
    td = ''.join('<td style="text-align:center;padding:4px 2px;border-bottom:1px solid var(--line)">%d°</td>' % round(v) for v in mo)
    return ('<div class="panel"><b>월별 평균 수온 (수면)</b><p class="small" style="margin:4px 0 8px">연중 %.1f~%.1f°C.</p><div style="overflow-x:auto"><table style="width:100%%;border-collapse:collapse;font-size:13px"><tr>%s</tr><tr>%s</tr></table></div>'
            '<p class="small" style="margin:8px 0 0">자료: Open-Meteo 해양 모델 (%s~%s 평균). 깊은 곳은 더 차가울 수 있습니다.</p></div>') % (min(mo), max(mo), th, td, t.get('from'), t.get('to'))


def _stay_li(d, n, k_, web):
    return '<li><b>%s</b> <span class="small">%s · %.1fkm%s</span></li>' % (esc(n), k_, d, (' · <a href="%s" rel="nofollow noopener">웹사이트</a>' % esc(web)) if web and web.startswith('http') else '')


def stay_panel(s, X, SITES):
    if is_pool(s):
        return ''
    X = X or {}
    nm = lambda d: d['name']
    if X.get('dive_stay'):
        dive = [(d['km'], nm(d), STAY.get(d.get('kind'), '숙소'), d.get('web')) for d in X['dive_stay']]
    else:
        dive = []
        for r in SITES:
            if r[3] != 2:
                continue
            k = km(s['lat'], s['lon'], r[0], r[1])
            if k <= 25:
                dive.append((k, r[2], '리조트', ''))
        dive.sort(key=lambda x: x[0])
    stay = [(d['km'], nm(d), STAY.get(d.get('kind'), '숙소'), d.get('web')) for d in (X.get('stay') or [])]
    dn = {x[1] for x in dive}
    stay = [x for x in stay if x[1] not in dn]
    if not dive and not stay:
        return ''
    out = '<div class="panel"><b>주변 다이빙 리조트 · 숙소</b>'
    if dive:
        out += '<p class="small" style="margin:6px 0 2px">다이빙 리조트 (25km 안)</p>' + PANEL_UL + ''.join(_stay_li(*x) for x in dive[:10]) + '</ul>'
    if stay:
        out += '<p class="small" style="margin:8px 0 2px">포인트 3km 안 숙소</p>' + PANEL_UL + ''.join(_stay_li(*x) for x in stay[:8]) + '</ul>'
    out += '<p class="small" style="margin:8px 0 0">© OpenStreetMap contributors · 가격·영업 여부는 숙소에 직접 확인하세요.</p></div>'
    return out


def wreck_panel(X):
    W = (X or {}).get('wrecks') or []
    if not W:
        return ''
    li = ''.join('<li><b>%s</b> <span class="small">%.1fkm%s%s</span></li>' % (esc(w['name']), w['km'], (' · 수심 %s' % esc(w['depth'])) if w.get('depth') else '', (' · 침몰 %s' % esc(w['sunk'])) if w.get('sunk') else '') for w in W[:8])
    return '<div class="panel"><b>근처 난파선</b><ul style="margin:6px 0 0;padding-left:18px;line-height:1.7">' + li + '</ul><p class="small" style="margin:8px 0 0">© OpenStreetMap contributors</p></div>'


def near_panels(s, SP):
    others = [x for x in SP if x['id'] != s['id'] and is_pool(x) == is_pool(s)]
    near = sorted(others, key=lambda x: km(s['lat'], s['lon'], x['lat'], x['lon']))[:6]
    nid = {x['id'] for x in near}
    same = [x for x in others if x['country'] == s['country'] and x['id'] not in nid][:8]
    out = ''
    if near:
        out += '<div class="panel"><b>가까운 곳</b><br>' + ' · '.join('<a href="/spot/%s">%s</a>' % (x['id'], esc(x['name'])) for x in near) + '</div>'
    if same:
        out += '<div class="panel"><b>%s의 다른 곳</b><br>' % esc(s['country']) + ' · '.join('<a href="/spot/%s">%s</a>' % (x['id'], esc(x['name'])) for x in same) + '</div>'
    return out


def has_en(s):
    """영어 페이지(/en/spot/…)는 나라 코드가 있는 포인트만 만듦"""
    return s['country'] in ISO


def hreflang(s):
    if not has_en(s):
        return ''
    u = SITE + '/spot/' + s['id']
    return '<link rel="alternate" hreflang="ko" href="%s"><link rel="alternate" hreflang="en" href="%s/en/spot/%s"><link rel="alternate" hreflang="x-default" href="%s">' % (u, SITE, s['id'], u)


def pool_info():
    t = rd(os.path.join(SRC, 'up136a.js'))
    m = re.search(r'^var POOLX136=(\{.*?\});?\s*$', t, re.M)
    return json.loads(m.group(1)) if m else {}


POOLX = {}


def page(s, SP, M, SITES, DEX, KON, CSSL):
    sid = s['id']
    ph = (M.get(sid) or {}).get('photos') or []
    img = (SITE + re.sub(r'\.webp$', '.jpg', ph[0]['src'])) if ph else SITE + '/assets/og.jpg'
    pool = is_pool(s)
    t = ('%s 잠수풀 · 수심·위치·이용 정보' % s['name']) if pool else ('%s 다이빙 · 시즌·수온·난이도 · %s' % (s['name'], s['country']))
    d = '%s (%s). %s 시즌 %s, 수심 %s, 수온 %s, 난이도 %s.' % (s['name'], s['en'], s['desc'], s['season'], s['depth'], s['temp'], s['lv'])
    url = SITE + '/spot/' + sid
    ld = {"@context": "https://schema.org", "@type": "TouristAttraction", "name": s['name'], "alternateName": s['en'], "description": s['desc'], "image": img,
          "geo": {"@type": "GeoCoordinates", "latitude": s['lat'], "longitude": s['lon']}, "address": {"@type": "PostalAddress", "addressCountry": ISO.get(s['country'], s['country'])},
          "touristType": ["스쿠버다이버", "프리다이버"], "url": url}
    if pool:
        P = POOLX.get(sid) or {}
        ad = {"@type": "PostalAddress"}
        if P.get('a'):
            ad['streetAddress'] = P['a']
        if P.get('s'):
            ad['addressRegion'] = P['s']
        ad['addressCountry'] = 'KR'
        ld = {"@context": "https://schema.org", "@type": ["SportsActivityLocation", "TouristAttraction"], "name": s['name'], "alternateName": s['en'], "description": s['desc'], "image": img,
              "geo": {"@type": "GeoCoordinates", "latitude": s['lat'], "longitude": s['lon']}, "address": ad, "url": url}
        if P.get('t'):
            ld['telephone'] = P['t']
        if P.get('w'):
            ld['sameAs'] = [P['w']]
        rg = ('/pools', '국내 잠수풀')
    else:
        r_ = crumb_region(s)
        rg = ('/dive/' + r_[0], r_[1]) if r_ else ('/spot', '전체 포인트')
    items = [('홈', SITE + '/'), (rg[1], SITE + rg[0]), (s['name'], url)]
    X = rj(os.path.join(os.environ.get('DTDO_SPOTX') or os.path.join(ROOT, 'assets', 'spotx'), sid + '.json'))
    head = ('<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s | Dive the deep ocean</title>'
            '<meta name="description" content="%s"><link rel="canonical" href="%s">%s'
            '<meta property="og:type" content="article"><meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:image" content="%s"><meta name="twitter:card" content="summary_large_image">'
            '<link rel="icon" href="/assets/icon-192.png"><link rel="stylesheet" href="%s"><script type="application/ld+json">%s</script>%s<script type="application/ld+json">%s</script>%s</head>') % (
        esc(t), esc(d), url, hreflang(s), esc(t), esc(d), img, CSSL, jd(ld), ADS, crumb_ld(items), RSS)
    crumb = '<nav class="crumb" aria-label="breadcrumb" style="font-size:13px;color:var(--sub)"><a href="/" style="color:var(--sub)">홈</a> › <a href="%s" style="color:var(--sub)">%s</a> › %s</nav>' % (rg[0], esc(rg[1]), esc(s['name']))
    figs = ''.join('<figure style="margin:0"><img src="%s" alt="%s" loading="lazy" style="width:100%%;border-radius:12px"><figcaption class="small"><a href="%s">%s · %s</a></figcaption></figure>' % (
        esc(p.get('thumb') or p['src']), esc(s['name']), esc(p['page']), esc(p['author']), esc(p['license'])) for p in ph[:3])
    life = ' · '.join(esc(l) for l in s['life'])
    body = ('<body style="background:var(--bg);color:var(--ink)"><main style="max-width:860px;margin:0 auto;padding:24px 16px;display:flex;flex-direction:column;gap:16px"><a href="/" style="font-weight:700;color:var(--sea)">Dive the deep ocean</a>'
            + crumb + '<h1 style="margin:0">%s</h1><p style="margin:0;color:var(--sub)">%s · %s · %s</p><div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:10px">%s</div><p>%s</p>'
            '<div class="panel"><b>시즌</b> %s · <b>수심</b> %s · <b>수온</b> %s · <b>난이도</b> %s</div><div class="panel"><b>만날 수 있는 생물</b><br>%s</div><div class="panel"><b>가는 길</b><br>%s</div>') % (
        esc(s['name']), esc(s['en']), esc(s['country']), esc(s['kind']), figs, esc(s['desc']), esc(s['season']), esc(s['depth']), esc(s['temp']), esc(s['lv']), life or '—', esc(s['gw']))
    body += obs_panel(s, X, DEX, KON) + month_panel(X, DEX, KON) + sst_panel(X) + stay_panel(s, X, SITES) + wreck_panel(X)
    body += '<a class="btn btn-pri" href="/#spot-%s" style="align-self:flex-start">앱에서 지도·후기·리조트 보기</a><p class="small">일반적으로 알려진 정보예요. 실제 상황은 현지 브리핑을 따르세요.</p>' % sid
    body += near_panels(s, SP) + '</main></body></html>'
    return head + body


def main():
    SP = spots()
    M = rj(os.path.join(ROOT, 'assets', 'media', 'media.json'), {})
    SITES = rj(os.path.join(ROOT, 'assets', 'sites.json'), [])
    DEX = dex_ids()
    KON = (rj(os.path.join(ROOT, 'assets', 'media', 'species_about.json'), {}) or {}).get('n') or {}
    CSSL = css_href()
    POOLX.update(pool_info())
    for s in SP:
        wr('spot/%s.html' % s['id'], page(s, SP, M, SITES, DEX, KON, CSSL))
    wr('spot/index.html', index_page(SP, CSSL))
    print('spot pages', len(SP) + 1)


if __name__ == '__main__':
    main()


def index_page(SP, CSSL):
    """전체 포인트 목록 /spot/index.html"""
    from gen_dive import region_order
    n = len(SP)
    T = '다이빙 포인트·잠수풀 %d곳 전체 목록' % n
    D = '전 세계 다이빙 포인트와 국내 잠수풀 %d곳의 시즌·수심·수온·가는 길을 나라별로 모았어요.' % n
    U = SITE + '/spot'
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": T, "description": D, "url": U, "inLanguage": "ko"}
    head = ('<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s | Dive the deep ocean</title><meta name="description" content="%s">'
            '<link rel="canonical" href="%s"><link rel="alternate" hreflang="ko" href="%s"><link rel="alternate" hreflang="en" href="%s/en/spot"><link rel="alternate" hreflang="x-default" href="%s">'
            '<meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:image" content="%s/assets/og.jpg"><link rel="stylesheet" href="%s"><script type="application/ld+json">%s</script>%s</head>') % (
        esc(T), esc(D), U, U, SITE, U, esc(T), esc(D), SITE, CSSL, jd(ld), ADS)
    order = region_order(SP)
    body = ('<body style="background:var(--bg);color:var(--ink)"><main style="max-width:860px;margin:0 auto;padding:24px 16px;display:flex;flex-direction:column;gap:16px"><a href="/" style="font-weight:700;color:var(--sea)">Dive the deep ocean</a>'
            '<h1 style="margin:0">%s</h1><p style="margin:0;color:var(--sub)">%s</p>') % (esc(T), esc(D))
    body += '<section class="panel" id="hubs"><h2 style="margin:0 0 8px">지역·나라별로 비교하기</h2><p style="margin:0;line-height:2">%s</p></section>' % ' · '.join('<a href="/dive/%s">%s</a>' % (r[0], esc(r[1])) for r in order)
    by = {}
    for s in SP:
        by.setdefault(s['country'], []).append(s)
    cs = sorted(by, key=lambda c: (c != '대한민국', c))
    for c in cs:
        L = sorted(by[c], key=lambda s: s['name'])
        body += '<section class="panel"><h2 style="margin:0 0 8px">%s <span class="small">%d</span></h2><p style="margin:0;line-height:1.9">%s</p></section>' % (
            esc(c), len(L), ' · '.join('<a href="/spot/%s">%s</a>%s' % (s['id'], esc(s['name']), ' <span class="small">(잠수풀)</span>' if is_pool(s) else '') for s in L))
    body += '<a class="btn btn-pri" href="/#map" style="align-self:flex-start">앱에서 지도로 보기</a></main></body></html>'
    return head + body
