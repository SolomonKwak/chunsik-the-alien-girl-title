# 타이틀체 확장 글자. 모두 로고의 블록 획(높이 94, 굵은 세로획, 좁은 틈)으로 직접 그린다.
import unicodedata as ud,math
from shapely.geometry import LineString,Point
from latin import *
import latin
L=lambda c:latin.L_(c)
w=64;q=w-S
mir=lambda g,W:A.scale(g,-1,1,origin=(W/2,47))
def over(g,s,gap=4.5):return g.difference(s.buffer(gap,join_style=2)).union(s)
def soft():return U(B(0,0,S,94),R(0,36,w,94,18),B(0,36,24,94)).difference(B(S,56,39,74))
def ring_o():return L('O')[0]
def hk():return R(-23,0,20,60,14).intersection(B(-24,0,16,38)).difference(B(-6,22,0,39))   # ɓ ɗ ƙ ƴ 의 갈고리
CY={
'Б':lambda:(U(soft(),B(0,0,57,25)),w),'Г':lambda:(U(B(0,0,S,94),B(0,0,56,26)),54),'Ґ':lambda:(U(B(0,0,S,94),B(0,0,58,26),B(35,-13,58,10)),57),
'Д':lambda:(U(Q((20,0),(68,0),(68,70),(8,70)),B(0,64,78,81),B(0,64,22,96),B(56,64,78,96)).difference(Q((37,24),(41,24),(41,56),(32,56))),78),
'Ж':lambda:(U(B(38,0,64,94),*[f(Q((40,38),(29,0),(-2,0),(15,46),(-3,94),(28,94),(40,58))) for f in(lambda g:g,lambda g:mir(g,102))]),102),
'З':lambda:L('3'),'И':lambda:(mir(L('N')[0],69),69),'Л':lambda:(U(B(42,0,70,94),Q((14,0),(70,0),(70,24),(38,24),(28,94),(-2,94))),70),
'П':lambda:(U(B(0,0,S,94),B(q,0,w,94),B(0,0,w,26)),w),'Ф':lambda:(U(R(0,12,90,82,26),B(31,0,59,94)).difference(U(slit(25,35,59,8),slit(65,35,59,8))),90),
'Ц':lambda:(U(B(0,0,S,94),B(q,0,w,94),B(0,68,w,94),B(56,68,76,109)),75),'Ч':lambda:(U(B(q,0,w,94),B(0,0,w,36),R(0,4,w,62,20)).difference(B(S,-1,q,36)),w),
'Ш':lambda:(U(B(0,0,25,94),B(34,0,59,94),B(68,0,93,94),B(0,69,93,94)),93),'Щ':lambda:(U(B(0,0,25,94),B(34,0,59,94),B(68,0,93,94),B(0,69,93,94),B(84,69,104,109)),103),
'Ь':lambda:(soft(),w),'Ъ':lambda:(U(A.translate(soft(),17,0),B(0,0,40,25)),81),'Ы':lambda:(U(soft(),B(73,0,100,94)),100),
'Є':lambda:(R(0,0,w,94).difference(U(slit(w/2,24,70,10),B(w/2,31,w+2,63))).union(B(20,41,52,54)),w),'Э':lambda:(mir(CY['Є']()[0],w),w),
'Ю':lambda:(U(B(0,0,27,94),B(20,35,50,59),A.translate(ring_o(),36,0)),102),'Я':lambda:(mir(L('R')[0],66),66),
'Љ':lambda:(U(CY['Л']()[0],A.translate(soft(),43,0)),107),'Њ':lambda:(U(L('H')[0],A.translate(soft(),37,0)),101),
'Ћ':lambda:(U(B(0,0,60,24),B(13,0,40,94),R(13,36,78,140,20).intersection(B(0,0,90,94))).difference(B(40,60,51,95)),78),
'Ђ':lambda:(U(CY['Ћ']()[0],R(44,70,78,112,14).difference(B(43,60,51,95))),78),'Џ':lambda:(U(B(0,0,S,94),B(q,0,w,94),B(0,68,w,94),B(22,80,42,109)),w),
'Қ':lambda:(U(L('K')[0],B(52,76,73,109)),70),'Ң':lambda:(U(L('H')[0],B(50,70,73,109)),71),'Ғ':lambda:(over(CY['Г']()[0],B(-8,42,46,57)),54),'Ұ':lambda:(over(L('Y')[0],B(6,60,64,73)),70),
'Һ':lambda:(A.rotate(CY['Ч']()[0],180,origin=(w/2,47)),w),'Ə':lambda:(R(0,0,w,94).difference(U(slit(w/2,24,70,10),B(-2,25,w/2,39))).union(B(24,49,42,60)),w),'Ө':lambda:(U(ring_o(),B(22,40,44,54)),w+2),
'Δ':lambda:(Q((22,0),(56,0),(80,94),(-2,94)).difference(Q((37,34),(41,34),(49,70),(29,70))),78),'Λ':lambda:(Q((16,0),(54,0),(72,94),(43,94),(35,34),(27,94),(-2,94)),70),
'Ξ':lambda:(U(B(0,0,62,26),B(6,34,56,60),B(0,68,62,94)),62),'Σ':lambda:(U(B(0,0,60,25),B(0,69,60,94),Q((0,0),(28,0),(47,47),(28,94),(0,94),(17,47))),60),
'Ψ':lambda:(U(B(32,0,60,94),B(0,0,92,36),R(0,10,92,66,24)).difference(U(B(25,-1,32,40),B(60,-1,67,40))),92),
'Ω':lambda:(U(R(1,0,81,76,30),B(-3,72,36,94),B(46,72,85,94)).difference(U(slit(41,24,60,10),B(36,56,46,95),Q((0,54),(-4,72),(7,72)),Q((82,54),(86,72),(75,72)))),82),
'Æ':lambda:(Q((20,0),(94,0),(94,26),(66,26),(66,34),(90,34),(90,60),(66,60),(66,68),(94,68),(94,94),(39,94),(39,78),(27.5,78),(25,94),(-2,94)).difference(Q((33.4,28),(39,28),(39,57),(30,57))),94),
'Œ':lambda:(U(ring_o(),A.translate(L('E')[0],45,0)),101),'Ø':lambda:(over(ring_o(),Q((52,-9),(68,-9),(14,103),(-2,103)),3.5),66),'Đ':lambda:(U(L('D')[0],B(-9,39,42,55)),w),
'Þ':lambda:(U(B(0,0,S,94),R(0,16,w,78,20),B(0,16,24,78)).difference(B(S,38,39,56)),w),
'ẞ':lambda:(U(R(0,0,59,60,24),R(18,40,w,94,20),B(0,28,S,94)).difference(U(slit(32,24,110,9),Q((66,40),(66,53),(54,46.5)))),w),
'Ł':lambda:(over(L('L')[0],Q((-9,54),(44,32),(44,46),(-9,68)),3.5),54),'Ħ':lambda:(over(L('H')[0],B(-7,13,71,24),3.5),w),'Ŧ':lambda:(over(L('T')[0],B(6,46,58,58),3.5),64),
'Ҷ':lambda:(U(CY['Ч']()[0],B(50,76,73,109)),71),'Ҳ':lambda:(U(L('X')[0],B(54,78,80,109)),77),'Җ':lambda:(U(CY['Ж']()[0],B(86,78,110,109)),107),
'Ҙ':lambda:(U(L('3')[0],B(21,88,41,110)),61),'Ҫ':lambda:(U(L('C')[0],B(22,88,42,110)),w),'Ҡ':lambda:(U(A.translate(L('K')[0],15,0),B(0,0,38,24)),83),
'Ҝ':lambda:(U(B(0,0,S,94),B(20,40,58,54),B(35,22,45,72),A.translate(L('K')[0].intersection(B(S,-1,99,95)),25,0)),93),
'Ҹ':lambda:(U(B(52,0,79,94),B(0,0,79,36),R(0,4,79,62,20),B(35,20,44,76)).difference(U(B(S,-1,35,36),B(44,-1,52,36))),79),
'Ҥ':lambda:(U(L('H')[0],B(q,0,94,25)),92),'Ҕ':lambda:(U(B(0,0,S,94),B(0,0,56,24),R(0,36,62,113,20).difference(U(B(S,62,35,97),B(-1,94,24,114)))),62),
'Ѣ':lambda:(U(soft(),B(-13,9,44,25)),w),'Ѫ':lambda:(U(Q((0,0),(88,0),(58,46),(30,46)),R(0,42,88,130,24).intersection(B(-1,0,99,94))).difference(U(Q((36,21),(52,21),(46,31),(42,31)),B(24,68,32,95),B(56,68,64,95))),88),
'Ɛ':lambda:(mir(L('3')[0],61),61),'Ɔ':lambda:(mir(L('C')[0],w),w),'Ɲ':lambda:(U(L('N')[0],B(0,80,25,100),R(-16,84,25,110,10)),69),
'Ɓ':lambda:(U(L('B')[0],hk()),w),'Ɗ':lambda:(U(L('D')[0],hk()),w),'Ƙ':lambda:(U(L('K')[0],A.translate(mir(hk(),0),66,0)),70),'Ƴ':lambda:(U(L('Y')[0],A.translate(mir(hk(),0),70,0)),70),
'Ǥ':lambda:(U(L('G')[0],B(58,59,80,71)),w),'Ӊ':lambda:(U(L('H')[0],Q((46,74),(64,74),(75,80),(64,110),(44,110))),70),'Ŋ':lambda:(U(L('N')[0],B(43,80,69,100),R(30,84,69,110,10)),69),'Ĳ':lambda:(U(B(0,0,29,94),A.translate(L('J')[0],36,0)),89),
}
SAME=dict(zip('АВЕКМНОРСТУХІЈЅҮ','ABEKMHOPCTYXIJSY'));SAME.update(zip('ΑΒΕΖΗΙΚΜΝΟΡΤΥΧ','ABEZHIKMNOPTYX'));SAME.update({'Γ':'Г','Θ':'Ө','Π':'П','Φ':'Ф','Ð':'Đ','Ɖ':'Đ','Ә':'Ə','Ӏ':'I','Ӕ':'Æ','Ɵ':'Ө'})
# 악센트: 위는 -26~-6, 아래는 100~112
def tri(cx,up=True):return Q((cx-17,-6),(cx-7,-22),(cx+7,-22),(cx+17,-6),(cx+4,-6),(cx,-12),(cx-4,-6))
def ab(m,c):
    T=A.translate
    return {'\u0301':lambda:Q((c-13,-6),(c-1,-24),(c+20,-24),(c+4,-6)),'\u0300':lambda:Q((c+13,-6),(c+1,-24),(c-20,-24),(c-4,-6)),'\u0302':lambda:tri(c),'\u030C':lambda:A.scale(tri(c),1,-1,origin=(c,-14)),
    '\u0303':lambda:T(Q((10,-5),(10,-14),(20,-23),(30,-23),(42,-15.5),(51,-22.5),(51,-13.5),(41,-5),(31,-5),(19,-12.5)),c-30.5,-3),'\u0308':lambda:U(B(c-23,-23,c-4,-6),B(c+4,-23,c+23,-6)),
    '\u0306':lambda:R(c-20,-34,c+20,-6,13).intersection(B(c-30,-22,c+30,0)).difference(R(c-9,-40,c+9,-14,6)),'\u030A':lambda:Point(c,-15).buffer(11).difference(Point(c,-15).buffer(4)),'\u0307':lambda:B(c-10,-23,c+10,-6),
    '\u030B':lambda:U(Q((c-19,-6),(c-10,-24),(c+4,-24),(c-6,-6)),Q((c+3,-6),(c+12,-24),(c+26,-24),(c+16,-6))),'\u0304':lambda:B(c-20,-19,c+20,-7),'\u0309':lambda:U(R(c-12,-26,c+12,-10,7).difference(B(c-14,-19,c+1,-9)),B(c-6,-14,c+5,-5)),
    '\u0327':lambda:U(B(c-7,90,c+7,100),R(c-14,97,c+13,112,6).difference(B(c-15,101,c+1,106))),'\u0326':lambda:Q((c-6,99),(c+12,99),(c+2,113),(c-13,113)),'\u0328':lambda:U(R(c+2,90,c+26,112,8).difference(B(c+15,90,c+27,104))),
    '\u0323':lambda:B(c-10,98,c+10,111),'\u0331':lambda:B(c-20,99,c+20,110),'\u0325':lambda:Point(c,104).buffer(8),'\u0324':lambda:U(B(c-22,98,c-5,110),B(c+5,98,c+22,110)),'\u032D':lambda:T(tri(c),0,120),'\u0329':lambda:B(c-7,98,c+7,115),'\u0330':lambda:T(B(c-20,99,c+20,110),0,0)}[m]()
