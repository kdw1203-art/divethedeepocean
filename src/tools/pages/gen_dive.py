"""지역·나라별 다이빙 안내 /dive/<지역>.html, /dive/index.html (한국어)"""
import os, re, collections
from common import *
from regions import REGIONS, members, is_pool
from season import season_months

BLURB = {'korea': '제주·동해·남해', 'jeju': '서귀포 문섬·범섬부터 차귀도·마라도까지',
         'east-sea': '강원 고성·양양부터 울진·울릉도·독도까지', 'south-sea': '부산·거제·통영부터 거문도·완도·홍도까지'}
KOREA = ('korea', 'jeju', 'east-sea', 'south-sea')
STYLE = ('.mbar{display:grid;grid-template-columns:repeat(12,1fr);gap:4px;align-items:end;height:96px}.mbar i{display:block;background:var(--sea);border-radius:4px 4px 0 0;min-height:3px}'
         '.mlab{display:grid;grid-template-columns:repeat(12,1fr);gap:4px;text-align:center;font-size:11px;color:var(--sub)}.sl{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:10px}'
         '.sl li{border:1px solid var(--line);border-radius:12px;padding:12px 14px;background:var(--panel)}.sl a{font-weight:700;color:var(--sea);text-decoration:none}.crumb{font-size:13px;color:var(--sub)}.crumb a{color:var(--sub)}.hubs{line-height:2}')


def beginner(s):
    return '입문' in s['lv'] or '초급' in s['lv']


def month_counts(M):
    return [sum(1 for s in M if m in season_months(s['season'])) for m in range(1, 13)]


def best_months(cnt, en=False):
    mx = max(cnt) if cnt else 0
    if not mx:
        return ''
    thr = round(mx * 0.85)
    on = [cnt[k] >= thr for k in range(12)]
    if all(on):
        return 'year-round' if en else '연중'
    # 연속 구간 (12월→1월 이어짐)
    start = next(k for k in range(12) if not on[k])
    runs, cur = [], None
    for j in range(1, 13):
        k = (start + j) % 12
        if on[k]:
            if cur is None:
                cur = [k, k]
            else:
                cur[1] = k
        elif cur is not None:
            runs.append(cur)
            cur = None
    if cur is not None:
        runs.append(cur)
    runs.sort(key=lambda r: r[0] if r[0] <= r[1] else r[0])
    out = []
    for a, b in runs:
        if en:
            out.append(MON[a] if a == b else '%s–%s' % (MON[a], MON[b]))
        elif a == b:
            out.append('%d월' % (a + 1))
        elif a < b:
            out.append('%d~%d월' % (a + 1, b + 1))
        else:
            out.append('%d월~이듬해 %d월' % (a + 1, b + 1))
    return ', '.join(out)


MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']


def temp_range(M):
    lo, hi = None, None
    for s in M:
        n = [int(x) for x in re.findall(r'(\d+)', s['temp'] or '')]
        if not n:
            continue
        lo = min(n) if lo is None else min(lo, min(n))
        hi = max(n) if hi is None else max(hi, max(n))
    return lo, hi


def sstx(sid):
    X = rj(os.path.join(os.environ.get('DTDO_SPOTX') or os.path.join(ROOT, 'assets', 'spotx'), sid + '.json')) or {}
    return X


def region_order(SP):
    """한국 4곳 먼저, 해외는 포인트 수 많은 순(같으면 표 순서)"""
    kr = [r for r in REGIONS if r[0] in KOREA]
    fx = [r for r in REGIONS if r[0] not in KOREA]
    fx.sort(key=lambda r: -len(members(r[3], SP)))
    return kr + fx


def photo(M, sid):
    ph = (M.get(sid) or {}).get('photos') or []
    return (SITE + re.sub(r'\.webp$', '.jpg', ph[0]['src'])) if ph else None


def short(name):
    return re.sub(r'\s*\([^)]*\)', '', name)


def blurb(slug, mem):
    return BLURB.get(slug) or ', '.join(short(s['name']) for s in mem[:3])


