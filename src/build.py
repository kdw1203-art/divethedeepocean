#!/usr/bin/env python3
"""Dive the deep ocean 앱 빌드

src/index.html(기본 화면·기본 코드)에 src/life_about.js, src/up*.js 모듈을 끼워 넣고
CSS·JS를 나눠 assets/app.<버전>.css·js로 내보냅니다. 저장소 뿌리에서 실행하세요.

  python3 src/build.py              빌드해서 저장소에 바로 씁니다 (정적 페이지·사이트맵까지)
  python3 src/build.py --no-pages   앱만 빌드 (정적 페이지는 CSS 주소만 바꿈)
  python3 src/build.py --check      아무것도 쓰지 않고, 지금 배포본과 같은지만 확인합니다

순서
 1) 모듈 끼우기: /*UP-START*/ ~ /*UP-END*/ 자리에 life_about.js, up.js, up2.js … (up136a.js는 up136.js 앞)
 2) 경로 고치기: fetch('sites.json') → /assets/sites.json,
    /assets/stk.json · /assets/en2.json → 내용 해시가 붙은 이름(src/data/*.json에서 만듦)
 3) 버전 = sha1(CSS + 압축 전 JS) 앞 8자리
 4) terser 5.51.4 기본 압축으로 assets/app.<버전>.js, CSS는 그대로 assets/app.<버전>.css
 5) index.html 껍데기, sw.js, VERSION을 쓰고, 정적 페이지들의 CSS 주소를 새 버전으로 바꿈
 6) src/build_pages.py로 포인트·지역·도감·글 페이지와 사이트맵·RSS를 다시 만듦
"""
import os, re, sys, json, glob, hashlib, subprocess, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'src')
CHECK = '--check' in sys.argv
SUPA = ('<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.45.4/dist/umd/supabase.js" '
        'integrity="sha384-0w2KAL2YHP6wKOkUDzkCDGgVvfmHnj02DHeQ6XcHOgTfFsGyonKOpShMH1x6nk9o" '
        'crossorigin="anonymous" defer></script>')


def rd(p, mode='r'):
    with open(p, mode, **({} if 'b' in mode else {'encoding': 'utf-8'})) as f:
        return f.read()


def wr(p, data):
    if CHECK:
        return
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'wb' if isinstance(data, bytes) else 'w', **({} if isinstance(data, bytes) else {'encoding': 'utf-8'})) as f:
        f.write(data)


def module_files():
    def key(f):
        m = re.match(r'up(\d*)(a?)\.js$', f)
        return (int(m.group(1) or 1), 0 if m.group(2) else 1)
    ups = sorted([f for f in os.listdir(SRC) if re.match(r'up\d*a?\.js$', f)], key=key)
    return ['life_about.js'] + ups


def assemble():
    s = rd(os.path.join(SRC, 'index.html'))
    mod = '\n'.join(rd(os.path.join(SRC, f)) for f in module_files())
    a = s.index('/*UP-START*/')
    b = s.index('/*UP-END*/') + len('/*UP-END*/')
    return s[:a] + '/*UP-START*/\n' + mod + '\n/*UP-END*/' + s[b:]


def hashed_json(js):
    """src/data/<이름>.json → assets/<이름>.<sha1 8자리>.json, JS 안 주소도 바꿈"""
    out = {}
    for name in ('stk', 'en2'):
        data = rd(os.path.join(SRC, 'data', name + '.json'), 'rb')
        h = hashlib.sha1(data).hexdigest()[:8]
        fn = '%s.%s.json' % (name, h)
        old = "'/assets/%s.json'" % name
        assert old in js, old
        js = js.replace(old, "'/assets/%s'" % fn)
        out[fn] = data
    return js, out


def spots_count(js):
    """SPOTS 줄 수 (홈 미리 그린 화면의 '포인트 N곳'에 씀)"""
    i = js.index('var SPOTS=[')
    j = js.index('\n].map(', i)
    return js[i:j].count("\n['")


def minify(js):
    node_mod = os.path.join(SRC, 'node_modules', 'terser')
    if not os.path.exists(node_mod):
        subprocess.check_call(['npm', 'install', '--no-audit', '--no-fund', '--prefix', SRC], stdout=subprocess.DEVNULL)
    with tempfile.TemporaryDirectory() as d:
        i, o = os.path.join(d, 'in.js'), os.path.join(d, 'out.js')
        with open(i, 'w', encoding='utf-8') as f:
            f.write(js)
        subprocess.check_call(['node', os.path.join(SRC, 'minify.js'), i, o])
        return rd(o)


