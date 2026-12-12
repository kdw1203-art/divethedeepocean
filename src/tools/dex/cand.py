import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from common2 import *
EX={str(r[0]) for r in json.load(open(REPO+'/assets/dex/index.json'))}
C={}
def add(t,src,n=0):
    t=str(t)
    if t in EX: return
    c=C.setdefault(t,{'src':[],'n':0})
    if src not in c['src']: c['src'].append(src)
    c['n']=max(c['n'],n)
SX=REPO+'/assets/spotx'
for f in os.listdir(SX):
    if f in ('index.json','by_taxon.json'): continue
    L=(json.load(open(SX+'/'+f)).get('life') or {})
    for x in L.get('top') or []: add(x['id'],'spot',x.get('n',0))
    for m,v in (L.get('bym') or {}).items():
        for t,c in v:
            if c>=3: add(t,'spot',c)
for k,ids in load('regions.json').items():
    for t,c in ids.items():
        if c>=10: add(t,'reg',c)
L=load('lists.json')
for t,c in L['kr'].items(): add(t,'kr',c)
for t,c in L['world'].items(): add(t,'world',c)
save('cand.json',C)
import collections; print('cand',len(C),collections.Counter('+'.join(sorted(v['src'])) for v in C.values()).most_common(10))