def region_page(r, SP, MED, CSSL, order):
    slug, ko, en, rule = r
    mem = members(rule, SP)
    n = len(mem)
    beg = [s for s in mem if beginner(s)]
    U = SITE + '/dive/' + slug
    T = '%s 다이빙 포인트 %d곳 · 시즌·수온·난이도 비교' % (ko, n)
    D = '%s 다이빙 포인트 %d곳(%s)의 시즌·수심·수온·난이도와 가는 길을 한 페이지에 모았어요. 입문·초급 가능 %d곳.' % (ko, n, blurb(slug, mem), len(beg))
    img = next((photo(MED, s['id']) for s in mem if photo(MED, s['id'])), SITE + '/assets/og.jpg')
    cnt = month_counts(mem)
    mx = max(cnt)
    bm = best_months(cnt)
    lo, hi = temp_range(mem)
    faq = [('%s 다이빙은 몇 월이 좋나요?' % ko, '여기 모은 %d곳 가운데 시즌인 곳이 많은 달은 %s이에요(가장 많을 때 %d곳). 포인트마다 시즌이 달라 목록에서 각각 확인해 주세요.' % (n, bm, mx))]
    faq.append(('%s에 초보자가 갈 만한 곳이 있나요?' % ko, ('네. %s 등은 입문·초급자도 많이 가요.' % ', '.join(s['name'] for s in beg[:6])) if beg else '여기 모은 곳은 대부분 중급 이상에게 맞아요.'))
    if lo is not None:
        faq.append(('%s 수온은 어느 정도인가요?' % ko, '포인트와 계절에 따라 대략 %d~%d℃예요. 슈트 두께는 현지 샵 안내를 따르세요.' % (lo, hi)))
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": T, "description": D, "url": U, "inLanguage": "ko",
          "mainEntity": {"@type": "ItemList", "numberOfItems": n, "itemListElement": [{"@type": "ListItem", "position": k + 1, "url": SITE + '/spot/' + s['id'], "name": s['name']} for k, s in enumerate(mem)]}}
    fl = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    head = ('<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s | Dive the deep ocean</title><meta name="description" content="%s">'
            '<link rel="canonical" href="%s"><link rel="alternate" hreflang="ko" href="%s"><link rel="alternate" hreflang="x-default" href="%s"><link rel="alternate" hreflang="en" href="%s/en/dive/%s">'
            '<meta property="og:type" content="article"><meta property="og:site_name" content="Dive the deep ocean"><meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:url" content="%s"><meta property="og:image" content="%s"><meta name="twitter:card" content="summary_large_image">'
            '<link rel="icon" href="/assets/icon-192.png">%s<link rel="stylesheet" href="%s"><script type="application/ld+json">%s</script><script type="application/ld+json">%s</script><script type="application/ld+json">%s</script><style>%s</style></head>') % (
        esc(T), esc(D), U, U, U, SITE, slug, esc(T), esc(D), U, img, RSS, CSSL, jd(ld),
        crumb_ld([('홈', SITE + '/'), ('지역별 다이빙', SITE + '/dive'), (ko, U)]), jd(fl), STYLE)
    bars = ''.join('<i style="height:%d%%" title="%d"></i>' % (max(3, round(c * 100 / mx)) if mx else 3, c) for c in cnt)
    body = ('<body style="background:var(--bg);color:var(--ink)"><main style="max-width:860px;margin:0 auto;padding:24px 16px 48px;display:flex;flex-direction:column;gap:16px"><a href="/" style="font-weight:700;color:var(--sea);text-decoration:none">Dive the deep ocean</a>'
            '<nav class="crumb" aria-label="breadcrumb"><a href="/">홈</a> › <a href="/dive">지역별 다이빙</a> › %s</nav><h1 style="margin:0;word-break:keep-all">%s</h1>'
            '<p style="margin:0;color:var(--sub);word-break:keep-all">%s 다이빙 포인트 %d곳의 시즌·수심·수온·난이도를 한 페이지에서 비교할 수 있게 모았어요. %s</p>') % (
        esc(ko), esc(T), esc(ko), n, ('입문·초급자도 갈 수 있는 곳은 %d곳이에요.' % len(beg)) if beg else '대부분 중급 이상에게 맞는 곳이에요.')
    body += ('<section class="panel"><h2 style="margin:0 0 4px">월별로 시즌인 포인트 수</h2><p class="small" style="margin:0 0 10px">시즌인 곳이 많은 달: %s (가장 많을 때 %d곳 / 전체 %d곳)</p>'
             '<div class="mbar" role="img" aria-label="%s">%s</div><div class="mlab">%s</div></section>') % (
        bm, mx, n, ', '.join('%d월 %d' % (k + 1, c) for k, c in enumerate(cnt)), bars, ''.join('<span>%d</span>' % (k + 1) for k in range(12)))
    if beg:
        body += '<section class="panel"><h2 style="margin:0 0 6px">입문·초급자에게 맞는 곳</h2><p style="margin:0;line-height:1.9">%s</p></section>' % ' · '.join('<a href="/spot/%s">%s</a>' % (s['id'], esc(s['name'])) for s in beg)
    li = []
    for s in mem:
        X = sstx(s['id'])
        extra = []
        mo = (X.get('sst') or {}).get('months') or []
        if len(mo) == 12 and all(v is not None for v in mo):
            extra.append('월평균 수면 %d~%d°C' % (round(min(mo)), round(max(mo))))
        sp_ = ((X.get('life') or {}).get('species'))
        if sp_:
            extra.append('관찰 기록 생물 %s종' % '{:,}'.format(sp_))
        li.append('<li><a href="/spot/%s">%s</a> <span class="small">· %s</span><br><span class="small">시즌 %s · 수심 %s · 수온 %s · 난이도 %s</span>%s<br><span class="small">가는 길: %s</span></li>' % (
            s['id'], esc(s['name']), esc(s['kind']), esc(s['season']), esc(s['depth']), esc(s['temp']), esc(s['lv']),
            ('<br><span class="small">%s</span>' % ' · '.join(extra)) if extra else '', esc(s['gw'])))
    body += '<section><h2 style="margin:0 0 10px">포인트 %d곳 한눈에</h2><ul class="sl">%s</ul></section>' % (n, ''.join(li))
    lc = collections.Counter()
    for s in mem:
        for l in s['life']:
            lc[l] += 1
    if lc:
        body += '<section class="panel"><h2 style="margin:0 0 6px">자주 만나는 바다 생물</h2><p style="margin:0">%s</p></section>' % ' · '.join('%s (%d)' % (esc(k), v) for k, v in lc.most_common(10))
    body += '<section class="panel"><h2 style="margin:0 0 6px">자주 묻는 것</h2>' + ''.join('<p style="margin:8px 0"><b>%s</b><br>%s</p>' % (esc(q), esc(a)) for q, a in faq) + '</section>'
    body += '<section class="panel"><h2 style="margin:0 0 6px">다른 지역 다이빙 안내</h2><p class="hubs" style="margin:0">%s</p></section>' % ' · '.join('<a href="/dive/%s">%s</a>' % (o[0], esc(o[1])) for o in order if o[0] != slug)
    body += '<a class="btn btn-pri" href="/#map" style="align-self:flex-start">앱에서 지도·후기·리조트 보기</a><p class="small">일반적으로 알려진 정보예요. 실제 상황은 현지 브리핑을 따르세요.</p></main></body></html>'
    return head + body


