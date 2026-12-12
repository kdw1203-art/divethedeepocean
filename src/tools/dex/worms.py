import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from common2 import *
S=load('presel.json'); D=load('taxa.json'); Wm=load('worms.json',{}); t0=time.time()
names=sorted({D[i]['sci'] for i,g,p in S if D[i]['sci'] not in Wm})
for k in range(0,len(names),50):
    if time.time()-t0>560: break
    ch=names[k:k+50]
    q='&'.join('scientificnames%5B%5D='+urllib.parse.quote(n) for n in ch)+'&marine_only=false'
    d=get('https://www.marinespecies.org/rest/AphiaRecordsByMatchNames?'+q,timeout=90,sleep=0.3)
    if d is None: continue
    for n,recs in zip(ch,d):
        r=None
        for x in recs or []:
            if x.get('status')=='accepted': r=x; break
        r=r or ((recs or [None])[0])
        Wm[n]={'id':r['AphiaID'],'st':r.get('status') or '','valid':(r.get('valid_name') if r.get('valid_name')!=n else '') or '','auth':r.get('authority') or '','mar':r.get('isMarine'),'bra':r.get('isBrackish'),'fre':r.get('isFreshwater'),'ter':r.get('isTerrestrial')} if r else 'none'
    if k%1000==0: save('worms.json',Wm); print(k,len(names),flush=True)
save('worms.json',Wm); print('worms',len(Wm))
