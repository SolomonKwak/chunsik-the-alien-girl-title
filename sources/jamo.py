# 외계소녀춘식이 타이틀체 — 로고 원본(타이틀_블랙_마스터.svg)을 세워서 잰 단위(글자 높이 94)로 짠다. y는 아래로 증가.
from logo import pieces
from shapely.geometry import Polygon as Pg,box,Point,LineString
from shapely.ops import unary_union
from shapely import affinity as A
SH=.375;H=94;W=97;G=4.6;WN=100;WD=122  # 글자 폭은 두 가지뿐: 보통 100 · 쌍자음 첫소리 122
U=lambda *a:unary_union([x for x in a if x is not None and not x.is_empty])
def B(x0,y0,x1,y1):return box(min(x0,x1),min(y0,y1),max(x0,x1),max(y0,y1))
def P(b,pts):
    x0,y0,x1,y1=b;return Pg([(x0+(x1-x0)*x,y0+(y1-y0)*y) for x,y in pts])
def fit(g,b,src=None):
    s=src or g.bounds;x0,y0,x1,y1=b
    g=A.translate(g,-s[0],-s[1]);g=A.scale(g,(x1-x0)/(s[2]-s[0]),(y1-y0)/(s[3]-s[1]),origin=(0,0));return A.translate(g,x0,y0)
_L=pieces('logo.svg')
Lg=[A.affine_transform(g,[1,SH,0,1,0,0]).simplify(.04) for k,g in _L]
Lg=[A.translate(g,0,-19) for g in Lg]
# 원본 부품: 3=외계인+ㅗ, 18·19=눈, 4=美
AL=Lg[3];EYES=U(Lg[18],Lg[19]);MI=Lg[4]
hx0,hx1=43.2+0,0
def _head():
    b=AL.bounds;h=AL.intersection(box(b[0],b[1],b[2],60.4));return h
HD=_head()
def rr(b,rx,ry):
    x0,y0,x1,y1=b;rx=min(rx,(x1-x0)/2-.01);ry=min(ry,(y1-y0)/2-.01)
    g=box(0,0,(x1-x0)/rx,(y1-y0)/ry).buffer(-1,join_style=2).buffer(1,quad_segs=14)
    return A.translate(A.scale(g,rx,ry,origin=(0,0)),x0,y0)
def split(b,g=G):
    x0,y0,x1,y1=b;m=(x0+x1)/2;return (x0,y0,m-g/2,y1),(m+g/2,y0,x1,y1)
def sv(b,k=.44,mx=29):return min(mx,(b[2]-b[0])*k)
# ── 자음. m: 'V'(세로모음 앞) 'H'(가로모음 위) 'F'(받침)
def bars(b,n,g=None):
    x0,y0,x1,y1=b;h=y1-y0;g=g or max(4.6,min(7,h*.115));t=(h-g*(n-1))/n;return [(y0+i*(t+g),y0+i*(t+g)+t) for i in range(n)]
def giyeok(b,m):
    x0,y0,x1,y1=b;w,h=x1-x0,y1-y0
    if m=='V':
        t=min(27,h*.36)/h;lx=min(29,w*.62)/w
        return P(b,[(0,0),(1,0),(1,t*.9),(.93,.52),(.04+lx+.10,1),(.02,1),(1-lx-.06,.52),(1-lx+.02,t),(0,t)])
    t=min(25,h*.46);v=sv(b,.36);return U(B(x0,y0,x1,y0+t),B(x1-v,y0,x1,y1))
def kieuk(b,m):
    x0,y0,x1,y1=b;w,h=x1-x0,y1-y0
    if m=='V':
        g=giyeok(b,m);t=min(27,h*.36);t2=min(22,h*.27);t=min(t,h*.30)
        gg=max(3.4,h*.07);k=P(b,[(0,0),(1,0),(1,.27),(.93,.52),(.70,1),(.06,1),(.40,.60),(.0,.60)])
        k=giyeok(b,m).difference(B(x0-1,y0+t,x0+w*.52,y0+t+gg));bar=B(x0,y0+t+gg,x0+w*.80,y0+t+gg+t2)
        cut=B(x0-1,y0+t,x0+w*.56,y0+t+gg);return U(k,bar.intersection(P(b,[(0,0),(1,0),(1,.3),(.93,.52),(.80,.8),(0,.8)]))).difference(cut)
    a,c=bars((x0,y0,x1,y1-h*.16),2);v=sv(b,.34);return U(B(x0,a[0],x1,a[1]),B(x0,c[0],x1,c[1]),B(x1-v,y0,x1,y1))
