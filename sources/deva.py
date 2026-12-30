# 타이틀체 데바나가리(힌디어·마라티어·네팔어). 윗선과 세로획을 로고의 굵기로 직접 그린다.
from shapely.geometry import LineString,Point
from latin import *
from ext import smooth
HL=18   # 윗선 두께
def st(spec,t):
    r=[]
    for s in spec.split(';'):
        if not s.strip():continue
        k,*v=s.split()
        if k=='c':x,y,R=map(float,v[0].split(','));r.append(Point(x,y).buffer(R));continue
        if k=='o':x,y,R=map(float,v[0].split(','));r.append(Point(x,y).buffer(R+t/2).difference(Point(x,y).buffer(R-t/2)));continue
        P=[tuple(map(float,x.split(','))) for x in v]
        if k=='s':P=smooth(P)
        r.append(LineString(P).buffer(t/2,cap_style=2,join_style=1 if k=='s' else 2,mitre_limit=2))
    return U(*r)
# 이름: (폭, 획, 세로획 오른쪽 여부, 굵기)
C={'क':(104,'l 50,8 50,94;s 44,40 24,31 11,46 18,66 44,60;s 54,48 76,34 94,50 82,76',0,18),'ख':(112,'s 6,31 34,29 36,44 12,56;l 10,52 42,86;s 86,42 60,36 50,54 62,72 86,64',1,17),
'ग':(84,'l 24,8 24,62;s 24,56 26,72 12,80 4,68',1,20),'घ':(90,'s 6,31 36,30 34,44 14,49;s 18,46 8,66 28,80 66,72',1,18),'ङ':(88,'l 44,8 44,28;s 64,34 22,34 24,52 52,52 60,68 44,85 12,78;c 76,54,9',0,17),
'च':(88,'l 4,38 66,38;s 28,38 20,62 38,78 66,66',1,19),'छ':(98,'s 4,31 34,30 32,44 14,49;s 18,46 10,70 34,86 66,80 80,58 62,42 48,56 62,68;l 76,8 76,46',0,16),
'ज':(96,'l 38,46 74,46;s 42,44 44,68 24,82 6,64',1,19),'झ':(112,'s 46,30 14,31 14,45 40,46 44,62 28,76 6,70;l 42,54 88,54',1,17),'ञ':(104,'s 4,36 32,32 36,56 8,72;l 34,50 80,50',1,18),
'ट':(82,'l 46,8 46,34;s 72,33 26,32 13,56 32,82 72,78',0,19),'ठ':(82,'l 42,8 42,36;o 42,62,23',0,19),'ड':(80,'l 46,8 46,30;s 68,32 22,32 20,50 48,52 62,66 44,85 8,78',0,18),'ढ':(82,'l 46,8 46,30;s 72,32 24,34 12,60 32,84 62,80 66,62 46,58',0,17),
'ण':(102,'l 14,8 14,52;s 14,46 18,64 36,66 46,50;l 46,8 46,56',1,19),'त':(86,'s 66,40 32,36 15,54 24,90',1,20),'थ':(98,'s 30,40 12,40 12,26 32,28 32,44 16,54;s 18,50 14,72 38,80 74,70',1,16),
'द':(80,'l 48,8 48,34;s 50,34 20,34 13,54 30,70 52,62;l 44,60 66,94',0,18),'ध':(100,'s 34,42 14,40 14,24 36,25 36,44 16,54;s 18,50 14,72 38,80 76,70',2,16),'न':(90,'c 17,56,14;l 14,52 70,52',1,20),
'प':(86,'l 15,8 15,48;s 15,44 20,66 42,68 66,62',1,20),'फ':(112,'l 14,8 14,48;s 14,44 18,64 34,66 52,60;l 56,8 56,94;s 60,48 82,36 100,52 88,76',0,18),'ब':(90,'s 70,42 30,36 13,55 30,76 70,70;l 22,42 62,70',1,16),
'भ':(102,'s 4,32 30,30 32,42 32,56;c 17,60,13;l 14,58 82,54',1,18),'म':(90,'l 18,8 18,56;c 16,60,13;l 14,54 70,54',1,19),'य':(88,'s 4,31 34,29 32,46 13,52 22,74 68,66',1,18),'र':(64,'s 4,32 38,28 42,42 14,54;l 12,50 48,92',0,20),
'ल':(108,'s 8,76 12,42 32,38 42,56 40,78;s 40,54 56,38 88,46',1,17),'व':(88,'s 68,42 30,36 13,55 30,76 68,68',1,20),'श':(104,'s 26,46 10,40 14,27 34,27 38,44 14,60;l 14,56 48,92',1,17),'ष':(88,'l 15,8 15,48;s 15,44 20,66 42,68 66,62;l 20,24 66,54',1,17),
'स':(104,'s 4,31 32,29 34,44 12,54;l 12,50 42,90;l 28,56 84,56',1,18),'ह':(80,'l 46,8 46,28;s 70,30 26,31 28,46 58,48 58,64 34,64;s 36,62 28,78 40,88 66,92',0,16),'ळ':(108,'s 54,54 30,32 12,52 28,74 54,54 78,32 96,52 80,74 60,64;l 54,8 54,40',0,17),
'अ':(116,'s 6,33 36,29 40,42 24,50;s 24,50 46,54 44,78 8,76;l 40,58 94,50',1,17),'इ':(78,'l 44,8 44,28;s 66,30 18,30 20,46 48,47 54,64 32,74 22,64;l 44,68 62,94',0,16),'उ':(78,'s 6,33 40,29 42,44 24,50;s 24,50 58,54 54,80 6,78',0,18),
'ए':(84,'l 14,8 14,46;s 14,42 20,60 40,59 58,46;l 62,8 62,48;l 28,58 62,95',0,18),'ऋ':(124,'l 14,8 14,50;s 14,46 24,68 54,62;l 60,8 60,94;s 64,40 88,30 96,46 76,54 94,64 86,86',0,16),
'क्ष':(100,'s 26,44 10,40 14,27 34,28 34,44 14,54;s 16,52 14,72 34,76 78,60;l 30,72 52,94',1,16),'ज्ञ':(104,'s 6,31 32,29 32,44 14,48 26,58 24,78 4,74;l 28,52 82,52',1,16),'त्र':(88,'l 4,38 68,38;l 68,46 14,86',1,18),'श्र':(98,'s 26,46 10,40 14,27 36,27 38,44 16,58;l 78,56 24,90',1,16),'त्त':(94,'l 4,36 74,36;s 74,58 34,52 18,64 24,92',1,17)}
DX=25 # 오른쪽 세로획 자리 폭
def head(W,a=0):return B(a if a else -.8,0,W+.8,HL)
def cons(c,half=False):
    W,s,d,t=C[c];g=st(s,t)
    if half:
        if d:W=W-DX+3;g=g.intersection(B(-9,-5,W-1,96))
        else:
            W={'क':80,'फ':86}[c];x={'क':59,'फ':65}[c];g=g.intersection(B(-9,-5,W-3,96))
    elif d:g=U(g,B(W-DX,0,W-4,94))
    g=g.intersection(B(0,0,W+4,94));g=U(*[p for p in(g.geoms if hasattr(g,'geoms') else [g]) if p.area>40])
    return U(g,head(W,44 if d==2 else 0)),W
