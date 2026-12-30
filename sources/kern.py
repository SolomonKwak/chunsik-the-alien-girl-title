# 영문 짝 자간. 똑바로 선 도형에서 같은 높이의 빈틈이 보통 짝(HU)보다 벌어지면 줄이고, 너무 붙으면 벌린다.
from shapely.geometry import LineString
from latin import L_
import ext
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
SC=8.2;SB=3.4;N=2*SB;CAP=15;LOW=4.5
U='ABCDEFGHIJKLMNOPQRSTUVWXYZÉÑÜ';P='.,-\'’"”‘“';D='0123456789'
_c={}
def prof(c):
    if c not in _c:
        g,w=ext.glyph(c);r=[]
        for y in range(-26,112,2):
            q=g.intersection(LineString([(-30,y+.5),(130,y+.5)]));r.append(None if q.is_empty else (q.bounds[0],q.bounds[2]))
        _c[c]=(g,w,r)
    return _c[c]
def pair(a,b):
    ga,wa,ra=prof(a);gb,wb,rb=prof(b)
    v=[wa+N+y[0]-x[1] for x,y in zip(ra,rb) if x and y]
    m=min(v) if v else 99
    if m<LOW:return round((LOW-m)*SC)
    if m<N+2:return 0
    from shapely import affinity
    k=min(m-N,CAP)
    while k>0 and ga.distance(affinity.translate(gb,wa+N-k,0))<5.5:k-=.5
    return -round(k*SC) if k>=1.5 else 0
CYR='АБГДЖЗИЙЛПФЦЧШЩЪЫЬЭЮЯЄҐТУРКОСЕМНВХІЇЎ'
def pairs(U=U,D=D):
    R={}
    for a in U+P+D:
        for b in U+P+D:
            if (a in D and b in D) or (a in P and b in P) or (a in D and b in U) or (a in U and b in D):continue
            k=pair(a,b)
            if k:R[a,b]=k
    return R
def add(f,extra=''):
    import unicodedata as ud
    cm=f.getBestCmap();R=pairs()
    # 악센트 글자는 밑글자와 같은 자간
    G={}
    for u,n in cm.items():
        c=chr(u);d=ud.normalize('NFD',c.upper())
        if (0xC0<=u<=0x24F or 0x1E00<=u<=0x1EFF) and d[0] in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ' and len(d)>1 and '\u031b' not in d and n!=cm[ord(d[0])]:G.setdefault(d[0],set()).add(n)
    done=set();L=[]
    g=lambda c:'['+' '.join([cm[ord(c)]]+sorted(G.get(c,())))+']' if c in G else cm[ord(c)]
    for (a,b),k in R.items():
        if a in 'ÉÑÜ' or b in 'ÉÑÜ':continue
        L.append(f' {"enum " if a in G or b in G else ""}pos {g(a)} {g(b)} {k};');done.add((cm[ord(a)],cm[ord(b)]))
    C=[c for c in CYR if ord(c) in cm]
    for (a,b),k in pairs(C and ''.join(C),'').items():
        q=(cm[ord(a)],cm[ord(b)])
        if q not in done:L.append(f' pos {q[0]} {q[1]} {k};');done.add(q)
    fea='languagesystem DFLT dflt;languagesystem latn dflt;languagesystem hang dflt;languagesystem cyrl dflt;languagesystem grek dflt;languagesystem kana dflt;languagesystem deva dflt;languagesystem dev2 dflt;\nfeature kern {\n'+'\n'.join(L)+'\n} kern;'
    fea=fea.replace('\nfeature kern','\n'+extra+'\nfeature kern',1);addOpenTypeFeaturesFromString(f,fea);print('자간 줄',len(L))