def main():
    s = assemble()
    css = s[s.index('<style>') + 7:s.index('</style>')]
    a = s.rindex('<script>')
    b = s.rindex('</script>')
    js = s[a + 8:b]
    js = js.replace("fetch('land.json')", "fetch('/assets/land.json')").replace("fetch('sites.json')", "fetch('/assets/sites.json')")
    js, jsons = hashed_json(js)
    V = hashlib.sha1((css + js).encode()).hexdigest()[:8]
    n_spots = spots_count(js)
    mini = minify(js)

    tags = '<script src="/assets/cfg.js"></script>\n' + SUPA + '\n<script src="/assets/app.%s.js" defer></script>' % V
    shell = s[:a] + tags + s[b + len('</script>'):]
    shell = shell.replace('<style>' + css + '</style>', '<link rel="stylesheet" href="/assets/app.%s.css">' % V, 1)
    shell = re.sub(r'(<a href="/spot">포인트 )\d+(곳</a>)', lambda m: m.group(1) + str(n_spots) + m.group(2), shell)

    old_v = rd(os.path.join(ROOT, 'VERSION')).strip() if os.path.exists(os.path.join(ROOT, 'VERSION')) else ''
    if CHECK:
        dep_js = os.path.join(ROOT, 'assets', 'app.%s.js' % old_v)
        same_js = os.path.exists(dep_js) and rd(dep_js) == mini
        same_css = rd(os.path.join(ROOT, 'assets', 'app.%s.css' % old_v)) == css
        shell_cmp = shell.replace('app.%s.' % V, 'app.%s.' % old_v)
        same_html = rd(os.path.join(ROOT, 'index.html')) == shell_cmp
        same_json = all(os.path.exists(os.path.join(ROOT, 'assets', k)) for k in jsons)
        print('새 버전', V, '/ 배포 버전', old_v)
        print('JS 같음:', same_js, '· CSS 같음:', same_css, '· index.html 같음(버전 이름 빼고):', same_html, '· stk/en2 파일 이름 같음:', same_json)
        return 0 if (same_js and same_css and same_html and same_json) else 1

    A = os.path.join(ROOT, 'assets')
    for f in glob.glob(os.path.join(A, 'app.*.js')) + glob.glob(os.path.join(A, 'app.*.css')):
        if os.path.basename(f) not in ('app.%s.js' % V, 'app.%s.css' % V):
            os.remove(f)
    for name in ('stk', 'en2'):
        for f in glob.glob(os.path.join(A, name + '.*.json')):
            if os.path.basename(f) not in jsons:
                os.remove(f)
    for fn, data in jsons.items():
        wr(os.path.join(A, fn), data)
    wr(os.path.join(A, 'app.%s.js' % V), mini)
    wr(os.path.join(A, 'app.%s.css' % V), css)
    wr(os.path.join(ROOT, 'index.html'), shell)
    wr(os.path.join(ROOT, 'sw.js'), rd(os.path.join(SRC, 'sw.js')).replace('__V__', V))
    wr(os.path.join(ROOT, 'VERSION'), V)

    # 정적 페이지(포인트·지역·도감·안내 등)의 CSS 주소를 새 버전으로
    n = 0
    if old_v and old_v != V:
        skip = (os.path.join(ROOT, 'src') + os.sep, os.path.join(ROOT, '.git') + os.sep)
        for p in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True):
            if p.startswith(skip) or p == os.path.join(ROOT, 'index.html'):
                continue
            t = rd(p)
            if '/assets/app.%s.css' % old_v in t:
                wr(p, t.replace('/assets/app.%s.css' % old_v, '/assets/app.%s.css' % V))
                n += 1
    print('버전', V, '(이전 %s)' % (old_v or '-'), '· 포인트', n_spots, '곳 · CSS 주소 바꾼 페이지', n)
    if '--no-pages' not in sys.argv:
        sys.path.insert(0, SRC)
        import build_pages
        build_pages.main()
    return 0


if __name__ == '__main__':
    sys.exit(main())
