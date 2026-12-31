"""Study 03. Editable platform layout, in inches. No structural capacity is inferred."""
import json,math
from pathlib import Path
here=Path(__file__).resolve().parent
curve=json.loads((here/'deck.json').read_text(encoding='utf8'))
out=[[-84,0]]+curve+[[84,0]]
members=[]
legs=[]
rise,top,frame,T=9,.75,5.25,.75
def on(line,x,axis=0):
    for a,b in zip(line,line[1:]):
        if min(a[axis],b[axis])-1e-7<=x<=max(a[axis],b[axis])+1e-7 and abs(b[axis]-a[axis])>1e-8:
            u=(x-a[axis])/(b[axis]-a[axis])
            return a[1-axis]+u*(b[1-axis]-a[1-axis])
    raise ValueError((x,axis))
def rnd(p):return [round(v,5) for v in p]
def add(unit,kind,a,b,poly=None,sign=1,fit=False):
    if poly is None:
        x,d=a;u,v=b
        assert (u==x) != (v==d)
        w,h=(.375,0) if x==u else (0,.375)
        poly=[[x-w,d-h],[u-w,v-h],[u+w,v+h],[x+w,d+h]]
    def mirror(p):return rnd([sign*p[0],p[1]])
    k=1+sum(m['unit']==unit for m in members)
    L=math.dist(a,b)
    axis=[(q-p)/L for p,q in zip(a,b)]
    offsets=[sum(q*t for q,t in zip(p,axis)) for p in poly]
    gross=max(offsets)-min(offsets)
    blank=math.ceil((gross+1)*4-1e-8)/4 if fit else round(gross,5)
    assert L>0 and L<=blank+.001 and blank<=96
    members.append(dict(id=f'{unit}-{k:02}',unit=unit,kind=kind,a=mirror(a),b=mirror(b),
                        length=round(L,5),blank=blank,fit=fit,poly=[mirror(p) for p in poly]))
def foot(unit,x,d,w=3.5,l=1.5):
    legs.append(dict(id=f'J{len(legs)+1:02}',unit=unit,x=round(x,4),d=round(d,4),w=w,l=l))
def band(outer):
    # Intersect adjacent parallel offset lines for continuous mitered polygons.
    # Vertices follow the right edge upstage to downstage, or the nose from tip to CL.
    def offset(k):
        rays=[]
        for (x,d),(u,v) in zip(outer,outer[1:]):
            dx,dd=u-x,v-d
            L=math.hypot(dx,dd)
            rays.append((x-dd*k/L,d+dx*k/L,dx,dd))
        result=[rays[0][:2]]
        for (x,d,dx,dd),(u,v,du,dv) in zip(rays,rays[1:]):
            t=((u-x)*dv-(v-d)*du)/(dx*dv-dd*du)
            result.append((x+t*dx,d+t*dd))
        x,d,dx,dd=rays[-1]
        result.append((x+dx,d+dd))
        return result
    return [outer,offset(.375),offset(.75)]
for unit,start in [('M1',0),('M2',48)]:
    for d in [start+.375,start+47.625]:add(unit,'rail',[-48,d],[48,d])
    for x in [-47.625,47.625,-32,-16,0,16,32]:
        add(unit,'rim' if abs(x)>40 else 'rib',[x,start+.75],[x,start+47.25])
for d,unit in [(.75,'M1'),(48,'M2'),(96,'M2')]:
    for x in [-48,-16,0,16,48]:foot(unit,x,d)
for sign,wing,nose in [(-1,'L1','N1'),(1,'R1','N2')]:
    trace=sorted([(sign*x,d) for x,d in curve if sign*x>=0])
    extent=on(trace,96,1)
    paths=band([(84,0),(84,trace[-1][1])]+[(on(trace,d,1),d) for d in (72,80,88,96)])
    # Clip the fitted edge at the actual seam so paired modules do not overlap.
    for path in paths:
        x,d=path[-1];u,v=path[-2]
        path[-1]=(x+(u-x)*(96-d)/(v-d),96)
    outer,mid,inner=paths
    add(wing,'rim',[48.375,0],[48.375,96],sign=sign)
    for i in range(len(outer)-1):
        add(wing,'chord' if i else 'rim',mid[i],mid[i+1],
            [outer[i],outer[i+1],inner[i+1],inner[i]],sign,True)
    for d in [.375,16,32,48,64,80,95.625]:
        da,db=d-.375,d+.375
        poly=[[48.75,da],[on(inner,da,1),da]]+[p for p in inner if da<p[1]<db]+[[on(inner,db,1),db],[48.75,db]]
        add(wing,'rib' if 1<d<95 else 'rail',[48.75,d],[on(inner,d,1),d],poly,sign,d>=64)
    foot(wing,sign*83.25,1.75,1.5,3.5)
    foot(wing,sign*83.25,48,1.5,3.5)
    foot(wing,sign*76.75,80)
    foot(wing,sign*61.25,96)
    paths=band([(extent,96)]+[(x,on(trace,x)) for x in (56,48,32,16,0)])
    outer,mid,inner=paths
    chamfer=on(outer,96.75,1)
    add(nose,'rail',[0,96.375],[on(outer,96.375,1),96.375],[[0,96],[extent,96],[chamfer,96.75],[0,96.75]],sign,True)
    for path in paths:
        x,d=path[0];u,v=path[1]
        path[0]=(x+(u-x)*(96.75-d)/(v-d),96.75)
        x,d=path[-1];u,v=path[-2]
        path[-1]=(0,d-x*(v-d)/(u-x))
    for i in range(len(outer)-1):
        add(nose,'chord',mid[i],mid[i+1],[outer[i],outer[i+1],inner[i+1],inner[i]],sign,True)
    for x in [.375,16,32,48]:
        a,b=x-.375,x+.375
        poly=[[a,96.75],[b,96.75],[b,on(inner,b)]]+[p for p in inner if a<p[0]<b]+[[a,on(inner,a)]]
        add(nose,'rim' if x==.375 else 'rib',[x,96.75],[x,on(inner,x)],poly,sign,True)
    foot(nose,sign*32,109,3.5,1.5)
foot('N1',0,113.4)
for leg in legs:
    for x in (leg['x']-leg['w']/2,leg['x']+leg['w']/2):
        assert abs(x)<=84 and leg['d']-leg['l']/2>=0 and leg['d']+leg['l']/2<=on(curve,x)+.001,leg
data=dict(rise=rise,top=top,frame=frame,thickness=T,legs=legs,members=members,outline=out)
if __name__=='__main__':
    (here/'platform.json').write_bytes(json.dumps(data,indent=2).encode('utf8'))
    print(len(members),'profiles',len(legs),'review stations',sum(m['blank'] for m in members),'in. gross blanks')

