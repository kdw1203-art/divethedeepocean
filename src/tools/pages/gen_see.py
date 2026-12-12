"""생물별 보러 가기 좋은 곳 /see/<학명>.html, /see/index.html"""
import os, re, json
from common import *
import gen_dive as G

IUCN = {'CR': '위급(CR)', 'EN': '위기(EN)', 'VU': '취약(VU)', 'NT': '준위협(NT)', 'LC': '관심대상(LC)', 'DD': '정보부족(DD)', 'EW': '야생절멸(EW)', 'EX': '절멸(EX)'}


def obj(name):
    """을/를: 마지막 글자에 받침이 있으면 '을'"""
    c = name[-1] if name else ''
    if '가' <= c <= '힣':
        return '을' if (ord(c) - 0xAC00) % 28 else '를'
    return '를'


def slug(sci):
    return re.sub(r'[^a-z0-9]+', '-', sci.lower()).strip('-')


def credit(att):
    a = re.sub(r',\s*(some|no) rights reserved.*$', '', att or '')
    a = re.sub(r'^\(c\)\s*', '', a)
    return a


def species_list():
    return rj(os.path.join(SRC, 'data', 'see_species.json'), [])


def spots_for(iid, SP):
    rows = []
    for s in SP:
        X = G.sstx(s['id'])
        L = X.get('life') or {}
        t = next((x for x in (L.get('top') or []) if x['id'] == iid), None)
        if not t:
            continue
        bm = []
        for m in range(1, 13):
            v = [n for i, n in (L.get('bym') or {}).get(str(m)) or [] if i == iid]
            if v:
                bm.append((m, v[0]))
        best = sorted(m for m, n in sorted(bm, key=lambda x: -x[1])[:3])
        rows.append((t['n'], s, best))
    rows.sort(key=lambda r: (-r[0], r[1]['id']))
    return rows[:20]


def page(sci, SP, CSSL):
    ix = rj(os.path.join(ROOT, 'assets', 'dex', 'index.json'), [])
    r = next(x for x in ix if x[1] == sci)
    d = rj(os.path.join(ROOT, 'assets', 'dex', '%d.json' % r[0]))
    name = d['ko'] or d['en'] or sci
    rows = spots_for(d['id'], SP)
    n = len(rows)
    sl = slug(sci)
    U = SITE + '/see/' + sl
    T = '%s 보러 가기 좋은 곳과 시기 · 다이빙 포인트 %d곳' % (name, n)
    kr = [s['name'] for _, s, _ in rows if s['country'] == '대한민국']
    D = '%s(%s)%s 다이버들이 많이 기록한 포인트 %d곳과 포인트별로 기록이 많은 달을 정리했어요.%s' % (name, sci, obj(name), n, (' 한국에서는 %s.' % ', '.join(kr[:3])) if kr else '')
    ph = (d.get('ph') or [[None]])[0]
    img = ph[0] if ph and ph[0] else SITE + '/assets/og.jpg'
    head = ('<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s | Dive the deep ocean</title><meta name="description" content="%s"><link rel="canonical" href="%s">'
            '<meta property="og:type" content="article"><meta property="og:site_name" content="Dive the deep ocean"><meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:url" content="%s"><meta property="og:image" content="%s"><meta name="twitter:card" content="summary_large_image">'
            '<link rel="icon" href="/assets/icon-192.png">%s<link rel="stylesheet" href="%s"><script type="application/ld+json">%s</script><style>%s</style></head>') % (
        esc(T), esc(D), U, esc(T), esc(D), U, img, RSS, CSSL, crumb_ld([('홈', SITE + '/'), ('보러 가기 좋은 곳', SITE + '/see'), (name, U)]), G.STYLE)
    facts = []
    if d.get('depth'):
        facts.append('주로 기록된 수심 %d~%dm' % (d['depth'][0], d['depth'][1]))
    if d.get('sst'):
        facts.append('수온 %d~%d°C' % (d['sst'][0], d['sst'][1]))
    if d.get('iu') in IUCN:
        facts.append('IUCN ' + IUCN[d['iu']])
    body = ('<body style="background:var(--bg);color:var(--ink)"><main style="max-width:860px;margin:0 auto;padding:24px 16px 48px;display:flex;flex-direction:column;gap:16px"><a href="/" style="font-weight:700;color:var(--sea);text-decoration:none">Dive the deep ocean</a>'
            '<nav class="crumb"><a href="/">홈</a> › <a href="/see">보러 가기 좋은 곳</a> › %s</nav><h1 style="margin:0;word-break:keep-all">%s</h1>') % (esc(name), esc(T))
    if ph and ph[0]:
        body += '<img src="%s" alt="%s" style="width:100%%;max-height:420px;object-fit:cover;border-radius:14px"><p class="small" style="margin:-8px 0 0">© %s · %s</p>' % (ph[0], esc(name), esc(credit(ph[3])), esc(ph[2]))
    body += ('<p style="margin:0;line-height:1.7">%s%s 볼 수 있는 곳을 다이버 관찰 기록(iNaturalist 연구등급)이 많은 순서예요. 기록이 많다는 건 그만큼 자주 보였고 찾는 사람도 많았다는 뜻이라, 실제로 만날 확률과 꼭 같지는 않아요. %s.</p>') % (
        esc(name), obj(name), ' · '.join(facts))
    tr = ''.join('<tr><td style="padding:6px 4px"><a href="/spot/%s">%s</a><br><span class="small">%s</span></td><td style="padding:6px 4px;text-align:right">%s건</td><td style="padding:6px 4px">%s</td></tr>' % (
        s['id'], esc(s['name']), esc(s['country']), '{:,}'.format(c), ', '.join('%d월' % m for m in best) if best else '<span class="small">달별 기록 적음</span>') for c, s, best in rows)
    body += ('<section class="panel"><h2 style="margin:0 0 8px">많이 기록된 다이빙 포인트</h2><div style="overflow-x:auto"><table style="width:100%%;border-collapse:collapse;font-size:14px"><tr><th style="text-align:left;padding:4px">포인트</th><th style="text-align:right;padding:4px">기록</th><th style="text-align:left;padding:4px">기록이 많은 달</th></tr>%s</table></div></section>') % tr
    m = d.get('m') or []
    if m and max(m):
        mx = max(m)
        best = sorted(sorted(range(12), key=lambda k: -m[k])[:3])
        body += ('<section class="panel"><h2 style="margin:0 0 4px">세계 기록으로 본 많은 달</h2><p class="small" style="margin:0 0 10px">%s에 기록이 가장 많아요. 지역마다 시기가 다르니 아래 포인트별 달도 함께 보세요.</p><div class="mbar">%s</div><div class="mlab">%s</div></section>') % (
            ', '.join('%d월' % (k + 1) for k in best), ''.join('<i style="height:%d%%"></i>' % max(3, round(v * 100 / mx)) for v in m), ''.join('<span>%d</span>' % (k + 1) for k in range(12)))
    body += ('<section class="panel"><h2 style="margin:0 0 6px">더 알아보기</h2><p style="margin:0;line-height:2"><a href="/life/%s">%s 도감 (사진·분류·수심)</a> · <a href="/see">다른 생물 보러 가기</a></p>'
             '<p class="small" style="margin:8px 0 0">자료: <a href="https://www.inaturalist.org/taxa/%d" rel="nofollow">iNaturalist</a> 연구등급 관찰 기록. 바다 상황과 현지 규정은 출발 전에 현지 업체에 확인하세요.</p></section></main></body></html>') % (sl, esc(name), d['id'])
    return head + body, name, n


