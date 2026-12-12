import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from common2 import *
C=load('cand.json'); D=load('taxa.json',{}); t0=time.time()
ids=[i for i in C if i not in D]
for k in range(0,len(ids),30):
    if time.time()-t0>560: break
    ch=ids[k:k+30]; d=inat('taxa/'+','.join(ch),locale='en')
    for i in ch: D.setdefault(i,None)
    for t in (d or {}).get('results',[]):
        iu=''
        for cs in t.get('conservation_statuses') or []:
            if 'IUCN' in (cs.get('authority') or '') and not cs.get('place'): iu=(cs.get('status') or '').upper()[:3]
        anc={a['rank']:a['name'] for a in t.get('ancestors') or []}
        D[str(t['id'])]={'sci':t['name'],'rank':t.get('rank'),'act':t.get('is_active'),'en':t.get('preferred_common_name') or '','anc':t.get('ancestor_ids') or [],
          'cls':anc.get('class',''),'ord':anc.get('order',''),'fam':anc.get('family',''),'obs':t.get('observations_count',0),'iu':iu,'wk':t.get('wikipedia_url') or ''}
    if k%600==0: save('taxa.json',D); print(k,len(ids),flush=True)
save('taxa.json',D); print('details',sum(1 for i in C if i in D),'/',len(C))
