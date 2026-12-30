import sys
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from shapely.geometry.polygon import orient
from jamo import *
from latin import LAT,JM,L_,jam
SC=8.2;SB=3;YB=-40;VER='1.300'
def out(g,w,sb=SB):
    adv=round((w+2*sb)*SC);p=TTGlyphPen(None)
    if g is None:return p.glyph(),adv
    for q in(g.geoms if hasattr(g,'geoms') else [g]):
        if q.geom_type!='Polygon' or q.area<1:continue
        q=orient(q,-1)  # y를 뒤집으면 바깥이 시계 방향이 되도록 아래서 다시 뒤집는다
        for r in [q.exterior,*q.interiors]:
            pts=[]
            for x,y in list(r.coords)[:-1]:
                X=round((x+sb+SH*(H/2-y))*SC);Y=round((H-y)*SC+YB)
                if not pts or pts[-1]!=(X,Y):pts.append((X,Y))
            if pts[0]==pts[-1]:pts.pop()
            # 일직선 위의 점 제거
            k=[pts[i] for i in range(len(pts)) if (pts[i][0]-pts[i-1][0])*(pts[(i+1)%len(pts)][1]-pts[i][1])!=(pts[i][1]-pts[i-1][1])*(pts[(i+1)%len(pts)][0]-pts[i][0])]
            if len(k)<3:continue
            k=k[::-1]
            p.moveTo(k[0]);[p.lineTo(t) for t in k[1:]];p.closePath()
    return p.glyph(),adv
G={};M={};cm={}
def add(n,g,w,cps,sb=SB):
    G[n],M[n]=out(g,w,sb)
    for c in cps:cm[c]=n
nd=U(B(0,0,60,94)).difference(B(14,14,46,80));add('.notdef',nd,60,[])
add('space',None,30,[32,0xA0]);add('ispace',None,80,[0x3000])
FW={'?':0xFF1F,'!':0xFF01,'~':0xFF5E}
for c in LAT:
    r=L_(c);assert r,c
    cps=[ord(c)]+([ord(c.lower())] if c.isalpha() and (c.isascii() or c in 'ÉÑÜ') else [])+([FW[c]] if c in FW else [])+([0x301C] if c=='~' else [])+([0x30FB] if c=='·' else [])+([0x22EF] if c=='…' else [])+([0x2212] if c=='-' else [])+([0x2665-0,0x2764] if c=='♥' else [])
    add('u%04X'%ord(c),r[0],r[1],cps,3.4)
for c in JM:
    g,w=jam(c);add('u%04X'%ord(c),g,w,[ord(c)])
# 확장 글자(ext.py): 라틴 확장·그리스·키릴·가나·기호·전각
import ext,unicodedata
def cand():
    for a,z in((0xA1,0x24F),(0x1E00,0x1EFF),(0x370,0x3FF),(0x400,0x4FF),(0x3041,0x30FF),(0x31F0,0x31FF)):yield from range(a,z+1)
    yield from map(ord,ext.SY);yield from map(ord,ext.ALIAS);yield from range(0xFF01,0xFF5F);yield from (0xFFE0,0xFFE1,0xFFE5,0xFFE6,0x2002,0x2003,0x2009,0x202F,0x200B)
EXT={}
for u in cand():
    if u in cm:continue
    c=chr(u);k=c
    if u in(0x2002,0x2009,0x202F):cm[u]='space';continue
    if u==0x2003:cm[u]='ispace';continue
    if u==0x200B:continue
    if c in ext.ALIAS:k=ext.ALIAS[c]
    elif 0xFF00<u:k=unicodedata.normalize('NFKC',c)
    elif c not in ext.SY and not 0x3040<u<0x3200:
        k='ẞ' if c=='ß' else 'S' if c=='ſ' else c.upper() if len(c.upper())==1 else c
        k=ext.SAME.get(k,k);d=unicodedata.normalize('NFD',k)
        kk=unicodedata.normalize('NFC',ext.SAME.get(d[0],d[0])+d[1:]);k=kk if len(kk)==1 else k
    if ord(k) in cm:cm[u]=cm[ord(k)];continue
    try:r=ext.glyph(k)
    except KeyError:r=None
    if not r:continue
    add('u%04X'%ord(k),r[0],r[1],[u] if u==ord(k) else [u,ord(k)],3.4 if not 0x3040<u<0x3200 else SB);EXT[u]=k
