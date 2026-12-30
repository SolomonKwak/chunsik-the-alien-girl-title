# 타이틀체 한자: Noto Sans JP 가장 굵은 획을 로고 높이에 맞추고 획을 더 굵혀 같은 기울기로 눕힌다
import os
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont as inst
from fontTools.pens.recordingPen import DecomposingRecordingPen as D
from shapely.geometry import Polygon
from shapely import affinity
import sys
import concept
from latin import *
_f=None
def src():
    global _f
    if _f is None:
        _f=inst(TTFont('NotoSansJP.ttf'),{'wght':900});_f.gs=_f.getGlyphSet()
    return _f
def kan(c):
    f=src();n=f.getBestCmap().get(ord(c))
    if not n:return None
    p=D(f.gs);f.gs[n].draw(p);g=None
    for q in sorted(concept.flat(concept.union(p.value),4),key=lambda q:-abs(Polygon(q).area) if len(q)>2 else 0):
        if len(q)<3:continue
        q=Polygon(q).buffer(0);g=q if g is None else g.symmetric_difference(q)
    a,b,c2,d=g.bounds;H_=d-b
    # 한 글자마다 위아래를 로고 높이에 맞춘다(납작한 글자는 비율 유지)
    ky=94/H_ if H_>760 else 94/930;kx=min(96/930*1.02,98/(c2-a)) if True else 0
    g=affinity.scale(g,kx,-ky,origin=(0,0));a,b,c2,d=g.bounds
    dy=-b if H_>760 else 47-(b+d)/2
    g=affinity.translate(g,47-(a+c2)/2,dy);r=g.area/((c2-a)*(d-b));e=.6 if r<.5 else .15 if r<.62 else -.35
    g=g.buffer(e,join_style=2,mitre_limit=2).intersection(B(-3,0,97,94))
    return g.simplify(.25),94