def nieun(b,m):
    x0,y0,x1,y1=b;h=y1-y0;t=min(24,h*.52 if m!='V' else h*.34);v=sv(b,.5 if m=='V' else .34);return U(B(x0,y0,x0+v,y1),B(x0,y1-t,x1,y1))
def digeut(b,m):
    x0,y0,x1,y1=b;h=y1-y0;g=max(5.4,min(h*.32,h-2*22));t=(h-g)/2;v=sv(b,.5 if m=='V' else .34);return U(B(x0,y0,x1,y0+t),B(x0,y0,x0+v,y1),B(x0,y1-t,x1,y1))
def tieut(b,m):
    x0,y0,x1,y1=b;v=sv(b,.42 if m=='V' else .32);return U(B(x0,y0,x0+v,y1),*[B(x0,a,x1,c) for a,c in bars(b,3)])
def rieul(b,m):
    x0,y0,x1,y1=b;r=bars(b,3);v=sv(b,.42 if m=='V' else .30)
    return U(*[B(x0,a,x1,c) for a,c in r],B(x1-v,r[0][0],x1,r[1][1]),B(x0,r[1][0],x0+v,r[2][1]))
def mieum(b,m):
    x0,y0,x1,y1=b;w,h=x1-x0,y1-y0
    cw=max(7,min(w*.30,w-2*27));ch=max(6,h-2*min(24,h*.36));cx,cy=(x0+x1)/2,(y0+y1)/2
    return box(*b).difference(B(cx-cw/2,cy-ch/2,cx+cw/2,cy+ch/2))
def bieup(b,m):
    x0,y0,x1,y1=b;w,h=x1-x0,y1-y0;cw=max(min(10,w*.24),min(w*.28,w-2*27));v=(w-cw)/2
    n=max(6,h*(.27 if m=='V' else .24));t=(h-n)*.40;hole=max(5,(h-n)*.22);t=(h-n-hole)/2
    return U(B(x0,y0,x0+v,y1),B(x1-v,y0,x1,y1),B(x0,y0+n,x1,y0+n+t),B(x0,y1-t,x1,y1))
S_D=[(.27,0),(.70,0),(.62,.33),(.80,.35),(.97,.78),(1,1),(.68,1),(.545,.66),(.505,.66),(.36,1),(0,1)]
S_V=[(.264,0),(.755,0),(.654,.346),(.812,.35),(.992,.778),(1,1),(.646,1),(.54,.729),(.529,.729),(.441,1),(0,1)]
S_H=[(.297,0),(.629,0),(.546,.333),(.724,.34),(1,1),(.658,1),(.483,.612),(.347,1),(0,1)]
def siot(b,m):return P(b,S_V if (b[2]-b[0])<(b[3]-b[1])*1.45 else S_H)
def jieut(b,m,top=None):
    x0,y0,x1,y1=b;w,h=x1-x0,y1-y0;t=min(24,h*.34)
    n=w<h*1.2
    leg=[(.30,0),(.72,0),(.70,.12),(1,1),(.63,1),(.505,.52),(.37,1),(0,1)] if n else [(.34,0),(.66,0),(.64,.14),(1,1),(.655,1),(.5,.52),(.345,1),(0,1)]
    return U(B(x0+w*.02,y0,x1-w*.02,y0+t),P((x0,y0+t-.5,x1,y1),leg))
def mi(b):
    x0,y0,x1,y1=b;w,h=x1-x0,y1-y0;g=max(3.2,min(4.6,h*.045));hn=max(4.5,h*.085);ft=h*.25;t=(h-hn-ft-g*4)/4
    X=lambda f:x0+w*f
    o=[Pg([(X(.17),y0+1.6),(X(.38),y0),(X(.47),y0+hn+1),(X(.27),y0+hn+1)]),Pg([(X(.62),y0),(X(.83),y0+1.6),(X(.73),y0+hn+1),(X(.53),y0+hn+1)])]
    y=y0+hn
    for i,(a,c) in enumerate(((.03,.97),(.09,.91),(0,1),(.04,.96))):
        o.append(B(X(a),y,X(c),y+t));y+=t+g
    sp=max(.24,min(.34,9.5/w));o.append(B(X(.5-sp/2),y0+hn+1,X(.5+sp/2),y+2))
    y-=g
    o.append(Pg([(X(.30),y-1),(X(.70),y-1),(X(.80),y+ft*.30+g*.5),(X(1),y+ft*.55),(X(.95),y1),(X(.74),y1),(X(.5),y1-ft*.42),(X(.26),y1),(X(.05),y1),(X(0),y+ft*.55),(X(.20),y+ft*.30+g*.5)]))
    return U(*o)