BELOW=set('\u0329\u0327\u0326\u0328\u0323\u0331\u0325\u0324\u032D\u0330')
def base(c):
    if c in SAME:c=SAME[c]
    if c in CY:return CY[c]()
    if c in latin.LAT:return latin.L_(c)
def compose(ch):
    d=ud.normalize('NFD',ch);b=base(d[0])
    if not b or len(d)<2:return b if len(d)==1 else None
    g,W=b;ms=list(d[1:])
    if '\u031B' in ms:ms.remove('\u031B');g=U(g,Q((W-14,8),(W-6,-12),(W+13,-12),(W+9,10),(W-6,24)))
    dn=[m for m in ms if m in BELOW];up=[m for m in ms if m not in BELOW]
    try:
        cx=W/2
        for m in dn:g=U(g,ab(m,W-24 if m=='\u0328' else cx))
        if len(up)==1:
            m=up[0]
            if ch in 'ĽĎŤľďť' and m=='\u030C' and d[0] in 'Ll':g=U(g,Q((36,0),(54,0),(48,24),(34,24)))
            else:g=U(g,ab(m,cx))
        elif len(up)==2:
            g=A.scale(g,1,.87,origin=(0,94));a=A.translate(ab(up[0],cx),0,12);a=A.scale(a,1,.78,origin=(cx,6.5));k=ab(up[1],cx+(0 if up[0]!='\u0302' else 0));k=A.scale(k,.82,.72,origin=(cx,-6));g=U(g,a,A.translate(k,0,a.bounds[1]-2-k.bounds[3]))
        elif len(up)>2:return None
    except KeyError:return None
    return g,W
