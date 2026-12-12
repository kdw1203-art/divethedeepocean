import sys,os,re,json,html as H,collections,time
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from common2 import load,REPO,W
OUTDIR=os.environ.get('OUT',REPO)
S=load('sel.json');D=load('taxa.json');Wm=load('worms.json');O=load('obis.json',{});TP=load('taxphotos.json',{});KO=load('ko_final.json',{})
P={}
for f in os.listdir(W):
    if re.match(r'photos_\d+\.json$',f): P.update(load(f,{}))
R=load('regions.json');L=load('lists.json');M=load('maps.json')
ORIG=['anilao','cebu','bohol','raja','bali','komodo','okinawa','jeju','korea_e','redsea','maldives','similan','sipadan','gbr','saipan','palau','hawaii']
LRG={'anilao':'필리핀 아닐라오','cebu':'필리핀 세부','bohol':'필리핀 보홀','raja':'인도네시아 라자암팟','bali':'인도네시아 발리','komodo':'인도네시아 코모도','okinawa':'일본 오키나와','jeju':'제주','korea_e':'동해','redsea':'홍해','maldives':'몰디브','similan':'태국 시밀란','sipadan':'말레이시아 시파단','gbr':'호주 그레이트배리어리프','saipan':'사이판','palau':'팔라우','hawaii':'하와이'}
BYT=json.load(open(REPO+'/assets/spotx/by_taxon.json'))
SPN={s['id']:s['name'] for s in json.load(open(REPO+'/assets/spots_min.json'))}
GK=M['gk']; TX=M['tx']
OTHER={'Demospongiae':'해면','Homoscleromorpha':'해면','Hexactinellida':'해면','Calcarea':'해면','Ascidiacea':'멍게류','Thaliacea':'살파류','Gastropoda':'고둥','Bivalvia':'조개','Polychaeta':'갯지렁이류','Reptilia':'바다뱀'}
IU={'LC':'관심대상(LC)','NT':'준위협(NT)','VU':'취약(VU)','EN':'위기(EN)','CR':'위급(CR)','DD':'정보부족(DD)'}
GNAME={'fish':'물고기','shark':'상어·가오리','turtle':'바다거북','whale':'해양 포유류','ceph':'문어·오징어','nudi':'갯민숭달팽이','crust':'새우·게','echi':'불가사리·성게','coral':'산호·말미잘','jelly':'해파리','other':'그 밖의 생물'}
OD='https://inaturalist-open-data.s3.amazonaws.com/photos/'
IX=json.load(open(REPO+'/assets/dex/index.json')); EXID={r[0] for r in IX}
EXSLUG={f[:-5] for f in os.listdir(REPO+'/life') if f.endswith('.html')}
KR=set(L['kr']); EXCL=set(json.load(open(W+'/excl.json')))
rows=[];pages=[];skipped=collections.Counter()
def esc(s): return H.escape(s or '',quote=True)
for i,g,p in S:
    v=D[i]; iid=int(i)
    if iid in EXID or iid in EXCL: continue
    if g=='other' and v['cls'] in ('Gastropoda','Bivalvia','Polyplacophora') and not ((p<=2 and (v['obs'] or 0)>=100) or (v['obs'] or 0)>=2000): skipped['shell']+=1; continue
    ph=[];seen=set()
    for q in (P.get(i) or [])+(TP.get(i) or []):
        if not q[0].startswith(OD): continue
        pid=q[0][len(OD):].split('/')[0]
        if pid in seen: continue
        seen.add(pid); ph.append(q)
        if len(ph)>=6: break
    if not ph: skipped['nophoto']+=1; continue
    ph=[list(q) for q in ph]
    for q in ph:
        a=(q[3] or '').strip()
        if not a.startswith('(c)') or re.match(r'^\(c\)\s*,',a):
            q[3]='(c) iNaturalist user, '+('no rights reserved (CC0)' if q[2]=='CC0' else 'some rights reserved (%s)'%q[2])
    if v['ord'] in ('Trachymedusae','Narcomedusae','Limnomedusae') or v['fam'] in ('Aequoreidae','Porpitidae'): g='jelly'
    w=Wm.get(v['sci']); o=O.get(v['sci']) or {}
    reg=[k for k in ORIG if (R.get(k) or {}).get(i,0)>=3]
    kr=(i in KR) or ('jeju' in reg) or ('korea_e' in reg)
    ko=KO.get(i,'')
    gk=GK.get(g,'') if g!='other' else OTHER.get(v['cls'],'그 밖의 생물')
    if v['fam'] in ('Phocidae','Otariidae','Odobenidae'): gk='물범·바다사자'
    tax={}
    for k,lat in (('cls',v['cls']),('ord',v['ord']),('fam',v['fam'])):
        if lat: tax[k]=[lat,TX[k].get(lat,'')]
    spots=[x for x in (BYT.get(i) or [])][:20]
    d={'id':iid,'sci':v['sci'],'ko':ko,'alt':[],'en':v['en'],'g':g,'gk':gk,'ph':ph,'r':reg,'kr':kr,'m':None,'ab':'','abu':'','ena':'','cs':'','tax':tax,
       'worms':{'id':w['id'],'st':w['st'],'valid':w['valid'],'auth':w['auth'],'env':[1 if w['mar'] else 0,1 if w['bra'] else 0,1 if w['fre'] else 0]},
       'depth':o.get('d'),'sst':o.get('t'),'iu':v['iu'],'spots':spots,'obs':v['obs'],'wk':'','we':v['wk'] or ''}
    json.dump(d,open(OUTDIR+'/assets/dex/%d.json'%iid,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
    fam=tax.get('fam',['',''])[1]
    rows.append([iid,v['sci'],ko,v['en'],g,','.join(reg),ph[0][1][len(OD):],'', 'k' if kr else '','',fam,v['iu']])
    # life page
    slug=re.sub(r'[^a-z0-9]+','-',v['sci'].lower()).strip('-')
    if slug in EXSLUG: skipped['slug']+=1; continue
    nm=ko or v['en'] or v['sci']
    bits=[]
    if o.get('d'): bits.append('주로 수심 %d~%dm'%(o['d'][0],o['d'][1]))
    if o.get('t'): bits.append('수온 %d~%d°C에서 기록'%(o['t'][0],o['t'][1]))
    if kr: bits.append('한국 바다 관찰 기록 있음')
    bits.append('사진 %d장'%len(ph))
    who='%s(%s)'%(nm,', '.join([x for x in (v['en'] if v['en']!=nm else '',v['sci']) if x]))
    desc='%s · %s%s · %s'%(who,(fam.replace('과','')+' ') if fam else '',gk or GNAME[g],' · '.join(bits))
    url='https://www.divedeepocean.com/life/'+slug
    ld1={'@context':'https://schema.org','@type':'Taxon','name':v['sci'],'taxonRank':'species','url':url,'alternateName':[x for x in (ko,v['en']) if x],
         'sameAs':['https://www.inaturalist.org/taxa/%d'%iid,'https://www.marinespecies.org/aphia.php?p=taxdetails&id=%d'%w['id']]+([v['wk']] if v['wk'] else []),'image':[q[0] for q in ph[:3]]}
    if v['fam']: ld1['parentTaxon']={'@type':'Taxon','name':v['fam'],'taxonRank':'family'}
    ld2={'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'홈','item':'https://www.divedeepocean.com/'},{'@type':'ListItem','position':2,'name':'해양생물 도감','item':'https://www.divedeepocean.com/life'},{'@type':'ListItem','position':3,'name':GNAME[g],'item':'https://www.divedeepocean.com/life/g/'+g},{'@type':'ListItem','position':4,'name':nm,'item':url}]}
    figs=''.join('<figure style="margin:0"><img src="%s" alt="%s 사진 %d" loading="%s" decoding="async" style="width:100%%;aspect-ratio:4/3;object-fit:cover;border-radius:12px;background:var(--line)"><figcaption class="small" style="margin-top:4px">%s</figcaption></figure>'%(
        esc(q[0]),esc(nm),k+1,'eager' if k==0 else 'lazy',
        (('<a href="https://www.inaturalist.org/observations/%d" rel="nofollow">'%q[4]) if q[4] else '')+esc(re.sub(r'^\(c\)\s*','© ',re.sub(r',\s*(some|no) rights reserved.*$','',q[3] or '')))+' · '+esc(q[2])+('</a>' if q[4] else '')) for k,q in enumerate(ph))
    taxs=' › '.join('%s <span class="small">%s</span>'%(esc(tax[k][1].replace('과','') if k=='fam' and tax[k][1] else tax[k][1]) if tax[k][1] else '',esc(tax[k][0])) for k in ('cls','ord','fam') if k in tax)
    env=d['worms']['env']; envs=' · '.join([x for x,f in (('바다',env[0]),('기수역(강어귀)',env[1])) if f])
    dl='<dt style="color:var(--sub)">분류</dt><dd style="margin:0">%s</dd>'%taxs if taxs else ''
    if envs: dl+='<dt style="color:var(--sub)">사는 곳</dt><dd style="margin:0">%s</dd>'%envs
    if o.get('d'): dl+='<dt style="color:var(--sub)">주로 기록된 수심</dt><dd style="margin:0">%d~%dm <span class="small">OBIS 기록 %s건 기준</span></dd>'%(o['d'][0],o['d'][1],format(o['d'][2],','))
    if o.get('t'): dl+='<dt style="color:var(--sub)">주로 기록된 수온</dt><dd style="margin:0">%d~%d°C <span class="small">수면 기준</span></dd>'%(o['t'][0],o['t'][1])
    if v['iu'] in IU: dl+='<dt style="color:var(--sub)">보전 등급</dt><dd style="margin:0">IUCN 적색목록 %s</dd>'%IU[v['iu']]
    if kr: dl+='<dt style="color:var(--sub)">한국 바다</dt><dd style="margin:0">관찰 기록 있음</dd>'
    dl+='<dt style="color:var(--sub)">학명</dt><dd style="margin:0"><i>%s</i>%s</dd>'%(esc(v['sci']),(' '+esc(w['auth'])) if w['auth'] else '')
    where=''
    if reg or spots:
        where='<section class="panel"><h2 style="margin:0 0 8px">어디서 볼 수 있나요</h2>'
        if reg: where+='<p style="margin:0 0 8px;line-height:1.8">%s</p>'%' · '.join(esc(LRG[r]) for r in reg)
        sp=[s for s in spots if s[0] in SPN][:8]
        if sp: where+='<p class="small" style="margin:0;line-height:1.9">자주 기록된 포인트: %s</p>'%' · '.join('<a href="/spot/%s">%s</a>'%(s[0],esc(SPN[s[0]])) for s in sp)
        where+='</section>'
    src='<a href="https://www.inaturalist.org/taxa/%d" rel="nofollow">iNaturalist</a> · <a href="https://www.marinespecies.org/aphia.php?p=taxdetails&amp;id=%d" rel="nofollow">WoRMS</a> · <a href="https://obis.org/taxon/%s" rel="nofollow">OBIS</a>'%(iid,w['id'],esc(v['sci'].replace(' ','%20')))+(' · <a href="%s" rel="nofollow">위키백과</a>'%esc(v['wk']) if v['wk'] else '')
    page=('<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s (%s) · 사진·사는 수심·볼 수 있는 바다 | Dive the deep ocean</title><meta name="description" content="%s"><link rel="canonical" href="%s"><meta property="og:type" content="article"><meta property="og:site_name" content="Dive the deep ocean"><meta property="og:title" content="%s (%s) · 사진·사는 수심·볼 수 있는 바다"><meta property="og:description" content="%s"><meta property="og:url" content="%s"><meta property="og:image" content="%s"><meta name="twitter:card" content="summary_large_image"><link rel="icon" href="/assets/icon-192.png"><link rel="alternate" type="application/rss+xml" title="Dive the deep ocean" href="/rss.xml"><link rel="stylesheet" href="%s"><script type="application/ld+json">%s</script><script type="application/ld+json">%s</script><style>.crumb{font-size:13px;color:var(--sub)}.crumb a{color:var(--sub)}</style></head>'%(
        esc(nm),esc(v['sci']),esc(desc),url,esc(nm),esc(v['sci']),esc(desc),url,esc(ph[0][0]),os.environ.get('CSS'),json.dumps(ld1,ensure_ascii=False),json.dumps(ld2,ensure_ascii=False))+
        '<body style="background:var(--bg);color:var(--ink)"><main style="max-width:860px;margin:0 auto;padding:24px 16px 48px;display:flex;flex-direction:column;gap:16px"><a href="/" style="font-weight:700;color:var(--sea);text-decoration:none">Dive the deep ocean</a><nav class="crumb" aria-label="breadcrumb"><a href="/">홈</a> › <a href="/life">해양생물 도감</a> › <a href="/life/g/%s">%s</a> › %s</nav><div><h1 style="margin:0;word-break:keep-all">%s</h1><p style="margin:4px 0 0;color:var(--sub)"><i>%s</i>%s · %s</p></div>'%(g,GNAME[g],esc(nm),esc(nm),esc(v['sci']),(' · '+esc(v['en'])) if v['en'] and v['en']!=nm else '',esc(gk or GNAME[g]))+
        '<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:12px">%s</div>'%figs+
        '<section class="panel"><h2 style="margin:0 0 8px">기본 정보</h2><dl style="display:grid;grid-template-columns:auto 1fr;gap:6px 14px;margin:0;line-height:1.5">%s</dl></section>'%dl+where+
        '<section class="panel"><h2 style="margin:0 0 6px">자료 출처</h2><p class="small" style="margin:0;line-height:1.7">%s<br>사진은 iNaturalist에서 CC BY · CC BY-SA · CC0로 공개된 사진만 골랐어요. 수심·수온은 OBIS에 모인 조사·관찰 기록의 분포라 실제 다이빙에서 만나는 깊이와 다를 수 있어요.</p></section><a class="btn btn-pri" href="/#life" style="align-self:flex-start">앱에서 도감 열기</a></main></body></html>'%src)
    # 페이지는 python3 src/build_pages.py가 도감 자료(assets/dex)로 만듦. 미리보기용으로만 씀
    if os.environ.get('WRITE_PAGES'): open(OUTDIR+'/life/%s.html'%slug,'w',encoding='utf-8').write(page)
    pages.append([slug,nm,v['sci'],g,kr,ko])
json.dump({'rows':rows,'pages':pages},open(W+'/built.json','w'),ensure_ascii=False)
print('rows',len(rows),'pages',len(pages),skipped,collections.Counter(r[4] for r in rows))
