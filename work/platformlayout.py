"""Study 14. Option B. Editable platform layout, in inches. No structural capacity is inferred."""
import json,math,recess,contacts,surround,sightlines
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
    if kind=='joint':height=rise-top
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
# B01. Distances follow the retained face trace, starting at the left spring.
stations=[0.]
for a,b in zip(curve,curve[1:]):stations.append(stations[-1]+math.dist(a,b))
L=stations[-1]
spring=curve[0][1]
assert spring==curve[-1][1]
def point(s,inset=0):
    # The tangent returns extend the developed run to and from the upstage edge.
    if s<0:return rnd((-84+inset,spring+s))
    if s>L:return rnd((84-inset,spring+L-s))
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

def sweep(a,b,inner,outer=0):
    ts=[a]+[s for s in stations if a+1e-4<s<b-1e-4]+[b]
    return [point(s,outer) for s in ts]+[point(s,inner) for s in reversed(ts)]

# Straight frames, no ribs across the shoulders or into the nose.
for unit,start in [('M1',0),('M2',48)]:
    for d in [start+.375,start+47.625]:add(unit,'rail',[-48,d],[48,d])
    for x in [-47.625,47.625,-24,0,24]:
        add(unit,'rim' if abs(x)>40 else 'rib',[x,start+.75],[x,start+47.25])
a1,b1=83.25,56.
a2,b2=50.,95.25
slope=(a2-a1)/(b2-b1)
ex=T/2*math.hypot(1,slope)
ey=ex/(-slope)
diagonal=[(a1,b1-ey),(a2-ex,b2),(a2+ex,b2),(a1,b1+ey)]
for sign,wing,nose in [(-1,'L1','N1'),(1,'R1','N2')]:
    add(wing,'rim',[48.375,0],[48.375,96],sign=sign)
    add(wing,'rim',[83.625,0],[83.625,spring-.75],sign=sign,fit=True)
    add(wing,'rail',[48.75,.375],[83.25,.375],sign=sign)
    for d in [24,48]:add(wing,'rib',[48.75,d],[83.25,d],sign=sign)
    add(wing,'rail',[48.75,95.625],[64.25,95.625],sign=sign,fit=True)
    add(wing,'diagonal',[a1,b1],[a2,b2],diagonal,sign,True)
    add(nose,'rail',[0,96.375],[63.,96.375],sign=sign,fit=True)

# All legs extend from the stage to the underside of the deck. Positions,
# materials and connections need structural review before cutting or loading.
def support(items,key,role,unit,poly,h,w,l,**extra):
    pts=[rnd(p) for p in poly]
    x,d=[round(sum(p[k] for p in pts)/4,5) for k in (0,1)]
    angle=math.degrees(math.atan2(pts[1][1]-pts[0][1],pts[1][0]-pts[0][0]))
    items.append(dict(id=f'{key}{len(items)+1:02}',unit=unit,role=role,height=h,
                      x=x,d=d,poly=pts,w=w,l=l,angle=round(angle,4),**extra))
def rect(x,d):
    return [(x-1.75,d-.75),(x+1.75,d-.75),(x+1.75,d+.75),(x-1.75,d+.75)]
def corner(unit,vertical,horizontal,sx,sd):
    # Choose the adjoining faces in plan. The 3½″ leg face follows the
    # transverse member and the 1½″ face sits against the longitudinal one.
    v,h=[next(p for p in members if p['id']==f'{unit}-{n:02}') for n in (vertical,horizontal)]
    assert v['a'][0]==v['b'][0] and h['a'][1]==h['b'][1]
    x=v['a'][0]+sx*(v['width']+3.5)/2
    d=h['a'][1]+sd*(h['width']+1.5)/2
    support(legs,'J','interior',unit,rect(x,d),rise-top,3.5,1.5,corner=[v['id'],h['id']])
# Keep five stations at the M1/M2 joint. The outside pair sit inside M1
# and the three rib corners inside M2, clear of both adjoining rails.
for row in range(3):
    for vertical,sx in [(3,1),(5,-1),(6,1),(7,1),(4,-1)]:
        if row==0:corner('M1',vertical,1,sx,1)
        elif row==2:corner('M2',vertical,2,sx,-1)
        elif vertical in (3,4):corner('M1',vertical,2,sx,-1)
        else:corner('M2',vertical,1,sx,1)
for sign,unit in [(-1,'L1'),(1,'R1')]:
    for horizontal in (3,5):corner(unit,2,horizontal,-sign,1)
# Isolated floor-to-deck posts alongside both shoulder diagonals and
# beneath the broad nose. These posts do not carry the fascia.
t=.54
u,y=a1+(a2-a1)*t,b1+(b2-b1)*t
v1,v2=slope/math.hypot(1,slope),1/math.hypot(1,slope)
shoulder=[(u+d*v1+n*v2,y+d*v2-n*v1) for d,n in
          [(-1.75,.375),(1.75,.375),(1.75,1.875),(-1.75,1.875)]]