# 가나: 가운데 선에 굵기를 준다. l=꺾은 획, s=휜 획
def smooth(P,n=9):
    P=[P[0],*P,P[-1]];o=[]
    for i in range(1,len(P)-2):
        a,b,c,d=P[i-1:i+3]
        for k in range(n):
            t=k/n;o.append(tuple(.5*(2*b[j]+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(3*b[j]-a[j]-3*c[j]+d[j])*t**3) for j in(0,1)))
    return o+[P[-2]]
def K(spec,t):
    r=[]
    for s in spec.split(';'):
        k,*v=s.split();P=[tuple(map(float,x.split(','))) for x in v];close=k=='o'
        if k!='s':
            Y=[p[1] for p in P]
            for i in range(len(P)):
                if (i and Y[i]==Y[i-1]) or (i+1<len(P) and Y[i]==Y[i+1]) or close:
                    if 78<=Y[i]<=84:P[i]=(P[i][0],94-t/2)
                    elif 7<=Y[i]<=14:P[i]=(P[i][0],t/2)
            if close:P=[(t/2 if x<40 else 94-t/2,y) for x,y in P]
        if k=='s':P=smooth(P)
        if close:P=P+[P[0],P[1]]
        r.append(LineString(P).buffer(t/2,cap_style=2,join_style=1 if k=='s' else 2,mitre_limit=2.2))
    return U(*r).intersection(B(-3,0,97,94))
