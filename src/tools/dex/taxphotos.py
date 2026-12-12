import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from common2 import *
S=load('sel.json'); TP=load('taxphotos.json',{}); t0=time.time()
LIC={'cc-by':'CC BY','cc-by-sa':'CC BY-SA','cc0':'CC0'}
ids=[i for i,g,p in S if i not in TP]
for k in range(0,len(ids),30):
    if time.time()-t0>560: break
    ch=ids[k:k+30]; d=inat('taxa/'+','.join(ch),locale='en')
    if d is None: continue
    for t in d.get('results',[]):
        out=[]
        for tp in t.get('taxon_photos') or []:
            ph=tp.get('photo') or {}
            lc=ph.get('license_code'); url=ph.get('url') or ''
            if lc not in LIC or '/square.' not in url: continue
            out.append([url.replace('/square.','/medium.'),url.replace('/square.','/small.'),LIC[lc],ph.get('attribution') or '',0])
            if len(out)>=6: break
        TP[str(t['id'])]=out
    save('taxphotos.json',TP)
print('taxphotos',len(TP),'>=2:',sum(1 for v in TP.values() if len(v)>=2))
