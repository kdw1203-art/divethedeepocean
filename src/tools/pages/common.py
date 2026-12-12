"""정적 페이지 생성기 공통 부분: 포인트 자료 읽기, 거리, 이스케이프, 머리말 조각"""
import os, re, json, math, subprocess, html as H

# 이 파일 위치: <저장소>/src/tools/pages/common.py
ROOT = os.environ.get('DTDO_ROOT') or os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
SRC = os.environ.get('DTDO_SRC') or os.path.join(ROOT, 'src')
OUT = os.environ.get('DTDO_OUT') or ROOT
SITE = 'https://www.divedeepocean.com'
ADS = '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-6291134577962996" crossorigin="anonymous"></script>'
RSS = '<link rel="alternate" type="application/rss+xml" title="Dive the deep ocean" href="/rss.xml">'


def esc(s):
    return H.escape('' if s is None else str(s))


def rd(p):
    with open(p, encoding='utf-8') as f:
        return f.read()


def rj(p, default=None):
    try:
        return json.loads(rd(p))
    except FileNotFoundError:
        return default


def wr(rel, text):
    p = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8') as f:
        f.write(text)


def css_href():
    v = rd(os.path.join(ROOT, 'VERSION')).strip()
    return '/assets/app.%s.css' % v


_SP = None


def spots():
    """src/index.html의 SPOTS·EN을 읽어 사전 목록으로 (순서 그대로)"""
    global _SP
    if _SP is not None:
        return _SP
    js = r'''const s=require("fs").readFileSync(process.argv[1],"utf8").split("\n");
const i=s.findIndex(l=>l.startsWith("var SPOTS=["));let j=i;while(!s[j].startsWith("].map("))j++;
const rows=eval(s.slice(i,j).join("\n").replace("var SPOTS=","")+"]");
const e=s.find(l=>l.startsWith("var EN="));const EN=eval("("+e.slice(7).replace(/;\s*$/,"")+")");
process.stdout.write(JSON.stringify({rows,EN}));'''
    d = json.loads(subprocess.check_output(['node', '-e', js, os.path.join(SRC, 'index.html')]))
    keys = ['id', 'name', 'country', 'region', 'lon', 'lat', 't', 'kind', 'lv', 'season', 'depth', 'temp', 'gw', 'desc', 'life']
    out = []
    for r in d['rows']:
        x = dict(zip(keys, r))
        x['life'] = [] if x['life'] == '—' else x['life'].split(' · ')
        x['en'] = d['EN'].get(x['id'], '')
        out.append(x)
    _SP = out
    return out


def km(a_lat, a_lon, b_lat, b_lon):
    R = 6371.0
    p1, p2 = math.radians(a_lat), math.radians(b_lat)
    dp, dl = p2 - p1, math.radians(b_lon - a_lon)
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * R * math.asin(math.sqrt(h))


def jd(o):
    return json.dumps(o, ensure_ascii=False)


def crumb_ld(items):
    return jd({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": k + 1, "name": n, "item": u} for k, (n, u) in enumerate(items)]})