KA={'ア':'l 0,12 84,12 62,46;l 45,30 43,62 14,90','イ':'l 88,4 46,40 0,56;l 56,30 56,94','ウ':'l 47,0 47,24;l 12,50 12,24 82,24 74,62 26,90','エ':'l 8,12 86,12;l 47,12 47,82;l 0,82 94,82','オ':'l 0,27 94,27;l 64,0 64,83 40,83;l 58,30 4,80',
'カ':'l 2,27 82,27 79,83 54,83;l 40,0 38,44 6,90','キ':'l 6,27 88,27;l 0,60 94,60;l 38,0 56,94','ク':'l 36,-4 4,48;l 26,16 84,16 72,58 18,92','ケ':'l 28,-4 4,50;l 20,26 94,26;l 64,26 58,64 26,92','コ':'l 2,12 82,12 82,94;l 0,80 82,80',
'サ':'l 0,29 94,29;l 25,0 25,62;l 70,0 70,56 28,92','シ':'l 6,6 38,22;l 0,36 32,52;l 2,84 50,76 90,20','ス':'l 6,12 80,12 62,50 2,90;l 56,50 92,92','セ':'l 0,44 86,30 66,62;l 30,0 30,82 90,82','ソ':'l 8,2 24,44;l 84,0 74,54 18,92',
'タ':'l 36,-4 4,48;l 26,15 84,15 72,58 18,92;l 28,40 68,66','チ':'l 82,8 12,18;l 0,46 94,46;l 50,12 50,60 18,92','ツ':'l 6,4 18,44;l 38,0 50,40;l 86,0 76,54 24,92','テ':'l 12,12 82,12;l 0,43 94,43;l 50,43 48,66 18,92','ト':'l 28,0 28,94;l 28,32 88,58',
'ナ':'l 0,32 94,32;l 52,0 50,58 14,92','ニ':'l 10,16 84,16;l 0,79 94,79','ヌ':'l 8,12 82,12 66,52 2,90;l 22,36 90,82','ネ':'l 47,0 47,24;l 6,25 80,25 2,72;l 48,48 48,94;l 58,48 94,72','ノ':'l 82,0 68,56 6,92',
'ハ':'l 30,6 2,90;l 62,6 92,90','ヒ':'l 12,0 12,82 90,82;l 86,16 12,46','フ':'l 2,12 82,12 70,58 12,92','ヘ':'l 0,66 34,24 48,24 94,78','ホ':'l 0,26 94,26;l 47,0 47,94;l 24,42 4,84;l 70,42 90,84',
'マ':'l 0,12 84,12 42,66;l 22,42 64,92','ミ':'l 12,8 84,22;l 14,38 80,52;l 4,70 88,86','ム':'l 44,0 18,80;l 0,82 84,74;l 60,40 92,94','メ':'l 78,0 60,56 2,92;l 16,22 86,80','モ':'l 10,12 84,12;l 0,45 94,45;l 38,12 38,82 90,82',
'ヤ':'l 0,38 86,24 66,58;l 26,2 50,94','ユ':'l 10,13 72,13 67,82;l 0,82 94,82','ヨ':'l 6,11 82,11 82,94;l 10,46 82,46;l 4,81 82,81','ラ':'l 12,11 82,11;l 0,40 84,40 72,70 18,92','リ':'l 15,0 15,60;l 76,0 76,58 32,92',
'ル':'l 24,4 24,52 2,90;l 54,0 54,80 94,50','レ':'l 16,0 16,80 92,40','ロ':'o 11,11 83,11 83,83 11,83','ワ':'l 12,50 12,12 82,12 72,58 24,92','ヲ':'l 4,12 82,12 72,60 16,92;l 12,44 76,44','ン':'l 4,8 40,28;l 2,84 52,74 92,20'}
HI={'あ':'l 4,17 86,17;s 38,0 37,48 46,90;s 70,30 54,68 22,85 10,70 32,50 66,46 85,64 72,84 54,92','い':'s 12,8 12,56 26,82 42,68;s 72,10 83,36 86,72','う':'l 22,9 72,9;s 6,42 50,33 80,46 70,74 34,92','え':'l 26,9 70,9;l 10,36 78,36 4,92;s 34,62 50,60 54,82 92,84','お':'l 0,24 62,24;s 32,0 32,84 13,82 12,68 50,48 80,58 78,80 50,88;l 70,6 94,26',
'か':'s 0,30 48,26 64,38 58,78 36,84;l 38,0 8,92;l 74,10 92,50','き':'l 8,18 86,14;l 4,42 90,38;l 42,0 66,60;s 14,58 20,82 78,84','く':'l 76,0 20,47 78,94','け':'l 11,2 11,94;l 32,30 94,30;s 70,0 70,54 46,92','こ':'l 12,13 82,13;s 9,54 20,82 88,82',
'さ':'l 2,27 92,24;l 38,0 66,60;s 14,58 20,82 78,84','し':'s 20,0 19,62 46,82 90,56','す':'l 0,19 94,19;s 55,0 56,46 38,61 25,47 40,35 57,48 50,76 20,92','せ':'l 0,37 94,35;l 71,2 71,62 54,62;s 27,6 27,70 42,82 88,82','そ':'l 14,10 78,10 6,45 94,43;s 62,44 36,62 44,82 80,84',
'た':'l 0,22 60,22;l 33,0 8,92;l 50,47 92,47;s 44,68 54,83 94,83','ち':'l 2,20 88,20;s 40,0 20,58 56,43 83,62 66,84 26,86','つ':'s 0,34 50,20 83,44 66,74 24,86','て':'l 0,13 94,13;s 82,14 38,42 44,76 84,85','と':'l 22,0 36,42;s 88,22 24,48 16,72 40,83 90,82',
'な':'l 0,20 54,20;l 34,0 6,62;l 64,10 94,30;s 60,36 62,76 42,87 30,76 52,66 92,88','に':'l 11,2 11,94;l 36,17 90,17;s 34,56 46,82 94,82','ぬ':'l 12,10 28,78;s 54,2 40,58 16,80 9,56 40,25 78,32 84,66 66,85 54,74 94,88','ね':'l 25,0 25,94;l 2,23 36,23 2,76;s 24,52 56,23 78,38 78,74 62,85 52,75 94,88','の':'s 52,14 42,62 22,80 11,54 36,16 72,20 83,52 52,87',
'は':'l 11,2 11,94;l 32,25 94,25;s 66,2 66,74 46,86 34,75 58,66 94,86','ひ':'l 0,16 36,14;s 34,12 11,50 34,83 64,66 68,4;l 70,8 94,52','ふ':'l 30,6 62,18;s 40,30 62,62 34,84;l 20,46 2,84;l 72,46 92,84','へ':'l 0,66 34,24 48,24 94,78','ほ':'l 11,2 11,94;l 34,13 92,13;l 34,39 92,39;s 66,12 66,76 46,86 34,76 58,66 94,86',
'ま':'l 6,15 88,15;l 8,41 86,41;s 50,0 50,74 30,86 13,77 44,64 88,88','み':'l 12,12 50,12;s 48,10 30,68 14,78 9,62 40,52 94,70;l 78,30 60,94','む':'l 0,23 56,23;s 31,0 31,56 16,66 10,50 28,46 28,76 50,83 78,80 80,58;l 70,12 94,34','め':'l 16,10 32,78;s 62,0 44,60 18,80 10,56 40,27 78,34 82,62 52,90','も':'s 38,0 29,62 48,83 78,76 76,46;l 4,25 70,25;l 4,50 68,50',
'や':'s 0,46 58,23 84,38 74,57 48,57;l 50,0 60,24;l 20,8 48,94','ゆ':'s 11,4 11,68 34,32 68,25 83,46 66,68 38,62;s 57,0 60,60 32,92','よ':'s 50,0 50,74 30,86 13,77 44,64 88,88;l 50,26 88,26','ら':'l 26,4 68,16;s 18,26 18,60 56,46 81,64 62,84 20,86','り':'s 20,2 14,34 17,62 34,44;s 66,0 76,48 36,92',
'る':'l 12,11 76,11 8,62;s 10,60 56,41 82,62 60,85 34,83 34,71 62,76','れ':'l 25,0 25,94;l 2,23 36,23 2,76;s 24,52 58,23 70,40 66,76 94,78','ろ':'l 12,11 76,11 8,62;s 10,60 56,41 82,62 60,84 22,86','わ':'l 25,0 25,94;l 2,23 36,23 2,76;s 24,52 58,24 83,46 72,74 44,87','を':'l 6,8 84,8;l 46,0 6,58;s 12,50 36,34 50,42 52,68;s 94,36 60,48 32,64 34,82 54,86 90,86','ん':'l 52,-2 6,92;s 8,88 34,48 50,58 54,82 74,82 94,50'}
TH=dict.fromkeys(KA,25.5);TH.update({c:20.5 for c in 'タモヨホネキツラヲヌ'});TH.update({c:23 for c in 'カケサセオマミシンエテチアウスムメ'})
for c in HI:TH[c]=17
TH.update({c:24 for c in 'いくこしつてへり'});TH.update({c:19.5 for c in 'うけさそたちとにひふらろんきせえ'});TH.update({c:16 for c in 'ぬねむゆほを'})
def kana(c):
    if c=='ー':return B(0,34,94,60),94
    if c=='゛':return dak(),34
    if c=='゜':return Point(16,16).buffer(15).difference(Point(16,16).buffer(5)),32
    sm={**dict(zip('ぁぃぅぇぉっゃゅょゎァィゥェォッャュョヮヵヶㇰㇱㇲㇳㇴㇵㇶㇷㇸㇹㇺㇻㇼㇽㇾㇿ','あいうえおつやゆよわアイウエオツヤユヨワカケクシストヌハヒフヘホムラリルレロ'))}
    if c in sm:
        s=sm[c];g=K((HI|KA)[s],TH[s]*1.12);return A.translate(A.scale(g,.74,.74,origin=(0,94)),0,0),70
    d=ud.normalize('NFD',c);s={**KA,**HI}.get(d[0])
    if c in'ゐゑヰヱ':
        s={'ヰ':'l 10,18 84,18;l 0,68 94,68;l 27,18 27,68;l 64,0 64,94','ヱ':'l 6,11 80,11 62,36;l 46,34 46,82;l 0,82 94,82','ゐ':'l 18,10 60,10;s 54,10 36,62 16,76 10,58 42,38 78,44 84,68 62,85 50,76 92,88','ゑ':'l 16,9 70,9 10,46;s 12,45 54,33 72,46 50,58 32,54;l 44,58 4,90;s 30,74 48,86 62,74 90,88'}[c];return K(s,16),94
    if not s:return None
    g=K(s,TH[d[0]])
    if len(d)==2:
        m=A.translate(dak(),66,-2) if d[1]=='\u3099' else A.translate(Point(14,13).buffer(13.5).difference(Point(14,13).buffer(5)),70,0)
        g=A.scale(g,.95,.95,origin=(0,94));h=U(*[p.convex_hull for p in(m.geoms if hasattr(m,'geoms') else [m])]);g=g.difference(h.buffer(4,join_style=2)).union(m)
        g=U(*[p for p in(g.geoms if hasattr(g,'geoms') else [g]) if p.area>25])
    return g,94
