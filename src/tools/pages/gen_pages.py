"""글 페이지: /logbook, /guide/*, /pools (src/pages/*.json + 잠수풀 자료)"""
import os, re, json, glob
from common import *
from regions import is_pool


def article(path, title, desc, body, faq, ads, CSSL, foot):
    U = SITE + '/' + path
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc, "inLanguage": "ko",
           "publisher": {"@type": "Organization", "name": "Dive the deep ocean", "url": SITE}}]
    if faq:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
    head = ('<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s | Dive the deep ocean</title><meta name="description" content="%s"><link rel="canonical" href="%s">'
            '<meta property="og:type" content="article"><meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:image" content="%s/assets/og.jpg"><link rel="icon" href="/assets/icon-192.png">'
            '<link rel="stylesheet" href="%s"><script type="application/ld+json">%s</script>%s</head>') % (esc(title), esc(desc), U, esc(title), esc(desc), SITE, CSSL, jd(ld), ADS if ads else '')
    main = ('<body style="background:var(--bg);color:var(--ink)"><main style="max-width:820px;margin:0 auto;padding:24px 16px 48px;display:flex;flex-direction:column;gap:16px"><a href="/" style="font-weight:700;color:var(--sea);text-decoration:none">Dive the deep ocean</a>'
            '<h1 style="margin:0;word-break:keep-all">%s</h1><p style="margin:0;color:var(--sub);word-break:keep-all">%s</p>') % (esc(title), esc(desc))
    return head + main + body + '<p class="small" style="margin-top:8px">%s</p></main></body></html>' % foot


def pools_page(SP, CSSL, foot):
    P = [s for s in SP if is_pool(s)]
    title = '국내 다이빙풀 · 잠수풀 정리 (%d곳)' % len(P)
    desc = '잠실·올림픽·성남·수원·인천·부산·대구·광주와 딥스테이션·K26·파라다이브35까지 국내 다이빙풀을 최대 수심·수온·가는 길로 정리했어요.'
    items = ''.join(('<div style="border-top:1px solid var(--line);padding:12px 0"><b style="font-size:17px">%s</b><div class="small">%s</div><p style="margin:6px 0 0">최대 수심 %s · 수온 %s · %s</p>'
                     '<p style="margin:4px 0 0">%s</p><a href="/#spot-%s">자세히 · 입장료 제보 보기</a></div>') % (
        esc(s['name']), esc(s['kind']), esc(s['depth']), esc(s['temp']), esc(s['gw']), esc(s['desc']), s['id']) for s in P)
    body = ('<div class="panel">%s</div><p class="small">이용 요금·시간·예약 방법은 시설마다 자주 바뀌어요. 가기 전에 시설에 꼭 확인하세요.</p>'
            '<a class="btn btn-pri" href="/#pools" style="align-self:flex-start">수영장 화면 열기</a>') % items
    return article('pools', title, desc, body, None, False, CSSL, foot)


def main():
    CSSL = css_href()
    foot = rj(os.path.join(SRC, 'pages', '_footer.json'))['footer']
    n = 0
    for f in sorted(glob.glob(os.path.join(SRC, 'pages', '*.json'))):
        if os.path.basename(f).startswith('_'):
            continue
        a = rj(f)
        wr(a['path'] + '.html', article(a['path'], a['title'], a['description'], a['body'], a.get('faq'), a.get('ads'), CSSL, a.get('footer') or foot))
        n += 1
    wr('pools.html', pools_page(spots(), CSSL, foot))
    print('article pages', n + 1)


if __name__ == '__main__':
    main()