def index_page(SP, CSSL, order):
    T = '지역·나라별 다이빙 포인트 안내'
    D = '제주·동해·남해 등 국내 바다와 필리핀·인도네시아·일본·대만·태국 등 나라별 다이빙 포인트를 시즌·수온·난이도로 비교해요.'
    U = SITE + '/dive'
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": T, "description": D, "url": U, "inLanguage": "ko"}
    head = ('<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s | Dive the deep ocean</title><meta name="description" content="%s">'
            '<link rel="canonical" href="%s"><link rel="alternate" hreflang="ko" href="%s"><link rel="alternate" hreflang="en" href="%s/en/dive"><link rel="alternate" hreflang="x-default" href="%s">'
            '<meta property="og:type" content="article"><meta property="og:site_name" content="Dive the deep ocean"><meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:url" content="%s"><meta property="og:image" content="%s/assets/og.jpg"><meta name="twitter:card" content="summary_large_image">'
            '<link rel="icon" href="/assets/icon-192.png">%s<link rel="stylesheet" href="%s"><script type="application/ld+json">%s</script><script type="application/ld+json">%s</script><style>%s</style></head>') % (
        esc(T), esc(D), U, U, SITE, U, esc(T), esc(D), U, SITE, RSS, CSSL, jd(ld), crumb_ld([('홈', SITE + '/'), ('지역별 다이빙', U)]), STYLE)

    def li(r):
        mem = members(r[3], SP)
        return '<li><a href="/dive/%s">%s</a> <span class="small">· %d곳</span><br><span class="small">%s</span></li>' % (r[0], esc(r[1]), len(mem), esc(blurb(r[0], mem)))
    body = ('<body style="background:var(--bg);color:var(--ink)"><main style="max-width:860px;margin:0 auto;padding:24px 16px 48px;display:flex;flex-direction:column;gap:16px"><a href="/" style="font-weight:700;color:var(--sea);text-decoration:none">Dive the deep ocean</a>'
            '<h1 style="margin:0;word-break:keep-all">%s</h1><p style="margin:0;color:var(--sub);word-break:keep-all">%s</p>') % (esc(T), esc(D))
    body += '<section class="panel"><h2 style="margin:0 0 8px">국내 바다</h2><ul class="sl">%s</ul></section>' % ''.join(li(r) for r in order if r[0] in KOREA)
    body += '<section class="panel"><h2 style="margin:0 0 8px">해외 나라별</h2><ul class="sl">%s</ul></section>' % ''.join(li(r) for r in order if r[0] not in KOREA)
    body += '<p class="small"><a href="/spot">전체 포인트 목록</a> · <a href="/pools">국내 잠수풀</a> · <a href="/logbook">무료 다이브 로그북</a></p></main></body></html>'
    return head + body


def main():
    SP = spots()
    MED = rj(os.path.join(ROOT, 'assets', 'media', 'media.json'), {})
    CSSL = css_href()
    order = region_order(SP)
    for r in REGIONS:
        wr('dive/%s.html' % r[0], region_page(r, SP, MED, CSSL, order))
    wr('dive/index.html', index_page(SP, CSSL, order))
    print('dive pages', len(REGIONS) + 1)


if __name__ == '__main__':
    main()
