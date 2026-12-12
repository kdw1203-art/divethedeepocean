import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from common2 import *
G=load('groups.json'); TAXA=','.join(G)
R={'anilao':(13.76,120.92,25),'cebu':(10.3,123.7,110),'bohol':(9.65,123.85,50),'raja':(-0.6,130.6,150),'bali':(-8.45,115.4,80),'komodo':(-8.6,119.55,60),
 'okinawa':(26.4,127.6,250),'jeju':(33.35,126.55,60),'korea_e':(36.8,129.6,160),'redsea':(25.5,34.8,700),'maldives':(4.0,73.4,450),'similan':(8.65,97.65,120),
 'sipadan':(4.2,118.6,80),'gbr':(-17.5,146.5,600),'saipan':(15.2,145.75,60),'palau':(7.35,134.45,60),'hawaii':(20.6,-157.5,400),
 'japan':(34.3,136.5,420),'taiwan':(23.6,121.0,250),'thai_g':(10.0,100.0,150),'vietnam':(12.3,109.3,260),'aus_e':(-31.5,152.8,450),'aus_w':(-24.0,113.8,500),'aus_s':(-37.5,142.0,550),
 'png':(-6.5,149.0,600),'newcal':(-21.8,166.0,300),'tahiti':(-17.0,-148.0,600),'eafrica':(-5.0,39.5,500),'safrica':(-32.0,25.0,950),'med':(39.5,12.0,1400),
 'caribbean':(16.0,-75.0,1500),'florida':(25.5,-80.6,250),'mexico_p':(24.5,-110.5,400),'california':(34.0,-119.0,350),'pnw':(48.6,-123.8,350),'galapagos':(-0.6,-90.5,250)}
OUT=load('regions.json',{})
def sc(pages,**ex):
    ids={}
    for p in range(1,pages+1):
        d=inat('observations/species_counts',quality_grade='research',taxon_id=TAXA,per_page=500,page=p,**ex)
        Rr=(d or {}).get('results',[])
        for r in Rr:
            t=r.get('taxon') or {}
            if t.get('rank')=='species': ids[str(t['id'])]=r.get('count',0)
        if len(Rr)<500: break
    return ids
for k,(la,lo,rad) in R.items():
    if k in OUT: continue
    OUT[k]=sc(6,lat=la,lng=lo,radius=rad); save('regions.json',OUT); print(k,len(OUT[k]),flush=True)
L=load('lists.json',{})
if 'kr' not in L: L['kr']=sc(12,place_id=6891); save('lists.json',L); print('kr',len(L['kr']),flush=True)
if 'world' not in L: L['world']=sc(20); save('lists.json',L); print('world',len(L['world']),flush=True)
print('done')
