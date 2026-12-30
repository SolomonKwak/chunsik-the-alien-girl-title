# 자막체 콘셉트 규칙: 한글과 같이 꺾이는 획의 바깥 모서리만 43 깎고, 닫힌 네모와 획 끝은 그대로 둔다.
import math,pathops
from fontTools.pens.recordingPen import RecordingPen,DecomposingRecordingPen
def union(val):
    p=pathops.Path();r=RecordingPen();r.value=val;r.replay(p.getPen());p.simplify(fix_winding=True,keep_starting_points=False,clockwise=True)
    o=RecordingPen();p.draw(o);return o.value
def segs(val):
    C=[];c=None
    for op,a in val:
        if op=='moveTo':c=[a[0],[]]
        elif op=='lineTo':c[1].append(('l',a))
        elif op=='qCurveTo':
            if a[-1] is None:
                e=((a[-2][0]+a[0][0])/2,(a[-2][1]+a[0][1])/2);C.append((e,[('q',tuple(a[:-1])+(e,))]));c=None;continue
            c[1].append(('q',a))
        elif op=='curveTo':c[1].append(('c',a))
        elif op in('closePath','endPath'):
            if c is None:continue
            s,L=c;e=L[-1][1][-1] if L else s
            if math.dist(e,s)>.5:L.append(('l',(s,)))
            C.append((s,L))
    return C
def chamfer(val,size=43):
    val=union(val);out=[];n=0
    for s,L in segs(val):
        L=[x for i,x in enumerate(L)];P=[s]+[x[1][-1] for x in L];m=len(L)
        if m<3:out.append((s,L));continue
        # 꼭짓점 i = L[i-1]의 끝 = L[i]의 시작
        info={}
        for i in range(m):
            a,b=L[i-1],L[i];q=P[i]
            if a[0]!='l' or b[0]!='l':
                # 곡선과 만나는 꼭짓점은 접선으로 본다
                pa=a[1][-2] if len(a[1])>1 else P[(i-1)%m];pb=b[1][0]
            else:pa,pb=P[(i-1)%m],P[i+1]
            u=(q[0]-pa[0],q[1]-pa[1]);v=(pb[0]-q[0],pb[1]-q[1]);lu,lv=math.hypot(*u),math.hypot(*v)
            if lu<1 or lv<1:continue
            cr=(u[0]*v[1]-u[1]*v[0])/lu/lv;info[i]=(q,(u[0]/lu,u[1]/lu),(v[0]/lv,v[1]/lv),cr,lu if a[0]=='l' else 0,lv if b[0]=='l' else 0)
        area=sum(P[i][0]*P[(i+1)%m][1]-P[(i+1)%m][0]*P[i][1] for i in range(m));sg=1 if area>0 else -1
        cut={}
        for i,(q,u,v,cr,lu,lv) in info.items():
            if cr*sg<.93:continue
            best=None
            for j,(r,u2,v2,cr2,_,_) in info.items():
                if cr2*sg>-.8 or j==i:continue
                d=(r[0]-q[0],r[1]-q[1]);x=-(d[0]*u[0]+d[1]*u[1]);y=d[0]*v[0]+d[1]*v[1]
                if 35<x<175 and 35<y<175 and u2[0]*v[0]+u2[1]*v[1]<-.9 and v2[0]*u[0]+v2[1]*u[1]<-.9:best=max(x,y) if best is None else min(best,max(x,y));bx=(x,y)
            if best is None:continue
            t=min(bx);k=min(size,.45*t)
            if lu>t*1.35+0 and lv>t*1.35:cut[i]=k
        if not cut:out.append((s,L));continue
        n+=len(cut);N=[];st=None
        for i in range(m):
            q=P[i]
            if i in cut:
                k=cut[i];_,u,v,*_=info[i];p1=(q[0]-u[0]*k,q[1]-u[1]*k);p2=(q[0]+v[0]*k,q[1]+v[1]*k)
                if i==0:st=p2;last=p1
                else:N[-1]=('l',(p1,));N.append(('l',(p2,)))
            elif i==0:st=q;last=None
            N.append(L[i])
        if last is not None:N[-1]=('l',(last,))
        out.append((st,N))
    r=[]
    for s,L in out:
        r.append(('moveTo',(s,)))
        for t,a in L:r.append(({'l':'lineTo','q':'qCurveTo','c':'curveTo'}[t],a))
        r.append(('closePath',()))
    return r,n
def flat(val,n=6):
    C=[]
    from fontTools.pens.basePen import decomposeQuadraticSegment as dq
    for s,L in segs(val):
        p=[s]
        for t,a in L:
            if t=='l':p.append(a[0])
            elif t=='q':
                for c,e in dq(a):
                    q=p[-1]
                    for i in range(1,n+1):
                        k=i/n;p.append(((1-k)**2*q[0]+2*k*(1-k)*c[0]+k*k*e[0],(1-k)**2*q[1]+2*k*(1-k)*c[1]+k*k*e[1]))
        C.append(p)
    return C
def bold(val,d):
    from shapely.geometry import Polygon
    from shapely.geometry.polygon import orient
    g=None
    for p in sorted(flat(union(val)),key=lambda p:-abs(Polygon(p).area) if len(p)>2 else 0):
        if len(p)<3:continue
        q=Polygon(p).buffer(0);g=q if g is None else g.symmetric_difference(q)
    if g is None:return val
    g=g.buffer(d,join_style=2,mitre_limit=2).simplify(.7);r=[]
    for q in(g.geoms if hasattr(g,'geoms') else [g]):
        if q.is_empty:continue
        q=orient(q,-1)
        for ring in[q.exterior,*q.interiors]:
            c=list(ring.coords)[:-1];r.append(('moveTo',(c[0],)));r+=[('lineTo',(x,)) for x in c[1:]];r.append(('closePath',()))
    return r