def dak():return U(Q((0,2),(11,0),(18,22),(7,25)),Q((16,0),(27,-2),(34,20),(23,23)))

# 기호
D47=Point(47,47)
def tx(t,k=1.0,gap=6):
    x=0;o=[]
    for c in t:
        g,W=glyph(c);o.append(A.translate(g,x,0));x+=W+gap
    W=x-gap;g=U(*o);return A.scale(g,k,k,origin=(0,94)),W*k
def fit(t,W,Hh,cx,cy):
    g,_=tx(t);a,b,c,d=g.bounds;k=min(W/(c-a),Hh/(d-b));g=A.scale(g,k,k,origin=(a,b));a,b,c,d=g.bounds;return A.translate(g,cx-(a+c)/2,cy-(b+d)/2)
def circ(t,neg=False):
    o=D47.buffer(49,48)
    if neg:return o.difference(fit(t,60 if len(t)>1 else 46,50,47,47)),94
    return U(o.difference(D47.buffer(40,48)),fit(t,58 if len(t)>1 else 44,48,47,47)),94
def arrow(a,two=False):
    if two:g=U(Q((-2,47),(34,8),(34,30),(64,30),(64,8),(100,47),(64,86),(64,64),(34,64),(34,86)));return A.rotate(g,a,origin=(49,47)),98
    g=Q((0,31),(46,31),(46,6),(94,47),(46,88),(46,63),(0,63));return A.rotate(g,a,origin=(47,47)),94
def darrow(a,two=False):
    if two:g=Q((-4,47),(32,6),(32,22),(66,22),(66,6),(102,47),(66,88),(66,72),(32,72),(32,88)).difference(B(26,41,72,53));return A.rotate(g,a,origin=(49,47)),98
    g=Q((0,20),(48,20),(48,3),(94,47),(48,91),(48,74),(0,74)).difference(B(-1,41,66,53));return A.rotate(g,a,origin=(47,47)),94
up=lambda t:(lambda r:(A.translate(A.scale(r[0],.5,.5,origin=(0,0)),0,0),r[1]*.5))(tx(t))
def sub_(t):r=tx(t,.5);return A.translate(r[0],0,10),r[1]
def frac(a,b):
    g,x=up(a);h,y=tx(b,.5);return U(g,Q((x+18,0),(x+32,0),(x-2,94),(x-16,94)),A.translate(h,x+18,0)),x+18+y
def poly(g,W=94):return (g,W)
sq=lambda o:B(6,8,88,90).difference(B(20,22,74,76)) if o else B(6,8,88,90)
def tri_(a,o):
    g=Q((47,2),(98,90),(-4,90));g=g.difference(Q((47,34),(72,76),(22,76))) if o else g
    return A.rotate(g,a,origin=(47,50)),94
def star(o):
    p=lambda R1,r1,cy=52:Pg([(47+(R1 if i%2==0 else r1)*math.sin(i*math.pi/5),cy-(R1 if i%2==0 else r1)*math.cos(i*math.pi/5)) for i in range(10)])
    return p(52,24).difference(p(27,12)) if o else p(52,24)
def quo(lo=False,n=1,rev=False):
    g=Q((0,0),(24,0),(19,34),(5,34)) if not lo else Q((2,68),(28,68),(28,84),(15,108),(0,108),(6,92),(2,92))
    return U(*[A.translate(g,i*30,0) for i in range(n)]),24+30*(n-1)+(4 if lo else 0)
def ch(n,r=False):
    c=lambda x:Q((x+24,18),(x+44,18),(x+24,47),(x+44,76),(x+24,76),(x,47))
    W=44+(n-1)*30;g=U(*[c(i*30) for i in range(n)]);return (mir(g,W) if r else g),W
def ang(n,r=False):
    c=lambda x:Q((x+20,-4),(x+42,-4),(x+22,47),(x+42,98),(x+20,98),(x,47))
    W=42+(n-1)*28;g=U(*[c(i*28) for i in range(n)]);return (mir(g,W) if r else g),W
