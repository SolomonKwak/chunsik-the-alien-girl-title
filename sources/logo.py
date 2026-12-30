import re
from fontTools.svgLib.path import parse_path
from fontTools.pens.recordingPen import RecordingPen
from shapely.geometry import Polygon
from shapely import affinity
from shapely.ops import unary_union
def flat(d,n=14):
    p=RecordingPen();parse_path(d,p);C=[];c=[]
    for op,a in p.value:
        if op=='moveTo':
            if c:C.append(c)
            c=[a[0]]
        elif op=='lineTo':c.append(a[0])
        elif op=='curveTo':
            p0=c[-1];p1,p2,p3=a
            for i in range(1,n+1):
                t=i/n;u=1-t;c.append(tuple(u**3*p0[k]+3*u*u*t*p1[k]+3*u*t*t*p2[k]+t**3*p3[k] for k in(0,1)))
        elif op in('closePath','endPath'):
            C.append(c);c=[]
    if c:C.append(c)
    return C
def pieces(fn):
    s=open(fn).read();o=[]
    for m in re.finditer(r'<(path|polygon)( class="(\w+)")? (?:d|points)="([^"]+)"',s):
        if m[1]=='path':cs=flat(m[4])
        else:
            v=[float(x) for x in re.findall(r'-?[\d.]+',m[4])];cs=[list(zip(v[::2],v[1::2]))]
        g=None
        for c in cs:
            if len(c)<3:continue
            q=Polygon(c).buffer(0);g=q if g is None else g.symmetric_difference(q)
        o.append((m[3],g))
    return o