def index_page(items, CSSL):
    T = '바다 생물 보러 가기 좋은 곳과 시기 · %d종' % len(items)
    D = '고래상어·만타·혹등고래·바다거북부터 피그미해마까지, 다이버들이 많이 기록한 포인트와 달을 생물별로 정리했어요.'
    U = SITE + '/see'
    head = ('<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s | Dive the deep ocean</title><meta name="description" content="%s"><link rel="canonical" href="%s">'
            '<meta property="og:type" content="article"><meta property="og:site_name" content="Dive the deep ocean"><meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:url" content="%s"><meta property="og:image" content="%s/assets/og.jpg"><meta name="twitter:card" content="summary_large_image">'
            '<link rel="icon" href="/assets/icon-192.png">%s<link rel="stylesheet" href="%s"><script type="application/ld+json">%s</script><style>%s</style></head>') % (
        esc(T), esc(D), U, esc(T), esc(D), U, SITE, RSS, CSSL, crumb_ld([('홈', SITE + '/'), ('보러 가기 좋은 곳', U)]), G.STYLE)
    items = sorted(items, key=lambda x: -x[2])
    body = ('<body style="background:var(--bg);color:var(--ink)"><main style="max-width:860px;margin:0 auto;padding:24px 16px 48px;display:flex;flex-direction:column;gap:16px"><a href="/" style="font-weight:700;color:var(--sea);text-decoration:none">Dive the deep ocean</a>'
            '<nav class="crumb"><a href="/">홈</a> › 보러 가기 좋은 곳</nav><h1 style="margin:0">%s</h1><p style="margin:0;color:var(--sub)">%s</p>') % (esc(T), esc(D))
    body += '<section class="panel"><ul style="margin:0;padding-left:18px;line-height:2;columns:2 240px">%s</ul></section><p class="small">더 많은 생물은 <a href="/life">해양생물 도감</a>에서 찾아보세요.</p></main></body></html>' % ''.join(
        '<li><a href="/see/%s">%s</a> <span class="small">· 포인트 %d곳</span></li>' % (sl, esc(nm), n) for sl, nm, n in items)
    return head + body


def main():
    SP = spots()
    CSSL = css_href()
    items = []
    for sci in species_list():
        html, name, n = page(sci, SP, CSSL)
        wr('see/%s.html' % slug(sci), html)
        items.append((slug(sci), name, n))
    wr('see/index.html', index_page(items, CSSL))
    print('see pages', len(items) + 1)


if __name__ == '__main__':
    main()
