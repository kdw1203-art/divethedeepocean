import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from common2 import *
SH,NS=int(os.environ.get('SHARD',0)),int(os.environ.get('NSHARD',1))
S=load(os.environ.get('SEL','sel.json')); P=load('photos_%d.json'%SH,{})
DONE=set()
for f in os.listdir(W):
    if re.match(r'photos_\d+\.json$',f): DONE|=set(load(f,{}))
LIC={'cc-by':'CC BY','cc-by-sa':'CC BY-SA','cc0':'CC0'}
t0=time.time(); n=0; lim=float(os.environ.get('TLIM','3300'))
for k,(i,g,p) in enumerate(S):
    if k%NS!=SH or i in P or i in DONE: continue
    if time.time()-t0>lim: break
    d=get('https://api.inaturalist.org/v1/observations?'+urllib.parse.urlencode(dict(taxon_id=i,quality_grade='research',photo_license='cc-by,cc-by-sa,cc0',captive='false',order_by='votes',per_page=30,photos='true')),sleep=1.4)
    if d is None: continue
    out,users=[],set()
    for o in d.get('results',[]):
        u=(o.get('user') or {}).get('id')
        if u in users: continue
        for ph in o.get('photos') or []:
            lc=ph.get('license_code')
            if lc not in LIC: continue
            url=ph.get('url') or ''
            if '/square.' not in url: continue
            out.append([url.replace('/square.','/medium.'),url.replace('/square.','/small.'),LIC[lc],ph.get('attribution') or '',o['id']]); users.add(u); break
        if len(out)>=6: break
    P[i]=out; n+=1
    if n%50==0: save('photos_%d.json'%SH,P); print(SH,n,flush=True)
save('photos_%d.json'%SH,P); print('photos',SH,n,len(P))