def bar_():return B(0,-4,20,98)
SY={
'¡':lambda:(A.rotate(L('!')[0],180,origin=(15,47)),30),'¿':lambda:(A.rotate(L('?')[0],180,origin=(29,47)),58),'‚':lambda:quo(True),'„':lambda:quo(True,2),'‹':lambda:ch(1),'›':lambda:ch(1,True),'«':lambda:ch(2),'»':lambda:ch(2,True),
'•':lambda:(Point(20,47).buffer(20),40),'†':lambda:(U(B(18,0,42,94),B(0,22,60,42)),60),'‡':lambda:(U(B(18,0,42,94),B(0,16,60,34),B(0,60,60,78)),60),'′':lambda:(Q((8,0),(30,0),(14,34),(0,34)),26),'″':lambda:(U(Q((8,0),(28,0),(14,34),(0,34)),Q((34,0),(54,0),(40,34),(26,34))),52),
'§':lambda:(U(R(4,0,56,40,14).difference(B(26,12,60,22)),R(0,28,60,68,16).difference(slit(30,42,54,9)),R(4,54,56,94,14).difference(B(0,72,34,82))),60),'¶':lambda:(U(R(0,0,60,56,22),B(30,0,44,94),B(52,0,68,94),B(30,0,68,14)).difference(B(44,14,52,95)),68),
'©':lambda:circ('C'),'®':lambda:circ('R'),'™':lambda:up('TM'),'℠':lambda:up('SM'),'°':lambda:(Point(20,20).buffer(20).difference(Point(20,20).buffer(8)),40),'℃':lambda:(U(SY['°']()[0],A.translate(L('C')[0],44,0)),108),'℉':lambda:(U(SY['°']()[0],A.translate(L('F')[0],44,0)),98),
'×':lambda:(U(*[A.rotate(B(37,10,57,84),a,origin=(47,47)) for a in(45,-45)]),94),'÷':lambda:(U(B(4,37,72,57),B(27,10,49,29),B(27,65,49,84)),76),'±':lambda:(U(B(0,28,66,46),B(24,6,42,68),B(0,76,66,94)),66),'≠':lambda:(over(L('=')[0],Q((36,8),(52,8),(22,88),(6,88)),3),58),
'≤':lambda:(Q((60,0),(60,22),(32,33),(60,44),(60,66),(0,43),(0,23)).union(B(0,74,60,94)),60),'≥':lambda:(mir(SY['≤']()[0],60),60),'≈':lambda:(U(A.translate(L('~')[0],0,-14),A.translate(L('~')[0],0,20)),74),'∞':lambda:(U(R(0,20,56,74,26),R(42,20,98,74,26)).difference(U(Point(27,47).buffer(9),Point(71,47).buffer(9))),98),
'√':lambda:(Q((0,46),(24,46),(34,68),(52,0),(94,0),(94,20),(70,20),(48,94),(22,94)),94),'∑':lambda:CY['Σ'](),'∆':lambda:CY['Δ'](),'∏':lambda:CY['П'](),'∫':lambda:(U(R(18,-4,66,60,18).difference(B(42,16,68,70)).union(B(18,20,42,74)),R(-6,34,42,98,18).difference(B(-8,24,18,78))),60),'µ':lambda:(U(L('U')[0],B(0,50,S,112)),w),'¬':lambda:(U(B(0,34,66,54),B(46,34,66,74)),66),'¦':lambda:(U(B(0,-4,20,38),B(0,56,20,98)),20),
'¢':lambda:(U(A.scale(L('C')[0],1,.8,origin=(32,47)),B(23,0,41,14),B(23,80,41,94)),w),'£':lambda:(U(R(8,0,64,60,24).difference(B(35,24,66,62)),B(8,24,35,72),B(-2,40,50,57),B(0,70,64,94)),64),'¥':lambda:(over(L('Y')[0],U(B(4,54,66,63),B(4,72,66,81)),3),70),'₽':lambda:(over(L('P')[0],B(-9,72,42,82),3).difference(B(27,63.9,28,64)),63),'₹':lambda:(U(B(0,0,62,17),B(0,25,62,42),R(6,0,56,60,22).difference(B(0,17,30,43)),Q((6,43),(34,43),(62,94),(32,94))),62),'₫':lambda:(U(CY['Đ']()[0].intersection(B(-9,0,70,80)),B(0,84,60,94)),w),
'₺':lambda:(over(U(B(14,0,40,94),R(14,30,72,94,24).difference(B(40,28,52,70))),U(Q((0,30),(52,12),(52,24),(0,42)),),3),72),'₴':lambda:(over(L('S')[0],B(-6,40,68,54),3),62),'₦':lambda:(over(L('N')[0],B(-8,38,77,54),3),69),'₱':lambda:(over(L('P')[0],B(-8,16,72,26),3),63),'฿':lambda:(U(L('B')[0],B(22,-10,40,10),B(22,84,40,104)),w),'₿':lambda:SY['฿'](),'¤':lambda:(U(R(12,12,72,72+10,24).difference(R(32,34,52,60,8)),*[A.rotate(B(34,-6,50,20),a,origin=(42,47)) for a in(45,135,225,315)]),84),'₡':lambda:(over(L('C')[0],Q((36,-6),(46,-6),(26,100),(16,100)),2.5),w),'₲':lambda:(U(L('G')[0],B(23,-9,41,6),B(23,88,41,103)),w),'₸':lambda:(U(B(0,0,64,18),B(0,26,64,46),B(18,30,46,94)),64),'₾':lambda:CY['Ω'](),'₼':lambda:(R(0,8,84,150,34).intersection(B(0,0,84,94)).difference(U(slit(29,36,120,8),slit(55,36,120,8))).union(B(34,0,50,40)),84),
'‰':lambda:(U(L('%')[0],A.translate(R(54,48,94,94,17).difference(slit(74,63,79,7)),44,0)),138),'⁄':lambda:L('/'),'№':lambda:(U(L('N')[0],A.translate(up('O')[0],74,0),B(74,60,107,74)),107),'ª':lambda:(U(up('A')[0],B(0,56,36,68)),36),'º':lambda:(U(up('O')[0],B(0,56,34,68)),34),'―':lambda:(B(0,36,94,58),94),'‑':lambda:L('-'),'‐':lambda:L('-'),'‒':lambda:L('–'),'‥':lambda:(U(B(0,68,26,94),B(36,68,62,94)),62),'※':lambda:(U(*[A.rotate(B(41,-2,53,96),a,origin=(47,47)) for a in(45,-45)]).union(U(*[Point(47+38*x,47+38*y).buffer(10) for x,y in((1,0),(-1,0),(0,1),(0,-1))])),94),
'、':lambda:(Q((0,64),(20,54),(44,84),(24,94)),50),'。':lambda:(Point(20,76).buffer(19).difference(Point(20,76).buffer(8)),46),'〈':lambda:ang(1),'〉':lambda:ang(1,True),'《':lambda:ang(2),'》':lambda:ang(2,True),'【':lambda:(Q((0,-4),(44,-4),(24,28),(24,66),(44,98),(0,98)),44),'】':lambda:(mir(SY['【']()[0],44),44),'『':lambda:(U(B(0,-2,46,30),B(0,-2,30,60)).difference(U(B(9,8,47,20),B(9,8,20,51))),46),'』':lambda:(A.translate(A.rotate(SY['『']()[0],180,origin=(23,29)),0,38),46),'〔':lambda:(Q((24,-4),(40,-4),(40,14),(20,30),(20,64),(40,80),(40,98),(24,98),(0,74),(0,20)),40),'〕':lambda:(mir(SY['〔']()[0],40),40),'〖':lambda:SY['【'](),'〗':lambda:SY['】'](),
'〃':lambda:quo(False,2),'々':lambda:(K('l 34,-4 4,48;l 26,15 84,15 60,60;l 26,52 72,92',20),94),'〒':lambda:(K('l 6,10 88,10;l 0,46 94,46;l 47,46 47,94',22),94),'〇':lambda:(D47.buffer(48).difference(D47.buffer(26)),94),
'→':lambda:arrow(0),'↓':lambda:arrow(90),'←':lambda:arrow(180),'↑':lambda:arrow(270),'↘':lambda:arrow(45),'↙':lambda:arrow(135),'↖':lambda:arrow(225),'↗':lambda:arrow(315),'↔':lambda:arrow(0,True),'↕':lambda:arrow(90,True),'⇒':lambda:darrow(0),'⇓':lambda:darrow(90),'⇐':lambda:darrow(180),'⇑':lambda:darrow(270),'⇔':lambda:darrow(0,True),'➜':lambda:arrow(0),'➡':lambda:arrow(0),'⬅':lambda:arrow(180),'⬆':lambda:arrow(270),'⬇':lambda:arrow(90),
'■':lambda:poly(sq(0)),'□':lambda:poly(sq(1)),'▪':lambda:(B(6,30,40,64),46),'▲':lambda:tri_(0,0),'△':lambda:tri_(0,1),'▶':lambda:tri_(90,0),'▷':lambda:tri_(90,1),'▼':lambda:tri_(180,0),'▽':lambda:tri_(180,1),'◀':lambda:tri_(270,0),'◁':lambda:tri_(270,1),'►':lambda:tri_(90,0),'◄':lambda:tri_(270,0),'◆':lambda:poly(Q((47,-2),(96,47),(47,96),(-2,47))),'◇':lambda:poly(Q((47,-2),(96,47),(47,96),(-2,47)).difference(Q((47,20),(74,47),(47,74),(20,47)))),'●':lambda:poly(D47.buffer(47)),'○':lambda:poly(D47.buffer(47).difference(D47.buffer(30))),'◎':lambda:poly(D47.buffer(48).difference(D47.buffer(35)).union(D47.buffer(22))),'◯':lambda:SY['○'](),'☆':lambda:poly(star(1)),'✩':lambda:poly(star(1)),'⭐':lambda:poly(star(0)),
'♡':lambda:(L('♥')[0].difference(L('♥')[0].buffer(-11)),80),'♠':lambda:(U(A.translate(A.rotate(A.scale(L('♥')[0],1,.86),180),0,-10),Q((34,60),(46,60),(58,94),(22,94))),80),'♣':lambda:(U(Point(43,24).buffer(23),Point(22,56).buffer(23),Point(64,56).buffer(23),Q((36,40),(50,40),(64,94),(22,94))),86),'♦':lambda:(Q((36,-2),(72,47),(36,96),(0,47)),72),'♪':lambda:(U(R(0,60,40,94,15),B(26,0,40,78),Q((26,0),(40,0),(66,22),(66,50),(40,28))),66),'♫':lambda:(U(R(0,62,34,94,14),R(44,62,78,94,14),B(20,0,34,80),B(64,0,78,80),B(20,0,78,24)),78),'♬':lambda:(U(R(0,62,34,94,14),R(44,62,78,94,14),B(20,0,34,80),B(64,0,78,80),B(20,0,78,16),B(20,24,78,38)),78),'♀':lambda:(U(Point(33,30).buffer(32).difference(Point(33,30).buffer(15)),B(24,58,42,98),B(6,68,60,84)),66),'♂':lambda:(U(Point(34,60).buffer(34).difference(Point(34,60).buffer(17)),Q((48,-2),(92,-2),(92,42),(74,42),(74,28),(58,46),(46,34),(62,16),(48,16))),92),
'✓':lambda:(Q((0,52),(20,34),(38,54),(78,4),(94,22),(40,92)),94),'✔':lambda:SY['✓'](),'✕':lambda:SY['×'](),'✖':lambda:SY['×'](),'✗':lambda:SY['×'](),'✘':lambda:SY['×'](),'✚':lambda:poly(U(B(33,2,61,92),B(2,33,92,61))),'☎':lambda:(U(R(0,8,94,46,16).difference(B(28,30,66,48)),Q((26,36),(68,36),(88,90),(6,90))).difference(Point(47,66).buffer(13)),94),'☀':lambda:(U(D47.buffer(24),*[A.rotate(B(41,-3,53,16),a,origin=(47,47)) for a in range(0,360,45)]),94),'☁':lambda:(U(Point(26,60).buffer(26),Point(50,40).buffer(30),Point(74,60).buffer(24),B(26,60,74,85)),98),'☂':lambda:(U(D47.buffer(47).intersection(B(0,0,94,47)),B(41,-3,53,80),R(24,64,53,96,10).difference(B(36,60,41,84))).difference(U(Point(16,50).buffer(10),Point(47,52).buffer(0),Point(78,50).buffer(10))),94),'☺':lambda:(D47.buffer(48).difference(U(B(26,26,38,44),B(56,26,68,44),D47.buffer(32).intersection(B(0,54,94,94)))),94),'☻':lambda:SY['☺'](),'☹':lambda:(D47.buffer(48).difference(U(B(26,26,38,44),B(56,26,68,44),A.translate(D47.buffer(26).difference(D47.buffer(14)).intersection(B(0,0,94,44)),0,34))),94),'⚡':lambda:(Q((44,-4),(78,-4),(56,36),(84,36),(20,100),(36,56),(10,56)),88),'⚠':lambda:(Q((47,-4),(102,92),(-8,92)).difference(U(Q((38,28),(56,28),(53,62),(41,62)),B(40,68,54,81))),94),
'◐':lambda:(D47.buffer(47).difference(D47.buffer(33).intersection(B(47,0,94,94))),94),'◑':lambda:(D47.buffer(47).difference(D47.buffer(33).intersection(B(0,0,47,94))),94),'▣':lambda:poly(sq(1).union(B(30,32,64,66))),'▒':lambda:poly(U(*[B(x*24,y*24-4,x*24+13,y*24+9) for x in range(4) for y in range(5)])),'█':lambda:(B(-3.4,-26,98,117),94),'▌':lambda:(B(0,-4,47,98),94),
'¹':lambda:up('1'),'²':lambda:up('2'),'³':lambda:up('3'),'⁺':lambda:up('+'),'⁻':lambda:up('-'),'ⁿ':lambda:up('N'),
}
for i,c in enumerate('⁰ __⁴⁵⁶⁷⁸⁹'):
    if c not in ' _':SY[c]=(lambda i:lambda:up(str(i)))(i)
