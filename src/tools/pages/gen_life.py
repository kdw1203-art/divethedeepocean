"""해양생물 도감 페이지 /life/<학명>.html, /life/g/<그룹>.html, /life/index.html (assets/dex 자료로 만듦)"""
import os, re, json
from common import *
import gen_dive as G

LRG = {'anilao': '필리핀 아닐라오', 'cebu': '필리핀 세부', 'bohol': '필리핀 보홀', 'raja': '인도네시아 라자암팟', 'bali': '인도네시아 발리', 'komodo': '인도네시아 코모도',
       'okinawa': '일본 오키나와', 'jeju': '제주', 'korea_e': '동해', 'redsea': '홍해', 'maldives': '몰디브', 'similan': '태국 시밀란', 'sipadan': '말레이시아 시파단',
       'gbr': '호주 그레이트배리어리프', 'saipan': '사이판', 'palau': '팔라우', 'hawaii': '하와이'}
IU = {'LC': '관심대상(LC)', 'NT': '준위협(NT)', 'VU': '취약(VU)', 'EN': '위기(EN)', 'CR': '위급(CR)', 'DD': '정보부족(DD)'}
GNAME = {'fish': '물고기', 'shark': '상어·가오리', 'turtle': '바다거북', 'whale': '해양 포유류', 'ceph': '문어·오징어', 'nudi': '갯민숭달팽이', 'crust': '새우·게',
         'echi': '불가사리·성게', 'coral': '산호·말미잘', 'jelly': '해파리', 'other': '그 밖의 생물'}
GORDER = ['fish', 'shark', 'turtle', 'whale', 'ceph', 'nudi', 'crust', 'echi', 'coral', 'jelly', 'other']


def slug(sci):
    return re.sub(r'[^a-z0-9]+', '-', sci.lower()).strip('-')


def credit(att):
    a = re.sub(r'\s*,\s*(some|no) rights reserved.*$', '', att or '', flags=re.S)
    return re.sub(r'^\(c\)\s*', '', a).strip()