def stem(c):W,s,d,t=C[c];return W-DX/2-2 if d else {'क':50,'फ':56}.get(c)
def rak(c):
    g,W=cons(c);x=stem(c)
    if x:return U(g,st(f'l {x},58 {x-38},86',13)),W
    m=W/2;return U(g,st(f'l {m-17},114 {m},99 {m+17},114',9)),W
bar=lambda W=29:(U(B(4,0,25,94),head(W)),W)
sl=lambda x:Q((x-26,-24),(x-9,-26),(x+9,2),(x-10,2))
candra=lambda x:Point(x,-22).buffer(18).difference(Point(x,-22).buffer(8)).intersection(B(x-30,-20,x+30,2))
MT={'े':lambda:sl(0),'ै':lambda:U(sl(6),sl(-15)),'ं':lambda:Point(0,-12).buffer(9.5),'ॅ':lambda:candra(0),'ँ':lambda:U(A.translate(candra(0),0,2),B(-6,-26,6,-16)),'reph':lambda:st('s 2,2 -12,-6 -8,-22 10,-20 14,-10',9),
'ें':lambda:U(sl(-4),Point(20,-13).buffer(9)),'ैं':lambda:U(sl(-2),sl(-22),Point(20,-13).buffer(9)),'र्ं':lambda:U(st('s -6,2 -20,-6 -16,-22 2,-20 6,-10',9),Point(22,-13).buffer(9))}
MB={'ु':lambda:st('s -18,103 -2,99 10,104 2,113 -12,111',8.5),'ू':lambda:st('s 18,102 0,99 -12,105 0,113 18,116',8.5),'ृ':lambda:st('s 8,98 -10,102 -6,113 12,112',8.5),'्':lambda:Q((-14,96),(-2,96),(16,116),(3,116)),'़':lambda:B(-7,98,7,111)}
DG={'०':'o 34,48,24','१':'s 44,40 26,46 14,34 26,18 46,24 50,44 36,64 56,92','२':'s 10,26 34,16 50,28 40,48 18,54;l 16,52 54,90','३':'s 12,18 44,14 46,34 24,42;s 24,42 54,46 50,68 28,70;l 30,66 56,92','४':'l 10,6 44,48;l 58,6 24,48;s 26,46 12,72 34,86 54,70 40,46','५':'l 14,6 14,36;s 14,32 24,54 48,42;l 50,6 50,94','६':'s 52,14 18,14 18,38 40,42;s 40,40 12,46 14,72 40,72;l 38,70 56,92','७':'s 32,40 46,30 32,16 12,34 20,70 46,82 62,62','८':'s 14,14 12,50 26,80 56,86','९':'s 40,34 24,38 16,24 30,12 46,24 44,46 18,52;l 22,50 52,90'}
def build(add,cm):
    """글자를 더하고 기능 문장을 돌려준다"""
    N={};top={};bot={}
    def put(n,g,W,cps=(),t=None,b=None):
        add(n,g,W,[ord(c) for c in cps],0);
        if t is not None:top[n]=t
        if b is not None:bot[n]=b
        return n
    nm=lambda c:'dv'+''.join('%04X'%ord(x) for x in c)
    lig={'क्ष','ज्ञ','त्र','श्र','त्त'};V='अइउएऋ'
    full=[];F=[]
    for c in C:
        g,W=cons(c);x=stem(c) or W/2+6
        N[c]=put(nm(c),g,W,c if len(c)==1 else '',x-2,W/2 if not C[c][2] else W/2+4)
    for c in 'कखगजडढफय':
        n=c+'़';g,W=cons(c);N[n]=put(nm(n),U(g,B(W/2-9,98,W/2+5,111)),W,chr({'क':0x958,'ख':0x959,'ग':0x95A,'ज':0x95B,'ड':0x95C,'ढ':0x95D,'फ':0x95E,'य':0x95F}[c]),top[N[c]],bot[N[c]]+18)
    base=[c for c in C if c not in V]
    for c in base:
        if C[c][2] or c in 'कफ':g,W=cons(c,True);N[c+'्']=put(nm(c)+'H',g,W,(),W/2,W/2)
    for c in 'कखगजफय':g,W=cons(c,True);N[c+'़्']=put(nm(c+'़')+'H',U(g,B(W/2-9,98,W/2+5,111)),W,(),W/2,W/2+16)
    for c in base:
        if len(c)==1 and c not in 'तशर':g,W=rak(c);N[c+'्र']=put(nm(c)+'R',g,W,(),top[N[c]],bot[N[c]]);
    # 다른 모음
    g,W=cons('अ');b,_=bar();N['आ']=put(nm('आ'),U(g,A.translate(b,W,0)),W+29,'आ',W+13,W/2)
    A_=N['आ'];ga=U(g,A.translate(b,W,0))
    for c,m in(('ओ','े'),('औ','ै'),('ऑ','ॅ')):N[c]=put(nm(c),U(ga,A.translate(MT[m](),W+13,0)),W+29,c,W+13,W/2)
    g,W=cons('ए');N['ऐ']=put(nm('ऐ'),U(g,A.translate(MT['े'](),58,0)),W,'ऐ',58,W/2);N['ऍ']=put(nm('ऍ'),U(g,A.translate(candra(50),0,0)),W,'ऍ',50,W/2)
    g,W=cons('इ');N['ई']=put(nm('ई'),U(g,A.translate(MT['reph'](),46,0)),W,'ई',46,W/2)
    g,W=cons('उ');N['ऊ']=put(nm('ऊ'),U(g,st('s 50,58 78,46 92,60 82,78',16),head(100)),100,'ऊ',56,40)
    # 붙는 모음
    b,W=bar();N['ा']=put(nm('ा'),b,W,'ा',13,13)
    for c,m in(('ो','े'),('ौ','ै'),('ॉ','ॅ')):N[c]=put(nm(c),U(b,A.translate(MT[m](),13,0)),W,c,30 if m!='ॅ' else 13,13)
    N['ि']=put(nm('ि'),U(b,st('s 14,4 18,-15 44,-20 72,-15 86,4',10)),W,'ि',72,13);N['ी']=put(nm('ी'),U(b,st('s 14,4 8,-16 -14,-21 -34,-16 -42,4',10)),W,'ी',30,13)
    N['ः']=put(nm('ः'),U(Point(16,42).buffer(11),Point(16,78).buffer(11)),32,'ः')
    N['।']=put(nm('।'),B(6,0,25,94),31,'।');N['॥']=put(nm('॥'),U(B(6,0,24,94),B(34,0,52,94)),58,'॥');N['ॐ']=None
    for i,c in enumerate('०१२३४५६७८९'):N[c]=put(nm(c),st(DG[c],18).intersection(B(0,0,70,94)),66,c)
    marks=[]
    def mk(k,f,cps,up):
        f=f.intersection(B(-90,-27,90,118))
        n=nm(k) if k!='reph' else 'dvReph';add(n,f,0,[ord(c) for c in cps],0);marks.append((n,up));N[k]=n
    for k,f in MT.items():mk(k,f(),k if len(k)==1 else '',True)
    for k,f in MB.items():mk(k,f(),k,False)
    SC=8.2;H94=94
    from jamo import SH
    X=lambda x,y:round((x+SH*(47-y))*SC);Y=lambda y:round((94-y)*SC-40)
    H=N['्'];ra=N['र'];L=[]
    nuk='\n'.join(f'  sub {N[c]} {N["़"]} by {N[c+"़"]};' for c in 'कखगजडढफय')
    akh='\n'.join(f'  sub {N[a]} {H} {N[b]} by {N[a+"्"+b]};' for a,b in('कष','जञ','तर','शर','तत'))
    half='\n'.join([f'  sub {N[c]} {H} by {N[c+"्"]};' for c in base if c+'्' in N]+[f'  sub {N[c+"़"]} {H} by {N[c+"़्"]};' for c in 'कखगजफय'])
    rk='\n'.join(f'  sub {N[c]} {H} {ra} by {N[c+"्र"]};' for c in base if c+'्र' in N)
    fea=f'''lookup dvN {{\n{nuk}\n}} dvN;\nlookup dvA {{\n{akh}\n}} dvA;\nlookup dvR {{\n  sub {ra} {H} by {N['reph']};\n}} dvR;\nlookup dvK {{\n{rk}\n}} dvK;\nlookup dvH {{\n{half}\n}} dvH;\nlookup dvM {{\n  sub {N['े']} {N['ं']} by {N['ें']};\n  sub {N['ै']} {N['ं']} by {N['ैं']};\n  sub {N['reph']} {N['ं']} by {N['र्ं']};\n}} dvM;\n'''
    for tag,lk in(('nukt','dvN'),('akhn','dvA'),('rphf','dvR'),('rkrf','dvK'),('half','dvH'),('abvs','dvM')):
        fea+=f'feature {tag} {{\n script deva; language dflt; lookup {lk};\n script dev2; language dflt; lookup {lk};\n}} {tag};\n'
    fea+=''.join(f'markClass {n} <anchor {X(0,0)} {Y(0)}> @TOP;\n' if u else f'markClass {n} <anchor {X(0,96)} {Y(96)}> @BOT;\n' for n,u in marks)
    ab='\n'.join(f'  pos base {n} <anchor {X(top[n],0)} {Y(0)}> mark @TOP;' for n in top);bl='\n'.join(f'  pos base {n} <anchor {X(bot[n],96)} {Y(96)}> mark @BOT;' for n in bot)
    if 0x25CC in cm:c0=cm[0x25CC];ab+=f'\n  pos base {c0} <anchor {X(50,0)} {Y(0)}> mark @TOP;';bl+=f'\n  pos base {c0} <anchor {X(50,96)} {Y(96)}> mark @BOT;'
    fea+=f'lookup dvT {{\n{ab}\n}} dvT;\nlookup dvB {{\n{bl}\n}} dvB;\n'
    for tag,lk in(('abvm','dvT'),('blwm','dvB')):fea+=f'feature {tag} {{\n script deva; language dflt; lookup {lk};\n script dev2; language dflt; lookup {lk};\n}} {tag};\n'
    ms=' '.join(n for n,_ in marks);fea+=f'table GDEF {{\n GlyphClassDef [{" ".join(sorted(set(top)|set(bot)))}],,[{ms}],;\n}} GDEF;\n'
    return fea