import deva
if '--kanji' in sys.argv:
    import kanji
    jf=kanji.src().getBestCmap();E=lambda c,e:c.encode(e,'ignore')
    KJ=[c for c in jf if 0x4E00<=c<=0x9FFF and ((lambda x:len(x)==2 and 0x88<=x[0]<=0x98)(E(chr(c),'shift_jis')))]
    KJ+=[ord(c) for c in open('used_kanji.txt',encoding='utf8').read() if ord(c) in jf and ord(c) not in set(KJ)]
    for c in KJ:
        g,w=kanji.kan(chr(c));add('u%04X'%c,g,w,[c])
    print('한자',len(KJ))
DVFEA=deva.build(add,cm)
LF,LM=ext.latmarks(add,cm,EXT);DVFEA=LF+DVFEA.replace(' GlyphClassDef [',' GlyphClassDef [',1).replace('],,[','],,['+' '.join(LM)+' ',1)
for q,z in((0x237,'J'),(0x259,'Ə'),(0x256,'Đ'),(0x140,'Ŀ'),(0x292,'Ʒ'),(0x253,'Ɓ'),(0x257,'Ɗ'),(0x254,'Ɔ'),(0x25B,'Ɛ'),(0x272,'Ɲ'),(0x275,'Ɵ')):cm[q]=cm[ord(z)]
print('확장 글자',len(EXT),'문자코드',len(cm))
for c in range(0xAC00,0xD7A4):
    g,w=syl(chr(c));add('u%04X'%c,g,w,[c])
order=list(G)
fb=FontBuilder(1000,isTTF=True);fb.setupGlyphOrder(order);fb.setupCharacterMap(cm);fb.setupGlyf(G)
gt=fb.font['glyf']
fb.setupHorizontalMetrics({n:(M[n],gt[n].xMin if gt[n].numberOfContours else 0) for n in order})
fb.setupHorizontalHeader(ascent=960,descent=-240,lineGap=0)
KO='외계소녀춘식이 타이틀체';EN='Chunsik the Alien Girl Title'
cr='Copyright 2026 WSC Studio (https://wsc-studio.com)'
com=dict(copyright=cr,version='Version '+VER,manufacturer='WSC Studio',designer='Kwak Se-hyeon',vendorURL='https://wsc-studio.com/chunsikche/',licenseDescription='Free for personal and commercial use in video, print, web and apps. The font file may not be sold, modified or redistributed as another font.',licenseInfoURL='https://wsc-studio.com/chunsikche/#title',uniqueFontIdentifier=VER+';WSC;ChunsikTheAlienGirlTitle-Black',psName='ChunsikTheAlienGirlTitle-Black')
fb.setupNameTable(dict(familyName={'en':EN,'ko':KO},styleName={'en':'Regular','ko':'Regular'},fullName={'en':EN,'ko':KO},**com))
fb.setupOS2(version=4,sTypoAscender=960,sTypoDescender=-240,sTypoLineGap=0,usWinAscent=960,usWinDescent=240,usWeightClass=900,fsSelection=0x40|0x80,fsType=0,achVendID='WSC ',sCapHeight=round(94*SC+YB),sxHeight=round(94*SC+YB),ulUnicodeRange1=(1<<0)|(1<<28)|(1<<31),ulUnicodeRange2=(1<<(52-32))|(1<<(56-32))|(1<<(48-32)),ulCodePageRange1=1|(1<<19))
fb.setupPost(underlinePosition=-150,underlineThickness=60);fb.setupMaxp()
f=fb.font;f['head'].fontRevision=1.3
import kern;kern.add(f,DVFEA)
fn=sys.argv[1];fb.save(fn)
from fontTools.ttLib import TTFont
t=TTFont(fn);print(len(order),t['head'].xMin,t['head'].yMin,t['head'].xMax,t['head'].yMax,sum(len(t['glyf'][n].coordinates) for n in order if t['glyf'][n].numberOfContours))
t.flavor='woff2';t.save(fn.replace('.ttf','.woff2'))