def page(d, SPN, SEE, CSSL):
    sci = d['sci']
    sl = slug(sci)
    nm = d['ko'] or d['en'] or sci
    g = d['g']
    gk = d.get('gk') or GNAME[g]
    tax = d.get('tax') or {}
    fam = (tax.get('fam') or ['', ''])[1]
    ph = d.get('ph') or []
    U = SITE + '/life/' + sl
    bits = []
    if d.get('depth'):
        bits.append('주로 수심 %d~%dm' % (d['depth'][0], d['depth'][1]))
    if d.get('sst'):
        bits.append('수온 %d~%d°C에서 기록' % (d['sst'][0], d['sst'][1]))
    if d.get('kr'):
        bits.append('한국 바다 관찰 기록 있음')
    bits.append('사진 %d장' % len(ph))
    who = '%s(%s)' % (nm, ', '.join([x for x in ((d['en'] if d['en'] != nm else ''), sci) if x]))
    D = '%s · %s%s · %s' % (who, (fam + ' ') if fam else '', gk, ' · '.join(bits))
    T = ('%s (%s) · 사진·사는 수심·볼 수 있는 바다' % (nm, sci)) if nm != sci else ('%s · 사진·사는 수심·볼 수 있는 바다' % sci)
    alt = [x for x in [d['ko'], d['en']] + list(d.get('alt') or []) if x]
    same = ['https://www.inaturalist.org/taxa/%d' % d['id']]
    if (d.get('worms') or {}).get('id'):
        same.append('https://www.marinespecies.org/aphia.php?p=taxdetails&id=%d' % d['worms']['id'])
    for k in ('wk', 'we'):
        if d.get(k):
            same.append(d[k])
    ld = {"@context": "https://schema.org", "@type": "Taxon", "name": sci, "taxonRank": "species", "url": U}
    ld['alternateName'] = alt
    ld['sameAs'] = same
    if ph:
        ld['image'] = [q[0] for q in ph[:3]]
    if tax.get('fam') and tax['fam'][0]:
        ld['parentTaxon'] = {"@type": "Taxon", "name": tax['fam'][0], "taxonRank": "family"}
    head = ('<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s | Dive the deep ocean</title><meta name="description" content="%s"><link rel="canonical" href="%s">'
            '<meta property="og:type" content="article"><meta property="og:site_name" content="Dive the deep ocean"><meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:url" content="%s"><meta property="og:image" content="%s"><meta name="twitter:card" content="summary_large_image">'
            '<link rel="icon" href="/assets/icon-192.png">%s<link rel="stylesheet" href="%s"><script type="application/ld+json">%s</script><script type="application/ld+json">%s</script><style>%s</style></head>') % (
        esc(T), esc(D), U, esc(T), esc(D), U, esc(ph[0][0]) if ph else SITE + '/assets/og.jpg', RSS, CSSL, jd(ld),
        crumb_ld([('홈', SITE + '/'), ('해양생물 도감', SITE + '/life'), (GNAME[g], SITE + '/life/g/' + g), (nm, U)]), G.STYLE)
    body = ('<body style="background:var(--bg);color:var(--ink)"><main style="max-width:860px;margin:0 auto;padding:24px 16px 48px;display:flex;flex-direction:column;gap:16px"><a href="/" style="font-weight:700;color:var(--sea);text-decoration:none">Dive the deep ocean</a>'
            '<nav class="crumb" aria-label="breadcrumb"><a href="/">홈</a> › <a href="/life">해양생물 도감</a> › <a href="/life/g/%s">%s</a> › %s</nav>'
            '<div><h1 style="margin:0;word-break:keep-all">%s</h1><p style="margin:4px 0 0;color:var(--sub)"><i>%s</i>%s · %s</p></div>') % (
        g, esc(GNAME[g]), esc(nm), esc(nm), esc(sci), (' · ' + esc(d['en'])) if d['en'] and d['en'] != nm else '', esc(gk))
    if ph:
        figs = ''
        for k, q in enumerate(ph[:4]):
            cap = '© %s · %s' % (esc(credit(q[3])), esc(q[2]))
            if len(q) > 4 and q[4]:
                cap = '<a href="https://www.inaturalist.org/observations/%d" rel="nofollow">%s</a>' % (q[4], cap)
            figs += ('<figure style="margin:0"><img src="%s" alt="%s 사진 %d" loading="%s" decoding="async" style="width:100%%;aspect-ratio:4/3;object-fit:cover;border-radius:12px;background:var(--line)">'
                     '<figcaption class="small" style="margin-top:4px">%s</figcaption></figure>') % (esc(q[0]), esc(nm), k + 1, 'eager' if k == 0 else 'lazy', cap)
        body += '<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:12px">%s</div>' % figs
    if d.get('ab'):
        body += '<p style="margin:0;line-height:1.7">%s</p>' % esc(d['ab'])
    dl = ''
    tx = []
    for k in ('cls', 'ord', 'fam'):
        if tax.get(k) and tax[k][0]:
            tx.append(('%s <span class="small">%s</span>' % (esc(tax[k][1]), esc(tax[k][0]))) if tax[k][1] else esc(tax[k][0]))
    if tx:
        dl += '<dt style="color:var(--sub)">분류</dt><dd style="margin:0">%s</dd>' % ' › '.join(tx)
    env = ((d.get('worms') or {}).get('env')) or [0, 0, 0]
    envs = ' · '.join(x for x, f in (('바다', env[0]), ('기수역(강어귀)', env[1]), ('민물', env[2] if len(env) > 2 else 0)) if f)
    if envs:
        dl += '<dt style="color:var(--sub)">사는 곳</dt><dd style="margin:0">%s</dd>' % envs
    if d.get('depth'):
        a, b, n = d['depth']
        dl += '<dt style="color:var(--sub)">주로 기록된 수심</dt><dd style="margin:0">%s~%dm <span class="small">OBIS 기록 %s건 중 80%%</span></dd>' % ('수면' if (a == 0 and b <= 10) else '%d' % a, b, '{:,}'.format(n))
    if d.get('sst'):
        dl += '<dt style="color:var(--sub)">주로 기록된 수온</dt><dd style="margin:0">%d~%d°C <span class="small">수면 기준</span></dd>' % (d['sst'][0], d['sst'][1])
    if d.get('iu') in IU:
        dl += '<dt style="color:var(--sub)">보전 등급</dt><dd style="margin:0">IUCN 적색목록 %s</dd>' % IU[d['iu']]
    if d.get('kr'):
        dl += '<dt style="color:var(--sub)">한국 바다</dt><dd style="margin:0">관찰 기록 있음</dd>'
    if d.get('alt'):
        dl += '<dt style="color:var(--sub)">다른 이름</dt><dd style="margin:0">%s</dd>' % esc(', '.join(d['alt']))
    auth = (d.get('worms') or {}).get('auth')
    valid = (d.get('worms') or {}).get('valid')
    dl += '<dt style="color:var(--sub)">학명</dt><dd style="margin:0"><i>%s</i>%s%s</dd>' % (esc(sci), (' ' + esc(auth)) if auth is not None else '', ('<br><span class="small">WoRMS 기준 유효 학명: <i>%s</i></span>' % esc(valid)) if valid else '')
    body += '<section class="panel"><h2 style="margin:0 0 8px">기본 정보</h2><dl style="display:grid;grid-template-columns:auto 1fr;gap:6px 14px;margin:0;line-height:1.5">%s</dl></section>' % dl
    reg = [r for r in (d.get('r') or []) if r in LRG]
    sp = [s for s in (d.get('spots') or []) if s[0] in SPN][:10]
    if reg or sp or sl in SEE:
        w = '<section class="panel"><h2 style="margin:0 0 8px">어디서 볼 수 있나요</h2>'
        if reg:
            w += '<p style="margin:0 0 8px;line-height:1.8">%s</p>' % ' · '.join(esc(LRG[r]) for r in reg)
        if sp:
            w += '<p class="small" style="margin:0 0 4px">관찰 기록이 많은 다이빙 포인트</p><p style="margin:0;line-height:2">%s</p>' % ' · '.join('<a href="/spot/%s">%s</a>' % (s[0], esc(SPN[s[0]])) for s in sp)
        if sl in SEE:
            w += '<p style="margin:8px 0 0"><a href="/see/%s">%s 보러 가기 좋은 곳과 시기 →</a></p>' % (sl, esc(nm))
        body += w + '</section>'
    m = d.get('m') or []
    if m and max(m):
        mx = max(m)
        best = sorted(sorted(range(12), key=lambda k: -m[k])[:3])
        body += ('<section class="panel"><h2 style="margin:0 0 4px">관찰 기록이 많은 달</h2><p class="small" style="margin:0 0 10px">%s (iNaturalist 관찰 기록 기준)</p><div class="mbar">%s</div><div class="mlab">%s</div></section>') % (
            ', '.join('%d월' % (k + 1) for k in best), ''.join('<i style="height:%d%%" title="%d월 %s건"></i>' % (max(3, round(v * 100 / mx)), k + 1, '{:,}'.format(v)) for k, v in enumerate(m)),
            ''.join('<span>%d</span>' % (k + 1) for k in range(12)))
    src = '<a href="https://www.inaturalist.org/taxa/%d" rel="nofollow">iNaturalist</a>' % d['id']
    if (d.get('worms') or {}).get('id'):
        src += ' · <a href="https://www.marinespecies.org/aphia.php?p=taxdetails&amp;id=%d" rel="nofollow">WoRMS</a>' % d['worms']['id']
    if d.get('depth') or d.get('sst'):
        src += ' · <a href="https://obis.org/taxon/%s" rel="nofollow">OBIS</a>' % esc(sci.replace(' ', '%20'))
    if d.get('wk') or d.get('we'):
        src += ' · <a href="%s" rel="nofollow">위키백과</a>' % esc(d.get('wk') or d.get('we'))
    body += ('<section class="panel"><h2 style="margin:0 0 6px">자료 출처</h2><p class="small" style="margin:0;line-height:1.7">%s<br>사진은 iNaturalist에서 여러 사람이 이름을 확인한 연구등급 관찰 가운데 CC BY · CC BY-SA · CC0 사진만 골랐어요. 수심·수온은 OBIS에 모인 조사·관찰 기록의 분포라 실제 다이빙에서 만나는 깊이와 다를 수 있어요.</p></section>'
             '<a class="btn btn-pri" href="/#life" style="align-self:flex-start">앱에서 도감 열기</a></main></body></html>') % src
    return head + body


