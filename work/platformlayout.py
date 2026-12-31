"""Study 05. Editable platform layout, in inches. No structural capacity is inferred."""
import json,math,recess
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
    stock='2x4' if kind=='rib' else 'plywood'
    width,height=(1.5,3.5) if stock=='2x4' else (T,frame)
    if poly is None:
        x,d=a;u,v=b
        assert (u==x) != (v==d)
        w,h=(width/2,0) if x==u else (0,width/2)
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
                        material=stock,width=width,height=height,bottom=rise-top-height,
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
# B01. Distances follow the retained face trace, starting at the left spring.
stations=[0.]
for a,b in zip(curve,curve[1:]):stations.append(stations[-1]+math.dist(a,b))
L=stations[-1]
def point(s,inset=0):
    i=next((i for i,d in enumerate(stations[1:]) if d>=s-1e-8),len(curve)-2)
    a,b=curve[i:i+2]
    t=(s-stations[i])/(stations[i+1]-stations[i])
    x,d=[u+t*(v-u) for u,v in zip(a,b)]
    def normal(i):
        if i<0:return (1,0)
        if i>=len(curve)-1:return (-1,0)
        (u,v),(q,r)=curve[i:i+2];le=stations[i+1]-stations[i]
        return (r-v)/le,(u-q)/le
    def vec(j):
        l=normal(j-1);r=normal(j);den=1+sum(u*v for u,v in zip(l,r))
        return [(u+v)/den for u,v in zip(l,r)]
    nx,nd=[u+t*(v-u) for u,v in zip(vec(i),vec(i+1))]
    return rnd([x+nx*inset,d+nd*inset])
def sweep(a,b,inner,outer=0,side=0):
    ts=[a]+[s for s in stations if a+1e-4<s<b-1e-4]+[b]
    def run(z):
        pts=[point(s,z) for s in ts]
        if side==-1:pts.insert(0,[-84+z,0])
        if side==1:pts.append([84-z,0])
        return pts
    return run(outer)+run(inner)[::-1]
# The working trace is slightly asymmetric. Use the common inside extent
# for each mirrored leg pair, so that no front corner pushes the wrap out.
def facepoint(s):
    if s<=0:return (84,curve[0][1]+s)
    u,d=point(s);v,y=point(L-s)
    return (min(-u,v),min(d,y))
def legface(s):
    # 3.5 in. wide outer chord, 1.5 in. deep. Shoulder tightness is a
    # template check. Do not set the middle of a square face on a tangent.
    if s==L/2:
        y=min(on(curve,x) for x in [-1.75,1.75])
        return [(1.75,y),(-1.75,y),(-1.75,y-1.5),(1.75,y-1.5)]
    lo,hi=0,2
    for _ in range(30):
        t=(lo+hi)/2
        a=facepoint(s-t);b=facepoint(s+t)
        if math.dist(a,b)<3.5:lo=t
        else:hi=t
    nx,nd=(a[1]-b[1])/3.5,(b[0]-a[0])/3.5
    return [a,b,(b[0]+1.5*nx,b[1]+1.5*nd),(a[0]+1.5*nx,a[1]+1.5*nd)]
def joint(p,q):
    (x,d),(u,v)=p[3],p[2];(X,D),(U,V)=q[3],q[2]
    a,b,c,e=u-x,v-d,U-X,V-D
    t=((X-x)*e-(D-d)*c)/(a*e-b*c)
    return x+t*a,d+t*b
