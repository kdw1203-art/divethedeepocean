import re,difflib
CHO=['g','kk','n','d','tt','r','m','b','pp','s','ss','','j','jj','ch','k','t','p','h']
JUNG=['a','ae','ya','yae','eo','e','yeo','ye','o','wa','wae','oe','yo','u','wo','we','wi','yu','eu','ui','i']
JONG=['','k','k','ks','n','nj','nh','t','l','lk','lm','lb','ls','lt','lp','lh','m','p','ps','t','t','ng','t','t','k','t','p','t']
def rom(s):
    out=[]
    for ch in s:
        c=ord(ch)-0xAC00
        if 0<=c<11172:
            out.append(CHO[c//588]+JUNG[(c%588)//28]+JONG[c%28])
        elif ch.isalpha(): out.append(ch.lower())
    return ''.join(out)
def norm(s): 
    s=s.lower().replace('c','k').replace('ph','p').replace('th','t').replace('x','ks').replace('y','i').replace('q','k').replace('z','j').replace('f','p').replace('v','b').replace('w','u')
    s=s.replace('eo','o').replace('eu','u').replace('ae','e').replace('l','r')
    return re.sub(r'[^a-z]','',s)
def is_translit(ko,sci,en=''):
    r=norm(rom(ko))
    if not r: return False
    for target in [sci, sci.split()[0], sci.split()[-1], en]:
        t=norm(target or '')
        if not t: continue
        if difflib.SequenceMatcher(None,r,t).ratio()>=0.62: return True
    # long name with no typical Korean taxon suffix is suspicious
    return False
if __name__=='__main__':
    for ko,sci,en in [('아블렌네스 히안스','Ablennes hians',''),('물동갈치','Ablennes hians','Flat Needlefish'),('스파이니 랍스터','Panulirus','Spiny Lobster'),('바다거북','Chelonia mydas','Green Sea Turtle'),('크로모도리스 아나에','Chromodoris annae','')]:
        print(ko,is_translit(ko,sci,en))