def main():
    SPN = {s['id']: s['name'] for s in spots()}
    SEE = {slug(x) for x in rj(os.path.join(SRC, 'data', 'see_species.json'), [])}
    CSSL = css_href()
    ix = rj(os.path.join(ROOT, 'assets', 'dex', 'index.json'), [])
    n = 0
    only = os.environ.get('LIFE_ONLY')
    for r in ix:
        if only and slug(r[1]) not in only.split(','):
            continue
        d = rj(os.path.join(ROOT, 'assets', 'dex', '%d.json' % r[0]))
        wr('life/%s.html' % slug(d['sci']), page(d, SPN, SEE, CSSL))
        n += 1
    print('life pages', n)



def group_page(g, rows, CSSL):
    nm = GNAME[g]
    n = len(rows)
    k = sum(1 for r in rows if r[8] == 'k')
    U = SITE + '/life/g/' + g
    T = '%s %d종 · 사진으로 보는 해양생물 도감' % (nm, n)
    D = '다이버가 바다에서 만나는 %s %d종의 사진과 주로 기록된 수심·수온, 볼 수 있는 바다를 모았어요. 한국 바다 관찰 기록이 있는 종 %d종.' % (nm, n, k)
    head = ('<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s | Dive the deep ocean</title><meta name="description" content="%s"><link rel="canonical" href="%s">'
            '<meta property="og:type" content="article"><meta property="og:site_name" content="Dive the deep ocean"><meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:url" content="%s"><meta property="og:image" content="%s/assets/og.jpg"><meta name="twitter:card" content="summary_large_image">'
            '<link rel="icon" href="/assets/icon-192.png">%s<link rel="stylesheet" href="%s"><script type="application/ld+json">%s</script><style>%s</style></head>') % (
        esc(T), esc(D), U, esc(T), esc(D), U, SITE, RSS, CSSL, crumb_ld([('홈', SITE + '/'), ('해양생물 도감', SITE + '/life'), (nm, U)]), G.STYLE)

    def name(r):
        return r[2] or r[3] or r[1]
    obs = {r[0]: ((rj(os.path.join(ROOT, 'assets', 'dex', '%d.json' % r[0])) or {}).get('obs') or 0) for r in rows}
    items = sorted(rows, key=lambda r: (0 if re.match('[가-힣]', name(r)) else 1, name(r), -obs[r[0]]))
    li = ''.join('<li><a href="/life/%s">%s</a> <span class="small"><i>%s</i>%s</span></li>' % (slug(r[1]), esc(name(r)), esc(r[1]), ' · 한국' if r[8] == 'k' else '') for r in items)
    body = ('<body style="background:var(--bg);color:var(--ink)"><main style="max-width:860px;margin:0 auto;padding:24px 16px 48px;display:flex;flex-direction:column;gap:16px"><a href="/" style="font-weight:700;color:var(--sea);text-decoration:none">Dive the deep ocean</a>'
            '<nav class="crumb"><a href="/">홈</a> › <a href="/life">해양생물 도감</a> › %s</nav><h1 style="margin:0">%s</h1><p style="margin:0;color:var(--sub)">%s</p>') % (esc(nm), esc(T), esc(D))
    body += '<section class="panel"><ul style="margin:0;padding-left:18px;line-height:1.9;columns:2 260px">%s</ul></section>' % li
    body += '<section class="panel"><h2 style="margin:0 0 6px">다른 무리</h2><p style="margin:0;line-height:2">%s</p></section></main></body></html>' % ' · '.join('<a href="/life/g/%s">%s</a>' % (x, GNAME[x]) for x in GORDER if x != g)
    return head + body


