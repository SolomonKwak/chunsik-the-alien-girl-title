# 언어별 공식 이름: ko 외계소녀춘식이 · en Chunsik the Alien Girl · ja 宇宙少女チュンシク · zh-Hant 外星少女春植 (그 밖의 언어는 영어 이름)
import sys
from fontTools.ttLib import TTFont
JA,TW,HK,KO=0x411,0x404,0xC04,0x412
def add(f,m):
    n=f['name']
    for r in [x for x in n.names if x.platformID==3 and x.langID==KO and x.nameID in(1,2,4,16,17)]:
        for L in(JA,TW,HK):
            s=r.toUnicode()
            for a,b in m[JA if L==JA else TW]:s=s.replace(a,b)
            assert not any('가'<=c<='힣' for c in s),s
            n.setName(s,r.nameID,3,1,L)
SUB={JA:[('외계소녀춘식이체','宇宙少女チュンシク体'),('세미볼드','セミボールド'),('기울임','斜体'),('보통','標準')],TW:[('외계소녀춘식이체','外星少女春植體'),('세미볼드','半粗體'),('기울임','斜體'),('보통','標準')]}
TIT={JA:[('외계소녀춘식이 타이틀체','宇宙少女チュンシク タイトル体')],TW:[('외계소녀춘식이 타이틀체','外星少女春植標題體')]}
if __name__=='__main__':
    k,a,b=sys.argv[1:4];f=TTFont(a);add(f,SUB if k=='sub' else TIT);N=f['name']
    if k=='sub':
        for r in N.names:
            s=r.toUnicode()
            if '2.8' in s:r.string=s.replace('2.800','2.900').replace('2.8','2.9')
        f['head'].fontRevision=2.9
    else:
        for r in N.names:
            s=r.toUnicode()
            if '1.300' in s:r.string=s.replace('1.300','1.500')
        f['head'].fontRevision=1.5
        N.names=[r for r in N.names if r.platformID==3]
        for L in(KO,JA,TW,HK,0x409):
            if L==0x409:N.setName('Chunsik the Alien Girl Title Regular',4,3,1,L)
        N.setName('ChunsiktheAlienGirlTitle-Regular',6,3,1,0x409);N.setName('1.500;WSC;ChunsiktheAlienGirlTitle-Regular',3,3,1,0x409)
        o=f['OS/2'];o.usWeightClass=400;o.fsSelection=0x40;o.sTypoAscender,o.sTypoDescender,o.sTypoLineGap=880,-120,0
        from fontTools.ttLib import newTable
        from fontTools.ttLib.tables.ttProgram import Program
        g=newTable('gasp');g.version=1;g.gaspRange={0xFFFF:0x000F};f['gasp']=g
        p=newTable('prep');p.program=Program();p.program.fromAssembly(['PUSHW[]','511','SCANCTRL[]','PUSHB[]','4','SCANTYPE[]']);f['prep']=p
        m=newTable('meta');m.data={'dlng':'Kore, Latn','slng':'Kore, Latn, Cyrl, Grek, Jpan, Deva'};f['meta']=m
        for L in {r.langID for r in N.names if r.platformID==3 and r.nameID==0}:
            N.setName('Copyright 2026 The Chunsik the Alien Girl Title Project Authors (https://github.com/SolomonKwak/chunsik-the-alien-girl-title)',0,3,1,L);N.setName('This Font Software is licensed under the SIL Open Font License, Version 1.1. This license is available with a FAQ at: https://openfontlicense.org',13,3,1,L);N.setName('https://openfontlicense.org',14,3,1,L)
    f.save(b)
    for r in N.names:
        if r.platformID==3 and r.nameID in(0,1,2,4,5,13,16,17):print(hex(r.langID),r.nameID,r.toUnicode()[:110])