def chieut(b,m):
    x0,y0,x1,y1=b;w,h=x1-x0,y1-y0;t=h*.20;return U(B(x0+w*.33,y0,x1-w*.33,y0+t+.5),jieut((x0,y0+t,x1,y1),m))
def pieup(b,m):
    x0,y0,x1,y1=b;w,h=x1-x0,y1-y0;g=max(6,h-2*min(25,h*.36));t=(h-g)/2
    cw=max(6,w*.15);v=min(24,(w*.86-cw)/2-1.5);cx=(x0+x1)/2
    return U(B(x0,y0,x1,y0+t),B(x0,y1-t,x1,y1),B(cx-cw/2-v,y0,cx-cw/2,y1),B(cx+cw/2,y0,cx+cw/2+v,y1))
def ring(b):
    x0,y0,x1,y1=b;w,h=x1-x0,y1-y0;tall=h>w
    r=min(w,h)*.5;o=rr(b,min(w*.5,32,h*.86),min(h*.5,30))
    if tall:cw=max(8,min(w*.24,13));ch=h*.50;c=rr(((x0+x1-cw)/2,(y0+y1-ch)/2,(x0+x1+cw)/2,(y0+y1+ch)/2),cw/2,cw/2)
    else:ch=max(6.4,min(h*.26,13));cw=w*.42;c=rr(((x0+x1-cw)/2,(y0+y1-ch)/2,(x0+x1+cw)/2,(y0+y1+ch)/2),ch/2,ch/2)
    return o.difference(c)
def alien(b,ant=True):
    x0,y0,x1,y1=b;w,h=x1-x0,y1-y0
    hb=HD.bounds;top=-2.4   # 머리 꼭대기(원본)
    head=fit(HD.intersection(box(-99,top+4.4,999,999)).union(rr((hb[0]+5.2,top,hb[2]-4.9,60.4),30,22)).intersection(box(43,-9,107,999)),b,(43.2,-2.6,106.8,60.2)) if 0 else None
    # 머리 = 원본과 같은 둥근 틀(로고 63.6×60 · 위가 넓은 달걀꼴)
    head=rr(b,min(w*.42,27,h*.62),min(h*.42,26))
    if h>w*1.2:
        k0=min(.24,.30*(h/w-1.1));cx=(x0+x1)/2;ym=y0+h*.42
        head=Pg([(cx+(px-cx)*(1-k0*max(0,(py-ym)/(y1-ym))**1.4),py) for px,py in head.segmentize(2).exterior.coords])
    kx=min(1.15,w/63.6);ky=min(1.35,h/60);ew,eh=22.2*kx,24*ky
    if ew*2+3.4>w-6:ew=(w-9.4)/2
    cx=(x0+x1)/2;ey=y0+h*(.42 if h<75 else .34)-0
    es=[]
    for i,e in enumerate((Lg[18],Lg[19])):
        gap=max(3.4,8.4*kx);ex=cx-gap/2-ew if i==0 else cx+gap/2
        es.append(fit(e,(ex,ey-eh*.35,ex+ew,ey+eh*.65)))
    g=head.difference(U(*es))
    if ant:
        k=max(.62,min(1,w/63.6));r=8.0*k
        for s in(-1,1):
            bx=cx+s*w*.30;tx=cx+s*min(w*.46,28.6)
            g=U(g,Pg([(bx-3.3*k,y0+6),(bx+3.3*k,y0+6),(tx+2.6*k,y0-10*k),(tx-2.6*k,y0-10*k)]),A.translate(Point(0,0).buffer(r,20),tx,y0-10.5*k))
    return g
def ieung(b,m):return ring(b)
def hieut(b,m):
    x0,y0,x1,y1=b;w,h=x1-x0,y1-y0;g=max(3.8,h*.055);t1=h*(.13 if h<60 else .12);t2=h*(.19 if h<60 else .17)
    y=y0+t1+t2+g;return U(B(x0+w*.28,y0,x1-w*.28,y0+t1+.5),B(x0,y0+t1,x1,y0+t1+t2),ring((x0+w*.02,y,x1-w*.02,y1)))
