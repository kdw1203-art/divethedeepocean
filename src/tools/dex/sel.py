import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from common2 import *
S=load('presel.json'); D=load('taxa.json'); Wm=load('worms.json',{})
out=[]; import collections; c=collections.Counter(); unk=0
for i,g,p in S:
    w=Wm.get(D[i]['sci'])
    if w is None: unk+=1; continue
    if not isinstance(w,dict) or not (w['mar'] or (w['bra'] and not w['fre'])): continue
    if w.get('ter') and not w['mar']: continue
    o=D[i]['obs'] or 0
    if g=='other' and p>2 and o<300: continue
    if g in ('fish','crust') and p==3 and o<100: continue
    out.append([i,g,p]); c[g]+=1
save('sel.json',out); print('sel',len(out),'unchecked',unk,c)