def index_page(ix, CSSL):
    n = len(ix)
    k = sum(1 for r in ix if r[8] == 'k')
    U = SITE + '/life'
    T = '해양생물 사진 도감 {:,}종 · 다이버가 바다에서 만나는 생물'.format(n)
    D = '물고기·상어·거북·갯민숭달팽이·산호까지 {:,}종을 실제 관찰 사진과 함께 정리했어요. 주로 기록된 수심·수온, 볼 수 있는 바다, 한국 바다 관찰 여부({:,}종)를 확인하세요.'.format(n, k)
    head = ('<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s | Dive the deep ocean</title><meta name="description" content="%s"><link rel="canonical" href="%s">'
            '<meta property="og:type" content="article"><meta property="og:site_name" content="Dive the deep ocean"><meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:url" content="%s"><meta property="og:image" content="%s/assets/og.jpg"><meta name="twitter:card" content="summary_large_image">'
            '<link rel="icon" href="/assets/icon-192.png">%s<link rel="stylesheet" href="%s"><script type="application/ld+json">%s</script><style>%s</style></head>') % (
        esc(T), esc(D), U, esc(T), esc(D), U, SITE, RSS, CSSL, crumb_ld([('홈', SITE + '/'), ('해양생물 도감', U)]), G.STYLE)
    cnt = {g: sum(1 for r in ix if r[4] == g) for g in GORDER}
    body = ('<body style="background:var(--bg);color:var(--ink)"><main style="max-width:860px;margin:0 auto;padding:24px 16px 48px;display:flex;flex-direction:column;gap:16px"><a href="/" style="font-weight:700;color:var(--sea);text-decoration:none">Dive the deep ocean</a>'
            '<nav class="crumb"><a href="/">홈</a> › 해양생물 도감</nav><h1 style="margin:0">%s</h1><p style="margin:0;color:var(--sub);line-height:1.6">%s</p>') % (esc(T), esc(D))
    body += '<section class="panel"><h2 style="margin:0 0 6px">무리별로 보기</h2><ul style="margin:0;padding-left:18px;line-height:2">%s</ul></section>' % ''.join(
        '<li><a href="/life/g/%s">%s</a> <span class="small">{:,}종</span></li>'.format(cnt[g]) % (g, GNAME[g]) for g in GORDER)
    kr = []
    for r in ix:
        if r[8] == 'k' and r[2]:
            d = rj(os.path.join(ROOT, 'assets', 'dex', '%d.json' % r[0])) or {}
            kr.append((d.get('obs') or 0, r))
    kr.sort(key=lambda x: -x[0])
    body += '<section class="panel"><h2 style="margin:0 0 6px">한국 바다에서 많이 기록된 생물</h2><p style="margin:0;line-height:2">%s</p></section>' % ' · '.join(
        '<a href="/life/%s">%s</a>' % (slug(r[1]), esc(r[2])) for _, r in kr[:60])
    body += ('<section class="panel"><h2 style="margin:0 0 6px">이렇게 모았어요</h2><p class="small" style="margin:0;line-height:1.7">사진: iNaturalist 연구등급 관찰(여러 사람이 이름을 확인한 기록) 가운데 CC BY · CC BY-SA · CC0 사진. 분류와 사는 곳: WoRMS(세계 해양생물 목록). 수심·수온: OBIS 조사·관찰 기록. 보전 등급: IUCN 적색목록. 한국어 이름: iNaturalist와 위키데이터(한국어 위키백과)에 등록된 이름만 쓰고 지어내지 않았어요.</p></section>'
             '<a class="btn btn-pri" href="/#life" style="align-self:flex-start">앱에서 도감 열기</a></main></body></html>')
    return head + body


def main_all():
    if not os.environ.get('LIFE_SKIP_SPECIES'):
        main()
    CSSL = css_href()
    ix = rj(os.path.join(ROOT, 'assets', 'dex', 'index.json'), [])
    for g in GORDER:
        wr('life/g/%s.html' % g, group_page(g, [r for r in ix if r[4] == g], CSSL))
    wr('life/index.html', index_page(ix, CSSL))
    print('life group pages', len(GORDER), '+ index')


if __name__ == '__main__':
    main_all()