F1=dict(zip('ㄱㄴㄷㄹㅁㅂㅅㅇㅈㅊㅋㅌㅍㅎ',(giyeok,nieun,digeut,rieul,mieum,bieup,siot,ieung,jieut,chieut,kieuk,tieut,pieup,hieut)))
DBL=dict(zip('ㄲㄸㅃㅆㅉ','ㄱㄷㅂㅅㅈ'));CL={'ㄳ':'ㄱㅅ','ㄵ':'ㄴㅈ','ㄶ':'ㄴㅎ','ㄺ':'ㄹㄱ','ㄻ':'ㄹㅁ','ㄼ':'ㄹㅂ','ㄽ':'ㄹㅅ','ㄾ':'ㄹㅌ','ㄿ':'ㄹㅍ','ㅀ':'ㄹㅎ','ㅄ':'ㅂㅅ'}
def cons(c,b,m):
    if c=='ㅆ':
        l,r=split(b,4);return U(P(l,S_D),P(r,S_D))
    if c in DBL or c in CL:
        a=DBL[c]*2 if c in DBL else CL[c];l,r=split(b,5.4 if c not in 'ㅆㅉ' else 4)
        return U(cons(a[0],l,m),cons(a[1],r,m))
    return F1[c](b,m)
# ── 모음
CHO='ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ';JUNG='ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ';JONG=['']+list('ㄱㄲㄳㄴㄵㄶㄷㄹㄺㄻㄼㄽㄾㄿㅀㅁㅂㅄㅅㅆㅇㅈㅊㅋㅌㅍㅎ')
CV={'ㅘ':('ㅗ','ㅏ'),'ㅙ':('ㅗ','ㅐ'),'ㅚ':('ㅗ','ㅣ'),'ㅝ':('ㅜ','ㅓ'),'ㅞ':('ㅜ','ㅔ'),'ㅟ':('ㅜ','ㅣ'),'ㅢ':('ㅡ','ㅣ')}
def vv(v,x1,y0,y1,heavy=True,s=1):
    """세로모음을 오른쪽 끝 x1에 맞춰 그린다 → (도형, 왼쪽 끝, 곁줄기가 있는 왼쪽 범위)"""
    h=y1-y0;S=(29 if heavy else 24)*s;D=(21.5 if heavy else 18.5)*s;T=(13 if heavy else 10)*s
    th=min(21,h*.24);mid=y0+h*.46
    def tick(xa,xb,n):
        if n==1:return [B(xa,mid-th/2,xb,mid+th/2)]
        t=min(21,h*.235);g=max(4,h*.07);c=y0+h*.45;return [B(xa,c-g/2-t,xb,c-g/2),B(xa,c+g/2,xb,c+g/2+t)]
    n=2 if v in 'ㅑㅒㅕㅖ' else 1
    if v=='ㅣ':return B(x1-S,y0,x1,y1),x1-S
    if v in 'ㅏㅑ':return U(B(x1-T-S,y0,x1-T,y1),*tick(x1-T-1,x1,n)),x1-T-S
    if v in 'ㅓㅕ':return U(B(x1-S,y0,x1,y1),*tick(x1-S-T,x1-S+1,n)),x1-S-T
    if v in 'ㅐㅒ':
        g=8.5*s;return U(B(x1-D,y0,x1,y1),B(x1-2*D-g,y0,x1-D-g,y1),*tick(x1-D-g-1,x1-D+1,n)),x1-2*D-g
    g=4.6;T*=.9;return U(B(x1-D,y0,x1,y1),B(x1-2*D-g,y0,x1-D-g,y1),*tick(x1-2*D-g-T,x1-2*D-g+1,n)),x1-2*D-g-T