posts=[]
for unit,poly in [('L1',[(-x,d) for x,d in shoulder]),('N1',rect(-31,102.4)),
                  ('N2',rect(31,102.4)),('R1',shoulder)]:
    support(posts,'D','post',unit,poly,rise-top,3.5,1.5)
legs.extend(posts)

# Use the 1.5 in. side as the staple face. Fit each face just inside the
# surveyed polyline so its corners cannot project through the smooth wrap.
def legface(s):
    x,d=point(s)
    if s in (0,L):
        sign=1 if s==L else -1
        # Square-ended, vertical-in-plan post beside the straight outer rail.
        # Trace retreats slightly over the lower half of the face at the turn.
        u=sign*on(curve if sign<0 else curve[::-1],spring+.75,1)
        return [(sign*(u-l),d-sign*t) for t,l in [(-.75,0),(.75,0),(.75,3.5),(-.75,3.5)]]
    # Keep the back of centre post E07 square to the seam support. The
    # traced left and right sides differ slightly even at the centre.
    m=0 if s==L/2 else (on(curve,x+.75)-on(curve,x-.75))/1.5
    c=1/math.hypot(1,m)
    k=m*c
    v=min(on(curve,x+t*c)-t*k for t in (-.75,.75))
    return [(x+t*c+l*k,v+t*k-l*c) for t,l in [(-.75,0),(.75,0),(.75,3.5),(-.75,3.5)]]
def distance_at(x):
    return next(stations[i]+math.dist(a,(x,on(curve,x))) for i,(a,b) in
                enumerate(zip(curve,curve[1:])) if a[0]<=x<=b[0])
edge=[]
edge_s=[0,18,36]+[distance_at(x) for x in (-49.5,-33.5,-17.5)]+[L/2]+[
        distance_at(x) for x in (17.5,33.5,49.5)]+[L-36,L-18,L]
for i,s in enumerate(edge_s):
    unit='L1' if i<3 else 'N1' if i<6 else 'N1/N2' if i==6 else 'N2' if i<10 else 'R1'
    support(edge,'E','edge',unit,legface(s),rise-top,1.5,3.5,s=round(s,5))
legs.extend(edge)
# One vertical web below the centre seam. It runs from the straight rail
# to the rear face of E07. Check bearing and connection of both half sheets.
frontpost=min(d for x,d in edge[6]['poly'])
add('CL','joint',[0,96.75],[0,frontpost],fit=True)

# Sheet 31. Four 9 in. long-grain bands leave a full-width end for two
# cross-grain shoulder strips. The seams line up with E01/03/07/11/13.
seams=[-spring,0,36,L/2,L-36,L,L+spring]
strips=[dict(id=f'F{i+1}',sheet=31,grain='short' if i in (1,4) else 'long',
             length=round(b-a,4),blank=[65,38,73,73,38,65][i],poly=sweep(a,b,0,-.125))
        for i,(a,b) in enumerate(zip(seams,seams[1:]))]
bends=dict(jointLegs=['E01','E03','E07','E11','E13'],strips=strips,run=round(L,5),seams=seams[1:-1])
sightlines.check(recess)
standards=json.loads((here/'standards.json').read_text(encoding='utf8'))
modules={"M1":[[0,48]],"M2":[[0,48]],"M3":[[7.75,55.75]],"M4":[[23,71]],"W1":[[0,48]],"W5":[[0,48]],"W11":[[16.125,64.125]],"W15":[[30.5,78.5]],"W8":[[-3.625,44.375],[207.625,255.625]]}
# P03 is a separate decking option only. Crop the source trace to each
# [left, right, rear, front] window. Dimensions run downstage from W8.
four_sheet={
    'A1':[-72,-24,0,96], 'B1':[24,72,0,96], 'C1':[-24,24,0,96],
    'D1':[-84,-72,0,96], 'D2':[72,84,0,96], 'D3':[-24,24,96,114.5],
    'D4':[-72,-24,96,114.5], 'D5':[24,72,96,114.5]
}
data=dict(fourSheet=four_sheet,standards=standards,modules=modules,sightlines=sightlines.data,recess=recess.data,contacts=contacts.data,surround=surround.data,bends=bends,rise=rise,top=top,frame=frame,thickness=T,
          legs=legs,members=members,outline=out,option='B',status='Concept only. No load rating. Structural review required.')
if __name__=='__main__':
    (here/'platform.json').write_bytes(json.dumps(data,indent=2).encode('utf8'))
    print(len(members),'profiles',len(legs),'review stations',sum(m['blank'] for m in members),'in. gross blanks')