for i,c in enumerate('₀₁₂₃₄₅₆₇₈₉'):SY[c]=(lambda i:lambda:sub_(str(i)))(i)
for c,a,b in(('½','1','2'),('⅓','1','3'),('⅔','2','3'),('¼','1','4'),('¾','3','4'),('⅕','1','5'),('⅛','1','8')):SY[c]=(lambda a,b:lambda:frac(a,b))(a,b)
for i in range(20):SY[chr(0x2460+i)]=(lambda t:lambda:circ(t))(str(i+1))
SY['⓪']=lambda:circ('0')
for i in range(10):SY[chr(0x2776+i)]=(lambda t:lambda:circ(t,True))(str(i+1))
for i in range(26):SY[chr(0x24B6+i)]=(lambda t:lambda:circ(t))(chr(65+i))
for i,t in enumerate('ㄱㄴㄷㄹㅁㅂㅅㅇㅈㅊㅋㅌㅍㅎ가나다라마바사아자차카타파하'):SY[chr(0x3260+i)]=(lambda t:lambda:circ(t))(t)
for i,t in enumerate(['I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII']):SY[chr(0x2160+i)]=(lambda t:lambda:tx(t))(t)
for c in '㎜㎝㎞㎎㎏㎡㎥㎢㏄㎖㎘㎉㏈㎐㎑㎒㎓㎠㎤㎾㎿㎸㎶℡':
    t=ud.normalize('NFKC',c);SY[c]=(lambda t:lambda:tx(t))(t)
