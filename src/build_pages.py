#!/usr/bin/env python3
"""검색엔진용 정적 페이지를 다시 만듭니다. 저장소 뿌리에서 실행하세요.

  python3 src/build_pages.py

만드는 것 (자료 → 페이지)
- src/index.html의 SPOTS·EN + assets/spotx·media·sites.json → spot/*.html, en/spot/*.html
- 같은 자료로 지역별 안내 → dive/*.html, en/dive/*.html
- assets/dex(도감 자료) → life/*.html, life/g/*.html
- src/data/see_species.json(42종) + spotx → see/*.html
- src/pages/*.json(글) + 잠수풀 자료 → logbook.html, guide/*.html, pools.html
- 마지막에 sitemap.xml, rss.xml (내용이 바뀐 페이지만 lastmod를 새로)

CSS 주소는 VERSION 파일의 앱 버전을 씁니다(src/build.py가 먼저 돌아야 함).
"""
import os, sys, re, glob, hashlib, time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'tools', 'pages'))
import common  # noqa: E402

ROOT = common.ROOT
DIRS = ['spot', 'en', 'dive', 'see', 'life', 'guide']
TOP = ['index.html', 'logbook.html', 'pools.html']


def snapshot():
    """페이지별 내용 해시 (CSS 버전 이름은 빼고 비교)"""
    out = {}
    files = [os.path.join(ROOT, f) for f in TOP]
    for d in DIRS:
        files += glob.glob(os.path.join(ROOT, d, '**', '*.html'), recursive=True)
    for p in files:
        try:
            t = open(p, encoding='utf-8').read()
        except FileNotFoundError:
            continue
        t = re.sub(r'/assets/app\.[0-9a-f]{8}\.css', '/assets/app.X.css', t)
        out[os.path.relpath(p, ROOT)] = hashlib.sha1(t.encode()).hexdigest()
    return out


def main():
    t0 = time.time()
    before = snapshot()
    import gen_spot, gen_dive, gen_en, gen_see, gen_life, gen_pages, gen_feed
    gen_spot.main()
    gen_dive.main()
    gen_en.main_all()
    gen_see.main()
    gen_life.main_all()
    gen_pages.main()
    after = snapshot()
    changed = [k for k, v in after.items() if before.get(k) != v]
    gen_feed.main(changed=changed)
    print('바뀐 페이지', len(changed), '· %.0f초' % (time.time() - t0))


if __name__ == '__main__':
    main()
