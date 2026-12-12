import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from common2 import *
S=load('sel.json'); D=load('taxa.json'); O=load('obis.json',{}); t0=time.time()
if os.environ.get('ONLYPH'):
    import glob
    _T=load('taxphotos.json',{}); _P={}
    for f in glob.glob(W+'/photos_*.json'): _P.update(json.load(open(f)))
    S=[x for x in S if _T.get(str(x[0])) or _P.get(str(x[0]))]
def rng(h,key,step):
    tot=sum(x['records'] for x in h)
    if tot<5: return None
    h=sorted(h,key=lambda x:x[key]); cut=tot*0.03; a=0; lo=hi=None
    for x in h:
        a+=x['records']
        if lo is None and a>cut: lo=x[key]
    a=0
    for j in range(len(h)-1,-1,-1):
        a+=h[j]['records']
        if hi is None and a>cut: hi=h[j+1][key] if j+1<len(h) else h[j][key]+step
    return [lo,hi,tot]
for i,g,p in S:
    n=D[i]['sci']
    if n in O: continue
    if time.time()-t0>float(os.environ.get('TLIM','3300')): break
    d=get('https://api.obis.org/v3/statistics/env?scientificname='+urllib.parse.quote(n),sleep=0.25)
    if d is None: O[n]=None; continue
    O[n]={'d':rng(d.get('depth') or [],'from',10),'t':rng(d.get('sst') or [],'sst',5)}
    if len(O)%200==0: save('obis.json',O); print(len(O),flush=True)
save('obis.json',O); print('obis',len(O))
