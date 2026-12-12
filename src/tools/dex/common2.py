import json,os,time,urllib.request,urllib.parse,urllib.error,re
# 작업 폴더(중간 자료)와 저장소 위치. 환경 변수로 바꿀 수 있어요.
W=os.environ.get('DEX_WORK','/tmp/dexwork'); os.makedirs(W,exist_ok=True)
REPO=os.environ.get('DTDO_ROOT') or os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
UA={'User-Agent':'DiveTheDeepOcean/1.0 (https://www.divedeepocean.com)'}
_last=[0.0]
def get(u,timeout=60,sleep=1.05,tries=4):
    for k in range(tries):
        dt=time.time()-_last[0]
        if dt<sleep: time.sleep(sleep-dt)
        _last[0]=time.time()
        try:
            with urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=timeout) as r: return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (429,500,502,503,504): time.sleep(20*(k+1)); continue
            return None
        except Exception: time.sleep(5*(k+1))
    return None
def inat(path,**q): return get('https://api.inaturalist.org/v1/'+path+('?'+urllib.parse.urlencode(q) if q else ''))
def load(n,d=None):
    try: return json.load(open(os.path.join(W,n),encoding='utf-8'))
    except Exception: return d
def save(n,o):
    t=os.path.join(W,n+'.tmp'); json.dump(o,open(t,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':')); os.replace(t,os.path.join(W,n))
GROUPS=[('Actinopterygii','fish'),('Elasmobranchii','shark'),('Holocephali','shark'),('Cheloniidae','turtle'),('Dermochelyidae','turtle'),('Cetacea','whale'),('Sirenia','whale'),('Pinnipedia','whale'),('Enhydra','whale'),('Cephalopoda','ceph'),('Nudibranchia','nudi'),('Sacoglossa','nudi'),('Aplysiida','nudi'),('Pleurobranchida','nudi'),('Cephalaspidea','nudi'),('Decapoda','crust'),('Stomatopoda','crust'),('Echinodermata','echi'),('Anthozoa','coral'),('Hydrozoa','coral'),('Scyphozoa','jelly'),('Cubozoa','jelly'),('Ctenophora','jelly'),('Siphonophorae','jelly'),('Physalia','jelly'),('Velella','jelly'),('Porpita','jelly'),('Hydrophiinae','other'),('Mollusca','other'),('Porifera','other'),('Tunicata','other'),('Annelida','other'),('Platyhelminthes','other'),('Bryozoa','other'),('Xiphosura','other')]
