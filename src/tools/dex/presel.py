import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from common2 import *
G={int(k):v[1] for k,v in load('groups.json').items()}
C=load('cand.json'); D=load('taxa.json')
def grp(anc):
    for a in reversed(anc):
        if a in G: return G[a]
    return None
out=[]
import collections; cnt=collections.Counter()
for i,c in C.items():
    v=D.get(i)
    if not v or v['rank']!='species' or not v['act']: continue
    g=grp(v['anc'])
    if not g: continue
    s=set(c['src']); o=v['obs'] or 0
    pri=1 if 'kr' in s else 2 if 'spot' in s else 3 if 'reg' in s else 4
    lim={1:15,2:30,3:60,4:400}[pri]
    if o<lim: continue
    out.append([pri,-o,i,g]); cnt[pri]+=1
out.sort(); save('presel.json',[[x[2],x[3],x[0]] for x in out])
print(len(out),cnt,collections.Counter(x[3] for x in out))
