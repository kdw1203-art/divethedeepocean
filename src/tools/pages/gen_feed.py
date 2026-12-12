"""사이트맵(sitemap.xml)과 RSS(rss.xml)

lastmod는 페이지 내용이 바뀐 것만 새 시각으로 바꾸고, 그대로인 페이지는 이전 사이트맵 값을 그대로 둡니다.
(build_pages.py가 생성 전후 파일 내용을 비교해 CHANGED 목록을 넘겨 줌)
"""
import os, re, glob, html as H, datetime
from common import *

KST = datetime.timezone(datetime.timedelta(hours=9))


def _files(pat):
    return sorted(glob.glob(os.path.join(OUT, pat)))


def _rel(p):
    return os.path.relpath(p, OUT)[:-5]


def url_list():
    """(경로, 다른 언어 쌍 여부) — 원래 사이트맵 순서 그대로"""
    out = [('', None), ('logbook', None), ('pools', None)]
    for p in _files('dive/*.html'):
        r = _rel(p)
        ko = 'dive' if r == 'dive/index' else r
        out.append((ko, (ko, 'en/' + ko)))
    for p in _files('en/dive/*.html'):
        r = _rel(p)
        en = 'en/dive' if r == 'en/dive/index' else r
        out.append((en, (en[3:], en)))
    out.append(('spot', ('spot', 'en/spot')))
    out.append(('en/spot', ('spot', 'en/spot')))
    ens = {_rel(p) for p in _files('en/spot/*.html')}
    for p in _files('spot/*.html'):
        r = _rel(p)
        if r == 'spot/index':
            continue
        out.append((r, (r, 'en/' + r) if ('en/' + r) in ens else None))
    for p in _files('en/spot/*.html'):
        r = _rel(p)
        if r == 'en/spot/index':
            continue
        out.append((r, (r[3:], r)))
    for p in _files('guide/*.html'):
        out.append((_rel(p), None))
    out.append(('life', None))
    for p in _files('life/g/*.html'):
        out.append((_rel(p), None))
    for p in _files('life/*.html'):
        r = _rel(p)
        if r != 'life/index':
            out.append((r, None))
    for p in _files('see/*.html'):
        r = _rel(p)
        out.append(('see' if r == 'see/index' else r, None))
    return out


def file_of(u):
    if u == '':
        return 'index.html'
    if u in ('dive', 'spot', 'see', 'life', 'en/dive', 'en/spot'):
        return u + '/index.html'
    return u + '.html'


def old_lastmod():
    t = rd(os.path.join(OUT, 'sitemap.xml')) if os.path.exists(os.path.join(OUT, 'sitemap.xml')) else ''
    return {m.group(1).replace(SITE, '').lstrip('/'): m.group(2) for m in re.finditer(r'<url><loc>([^<]*)</loc><lastmod>([^<]*)</lastmod>', t)}


def meta(u):
    p = os.path.join(OUT, file_of(u))
    try:
        s = rd(p)
    except FileNotFoundError:
        return None, None
    t = re.search(r'<title>(.*?)(?: \| Dive the deep ocean)?</title>', s)
    d = re.search(r'<meta name="description" content="([^"]*)"', s)
    return (H.unescape(t.group(1)) if t else ''), (H.unescape(d.group(1)) if d else '')


def to_dt(lm):
    if 'T' in lm:
        return datetime.datetime.strptime(lm, '%Y-%m-%dT%H:%M+09:00').replace(tzinfo=KST)
    return datetime.datetime.strptime(lm, '%Y-%m-%d').replace(tzinfo=KST)


def main(changed=None, now=None):
    now = now or datetime.datetime.now(KST)
    stamp = now.strftime('%Y-%m-%dT%H:%M+09:00')
    old = old_lastmod()
    changed = set(changed or [])
    urls = url_list()
    ent = []
    for u, alt in urls:
        f = file_of(u)
        lm = stamp if (f in changed or u not in old) else old[u]
        x = '<url><loc>%s/%s</loc><lastmod>%s</lastmod>' % (SITE, u, lm)
        if alt:
            x += '<xhtml:link rel="alternate" hreflang="ko" href="%s/%s"/><xhtml:link rel="alternate" hreflang="en" href="%s/%s"/>' % (SITE, alt[0], SITE, alt[1])
        ent.append(x + '</url>')
        urls_lm = None
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">' + ''.join(ent) + '</urlset>\n'
    wr('sitemap.xml', sm)
    # RSS: 한국어 안내 페이지(지역·포인트·생물별·글) 가운데 최근에 바뀐 60개
    lms = {}
    for e in ent:
        m = re.search(r'<loc>([^<]*)</loc><lastmod>([^<]*)</lastmod>', e)
        lms[m.group(1).replace(SITE, '').lstrip('/')] = m.group(2)
    cand = [u for u, _ in urls if u and not u.startswith('en/') and not u.startswith('life')]
    cand = sorted(cand, key=lambda u: to_dt(lms[u]), reverse=True)[:60]
    items = ''
    for u in cand:
        t, d = meta(u)
        pd = to_dt(lms[u]).strftime('%a, %d %b %Y %H:%M:%S +0900')
        items += '<item><title>%s</title><link>%s/%s</link><guid isPermaLink="true">%s/%s</guid><description>%s</description><pubDate>%s</pubDate></item>' % (esc(t), SITE, u, SITE, u, esc(d), pd)
    rss = ('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>Dive the deep ocean</title><link>%s/</link>'
           '<atom:link href="%s/rss.xml" rel="self" type="application/rss+xml"/><description>스쿠버다이빙·프리다이빙 포인트, 지역별 다이빙 안내, 국내 잠수풀, 다이브 로그북 사용법</description><language>ko</language>'
           '<lastBuildDate>%s</lastBuildDate>%s</channel></rss>\n') % (SITE, SITE, now.strftime('%a, %d %b %Y %H:%M:%S +0900'), items)
    wr('rss.xml', rss)
    print('sitemap', len(ent), 'rss items', len(cand))


if __name__ == '__main__':
    main()