spring=curve[0][1]
edge_s=[d-spring for d in [1.75,21.5,42,61]]+[8,18,28,36,50,65,80,94,L/2]
faces=[legface(s) for s in edge_s]
corners=[joint(a,b) for a,b in zip(faces[3:],faces[4:])]
# Use each leg back as a supporting line of the inset 3/4 in. rim.
# The first four edge stations share one straight rim per side.
perimeter=[(82.5,0)]+corners+[(0,faces[-1][-1][1])]
assert 96<corners[4][1]<96.75
wingline=perimeter[:5]+[(on(perimeter,96,1),96)]
noseline=[(on(perimeter,96.75,1),96.75)]+perimeter[6:]
for sign,wing,nose in [(-1,'L1','N1'),(1,'R1','N2')]:
    paths=band(wingline)
    for path in paths:
        x,d=path[-1];u,v=path[-2]
        path[-1]=(x+(u-x)*(96-d)/(v-d),96)
    outer,mid,inner=paths
    add(wing,'rim',[48.375,0],[48.375,96],sign=sign)
    for i in range(len(outer)-1):
        add(wing,'chord' if i else 'rim',mid[i],mid[i+1],
            [outer[i],outer[i+1],inner[i+1],inner[i]],sign,True)
    for d in [.375,16,32,48,64,80,95.625]:
        half=.75 if 1<d<95 else .375
        da,db=d-half,d+half
        poly=[[48.75,da],[on(inner,da,1),da]]+[p for p in inner if da<p[1]<db]+[[on(inner,db,1),db],[48.75,db]]
        add(wing,'rib' if 1<d<95 else 'rail',[48.75,d],[on(inner,d,1),d],poly,sign,d>=64)
    paths=band(noseline)
    outer,mid,inner=paths
    end=wingline[-1][0];chamfer=noseline[0][0]
    # Keep this short rail end straight, just inside the meeting of the rims.
    add(nose,'rail',[0,96.375],[(end+chamfer)/2,96.375],[[0,96],[end,96],[chamfer,96.75],[0,96.75]],sign,True)
    for path in paths:
        x,d=path[0];u,v=path[1]
        path[0]=(x+(u-x)*(96.75-d)/(v-d),96.75)
        x,d=path[-1];u,v=path[-2]
        path[-1]=(0,d-x*(v-d)/(u-x))
    for i in range(len(outer)-1):
        add(nose,'chord',mid[i],mid[i+1],[outer[i],outer[i+1],inner[i+1],inner[i]],sign,True)
    for x in [.375,16,32,48]:
        half=.375 if x==.375 else .75
        a,b=x-half,x+half
        pp=[[a,96.75],[b,96.75],[b,on(inner,b)]]+[p for p in inner if a<p[0]<b][::-1]+[[a,on(inner,a)]]
        add(nose,'rim' if x==.375 else 'rib',[x,96.75],[x,on(inner,x)],pp,sign,True)
for j in legs:
    x,d,w,l=j['x'],j['d'],j['w']/2,j['l']/2
    j.update(role='interior',height=rise-top-frame,angle=0,poly=[[x-w,d-l],[x+w,d-l],[x+w,d+l],[x-w,d+l]])
edge=[]
for order in range(25):
    sig=-1 if order<=12 else 1
    i=min(order,24-order)
    s=edge_s[i] if sig<0 else L-edge_s[i]
    pts=[rnd((sig*x,d)) for x,d in faces[i]]
    if sig>0:pts=[pts[k] for k in (1,0,3,2)]
    x,d=[round(sum(p[k] for p in pts)/4,5) for k in (0,1)]
    angle=math.degrees(math.atan2(pts[1][1]-pts[0][1],pts[1][0]-pts[0][0]))
    if i==12:unit='N1/N2';contact='N1-06 / N2-06'
    else:
        unit=('L1' if sig<0 else 'R1') if i<8 else ('N1' if sig<0 else 'N2')
        contact=f'{unit}-{(max(2,i-1) if i<8 else i-6):02}'
    edge.append(dict(id=f'E{order+1:02}',unit=unit,role='edge',height=rise-top,
        x=x,d=d,poly=pts,w=3.5,l=1.5,s=round(s,5),angle=round(angle,4),contact=contact))
legs.extend(edge)
seams=[0,28,L/2,L-28,L]
strips=[dict(id=f'F{i+1}',sheet=31,grain='long',length=round(b-a+(curve[0][1] if i in (0,3) else 0),4),
             blank=[93,82,82,93][i],poly=sweep(a,b,0,-.125,[-1,0,0,1][i]))
        for i,(a,b) in enumerate(zip(seams,seams[1:]))]
bends=dict(jointLegs=['E07','E13','E19'],strips=strips,run=round(L,5),seams=seams[1:-1])
data=dict(recess=recess.data,bends=bends,rise=rise,top=top,frame=frame,thickness=T,legs=legs,members=members,outline=out)
if __name__=='__main__':
    (here/'platform.json').write_bytes(json.dumps(data,indent=2).encode('utf8'))
    print(len(members),'profiles',len(legs),'review stations',sum(m['blank'] for m in members),'in. gross blanks')

