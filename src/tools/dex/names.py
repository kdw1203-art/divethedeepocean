import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from common2 import *
S=load('sel.json'); KO=load('ko_inat.json',{}); WD=load('ko_wd.json',{})
ids=[i for i,g,p in S]
todo=[i for i in ids if i not in WD]
for k in range(0,len(todo),250):
    ch=todo[k:k+250]
    q='SELECT ?inat ?ko WHERE { VALUES ?inat { %s } ?item wdt:P3151 ?inat . ?item rdfs:label ?ko FILTER(lang(?ko)="ko") }'%' '.join('"%s"'%i for i in ch)
    d=get('https://query.wikidata.org/sparql?format=json&query='+urllib.parse.quote(q),timeout=90,sleep=1.0)
    if d is None: print('wd fail',k,flush=True); continue
    for i in ch: WD.setdefault(i,'')
    for b in d['results']['bindings']: WD[b['inat']['value']]=b['ko']['value']
    save('ko_wd.json',WD)
print('wd',sum(1 for v in WD.values() if v),flush=True)
todo=[i for i in ids if i not in KO]
for k in range(0,len(todo),30):
    ch=todo[k:k+30]; d=inat('taxa/'+','.join(ch),locale='ko')
    if d is None: continue
    for i in ch: KO.setdefault(i,'')
    for t in d.get('results',[]):
        n=t.get('preferred_common_name') or ''
        KO[str(t['id'])]=n if re.search('[가-힣]',n) else ''
    if k%600==0: save('ko_inat.json',KO)
save('ko_inat.json',KO); print('inat ko',sum(1 for v in KO.values() if v))