SY['ℓ']=lambda:L('L')
ALIAS={'・':'·','∙':'·','⋅':'·','∕':'/','❤':'♥','⋯':'…','′':"′",'Ω':'Ω','´':"'"}
SY.update({'¨':lambda:(A.translate(ab('\u0308',23),0,24),46),'¯':lambda:(B(0,6,42,20),42),'¸':lambda:(A.translate(ab('\u0327',14),0,0),28),'ゝ':lambda:(K('s 12,26 50,18 72,38 60,62 26,84',22),94),'ヽ':lambda:(K('l 18,18 74,76',25),94)})
SY['ゞ']=lambda:(U(SY['ゝ']()[0],A.translate(dak(),66,-2)),94);SY['ヾ']=lambda:(U(SY['ヽ']()[0],A.translate(dak(),66,-2)),94)
SY['ẞ']=lambda:tx('SS')
for c_,m_ in zip('ˆˇ˘˙˚˜˝','\u0302\u030C\u0306\u0307\u030A\u0303\u030B'):SY[c_]=(lambda m_:lambda:(A.translate(ab(m_,23),0,27),46))(m_)
SY['˛']=lambda:(A.translate(ab('\u0328',4),0,0),30);SY['Ŀ']=lambda:(U(L('L')[0],B(38,34,56,54)),56);SY['ŉ']=lambda:tx('’N');SY['◌']=lambda:(U(*[Point(47+36*math.cos(i*math.pi/5),47+36*math.sin(i*math.pi/5)).buffer(6.5) for i in range(10)]),94)
SY['ΐ']=lambda:compose('Ḯ');SY['ΰ']=lambda:compose('Y\u0308\u0301');SY['Ǯ']=lambda:compose('3\u030C');SY['Ʒ']=lambda:L('3');SY['ʻ']=lambda:L('‘');SY['ʼ']=lambda:L('’');SY['ʹ']=lambda:SY['′']()
MARKS='\u0329\u0300\u0301\u0302\u0303\u0304\u0306\u0307\u0308\u0309\u030A\u030B\u030C\u0323\u0324\u0325\u0326\u0327\u0328\u032D\u0330\u0331'
def latmarks(add,cm,EXT={}):
    """결합 부호와 붙는 자리"""
    SC=8.2;X=lambda x,y:round((x+3.4+SH*(47-y))*SC);Y=lambda y:round((94-y)*SC-40);ms=[];F=''
    for m in MARKS+'\u031B':
        g=ab(m,0) if m!='\u031B' else Q((0,8),(8,-12),(27,-12),(23,10),(8,24));y=100 if m in BELOW else 0
        n='u%04X'%ord(m);add(n,A.translate(g,-36,0),0,[ord(m)],0);ms.append(n)
        x0=round((-36+SH*(47-y))*SC);F+=f'markClass {n} <anchor {x0} {Y(y)}> @{"LB" if m in BELOW else "LH" if m==chr(0x31B) else "LT"};\n'
    P={'LT':[],'LB':[],'LH':[]};done=set()
    for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'+''.join(k for k in CY if len(k)==1)+'◌':
        n=cm.get(ord(c))
        if not n or n in done:continue
        done.add(n);W=glyph(c)[1]
        P['LT'].append(f'  pos base {n} <anchor {X(W/2,0)} {Y(0)}> mark @LT;');P['LB'].append(f'  pos base {n} <anchor {X(W/2,100)} {Y(100)}> mark @LB;');P['LH'].append(f'  pos base {n} <anchor {X(W-14,0)} {Y(0)}> mark @LH;')
    for k in sorted({k for k in EXT.values() if len(ud.normalize('NFD',k))>1 and k not in CY}):   # 이미 부호가 있는 글자: 비어 있는 쪽에만 새 부호를 붙인다
        n=cm.get(ord(k));d=ud.normalize('NFD',k)
        if not n or n in done or not base(d[0]):continue
        done.add(n);W=glyph(k)[1]
        if not [m for m in d[1:] if m not in BELOW]:P['LT'].append(f'  pos base {n} <anchor {X(W/2,0)} {Y(0)}> mark @LT;')
        if not [m for m in d[1:] if m in BELOW]:P['LB'].append(f'  pos base {n} <anchor {X(W/2,100)} {Y(100)}> mark @LB;')
    F+=''.join(f'lookup {k} {{\n'+'\n'.join(v)+f'\n}} {k};\n' for k,v in P.items())+'feature mark {\n lookup LT;\n lookup LB;\n lookup LH;\n} mark;\n'
    return F,ms
def glyph(c):
    r=_glyph(c)
    if not r or '가'<=c<='힣' or c in latin.LAT or c in latin.JM or c in '█▌▒':return r
    g,W=r
    if 0x3040<ord(c)<0x3100 or 0x31F0<=ord(c)<0x3200:
        a,_,b,_=g.bounds
        if b-a>W-4:N=b-a+4;return A.translate(g,-a+2,0),N
        return g,W
    m=g.intersection(B(-60,2,400,92))
    if m.is_empty:return r
    a,_,b,_=m.bounds
    if a<-4:g=A.translate(g,-a-2,0);W+=-a-2;b+=-a-2
    if b>W+4:W=b-1
    return g,W
def _glyph(c):
    import jamo
    if c in SY and SY[c]:return SY[c]()
    if '가'<=c<='힣':return jamo.syl(c)
    if c in latin.JM:return latin.jam(c)
    if 0x3040<ord(c)<0x3100 or 0x31F0<=ord(c)<0x3200:return kana(c)
    r=base(c)
    if not r and c.upper()!=c and len(c.upper())==1:r=_glyph(c.upper())
    return r or compose(c)