def hv(v,x0,x1,y0,y1,fin,neck=None,up=5.4):
    w=x1-x0;cx=neck if neck is not None else (x0+x1)/2;h=y1-y0;st=min(30 if w<=WN else 34,w*.30)
    if v=='ㅡ':return B(x0,y0+(0 if h<27 else h-26),x1,y1)
    k=h*(.25 if not fin else .34)
    if v in 'ㅗㅛ':
        bar=B(x0,y0+k,x1,y1)
        if v=='ㅗ':return U(bar,B(cx-st/2,y0-up,cx+st/2,y0+k+1))
        s2=min(22,w*.24);g=max(5,w*.10);return U(bar,B(cx-g/2-s2,y0-up,cx-g/2,y0+k+1),B(cx+g/2,y0-up,cx+g/2+s2,y0+k+1))
    k=h*(.54 if not fin else .60);bar=B(x0,y0,x1,y0+k)
    if v=='ㅜ':return U(bar,B(cx-st/2,y0+k-1,cx+st/2,y1))
    s2=min(22,w*.24);g=max(5,w*.10);return U(bar,B(cx-g/2-s2,y0+k-1,cx-g/2,y1),B(cx+g/2,y0+k-1,cx+g/2+s2,y1))

def syl0(ch,plain=False):
    i=ord(ch)-0xAC00;c,v,f=CHO[i//588],JUNG[i%588//28],JONG[i%28]
    I=lambda b,m:(ring(b) if plain and c=='ㅇ' else cons(c,b,m))
    dbl=c in DBL;W=WD if dbl else WN
    up=.4 if c in 'ㄱㅋㄲㅆㅉㅃㄸ' else 5.4
    if v in 'ㅗㅛㅜㅠㅡ':
        if f:
            y1={'ㅡ':40,'ㅜ':35.5,'ㅠ':35.5}.get(v,35.5);vb=(y1+G,y1+G+(14.5 if v=='ㅡ' else 20.5));fy=vb[1]+(G if v in 'ㅗㅛㅡ' else 3.6)
            o=[I((3,0,W-3,y1),'H'),hv(v,0,W,vb[0],vb[1],1,up=up),cons(f,(2,fy,W-2,H),'F')]
        else:
            y1={'ㅡ':64,'ㅜ':49,'ㅠ':49}.get(v,56);o=[I((2,0,W-2,y1),'H'),hv(v,0,W,y1+G,H,0,up=up)]
        return U(*o),W
    if v in CV:
        a,b=CV[v];yb=57 if f else H
        s={'ㅣ':1,'ㅏ':.86,'ㅓ':.84,'ㅐ':.80,'ㅔ':.80}[b]
        vb,xl=vv(b,W,0,yb,heavy=not f and b=='ㅣ',s=s if b!='ㅣ' else .95)
        xr=xl-G
        iy=31.5 if f else (56 if a=='ㅗ' else 60 if a=='ㅡ' else 52)
        ini=I((0,0,xr,iy),'H' if xr>iy*.9 else 'V')
        o=[ini,hv(a,0,xr,iy+G,yb,f or 0,up=up),vb]
    else:
        yb=56 if f else H
        vb,xl=vv(v,W,0,yb,heavy=not f or v=='ㅣ',s=(.90 if f else .84) if v in 'ㅐㅒㅔㅖ' else .92 if dbl else 1)
        o=[I((0,0,xl-G,yb),'V'),vb]
    if f:o.append(cons(f,(2,yb+G,W-2,H),'F'))
    return U(*o),W
# 타이틀에 실제로 있는 글자는 로고 원본 윤곽을 그대로 쓴다
def _grp(ix,holes=()):
    g=U(*[Lg[i].buffer(0) for i in ix]);
    if holes:g=g.difference(U(*[Lg[i].buffer(0) for i in holes]))
    return g
ORG={'외':((3,9),(18,19)),'계':((1,12),(16,)),'소':((0,),()),'녀':((6,5),()),'춘':((4,13,11),()),'식':((10,14,8),())}
_c={}
def syl(ch,plain=False):
    """→ (세운 도형, 폭). 왼쪽 끝 0 기준"""
    if ch in _c and not plain:return _c[ch]
    if ch in ORG and not plain:
        g=_grp(*ORG[ch])
        # 로고 원본을 같은 상자(폭 100 · 높이 94)에 맞춘다. 「외」는 더듬이와 꼬리만 상자 밖으로 나간다
        if ch=='외':x0,y0,x1,y1=43.2,0,152,94
        else:x0,y0,x1,y1=g.bounds
        t=0
        g=A.translate(g,-x0,-y0);g=A.scale(g,WN/(x1-x0),(94-t)/(y1-y0),origin=(0,0));r=(A.translate(g,0,t),WN)
    else:r=syl0(ch,plain)
    if not plain:_c[ch]=r
    return r
