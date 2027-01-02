"""P03 only. Render the review overlay and two supplemental vector sheets."""
from pathlib import Path
import json, math, os
os.chdir(Path(__file__).resolve().parent)
exec(Path('dispo.py').read_text(encoding='utf8').split('def head(')[0]
     .replace("'deck.pdf'","'alternate15.pdf'"))
from fractions import Fraction

def inches(n):
    if n<0:return "−"+inches(-n)
    q,r=divmod(round(n*16),16)
    return (str(q) if q or not r else '')+(' ' if q and r else '')+(str(Fraction(r,16)) if r else '')+'″'

deck=json.loads(Path('platform.json').read_text(encoding='utf8'))
windows=deck['fourSheet']
assert windows['C1']==[-24,24,0,96] and windows['D3']==[-24,24,96,114.5]
assert (deck['top'],deck['rise'])==(.75,9)
trace=deck['outline']
def clip(poly,box):
    for axis,limit,direction in [(0,box[0],1),(0,box[1],-1),(1,box[2],1),(1,box[3],-1)]:
        result=[]
        for p,q in zip(poly,poly[1:]+poly[:1]):
            a=(p[axis]-limit)*direction
            b=(q[axis]-limit)*direction
            if a>=0:result.append(p)
            if a*b<0:result.append([x+(y-x)*a/(a-b) for x,y in zip(p,q)])
        poly=result
    return poly
def area(poly):
    return abs(sum(a*d-b*c for (a,b),(c,d) in zip(poly,poly[1:]+poly[:1]))/2)
panels={k:clip(trace,b) for k,b in windows.items()}
assert abs(sum(map(area,panels.values()))-area(trace))<1e-6
assert area(panels['C1'])==4608
members=[];boxes={}
def put(unit,x1,x2,d1,d2,kind='rail'):
    box=[x1,x2,d1,d2]
    poly=clip(panels[unit],box)
    width=1.5 if kind=='rib' else .75
    height={'rib':3.5,'rail':5.25,'web':8.25}[kind]
    length=max(max(coords)-min(coords) for coords in zip(*poly))
    assert min(x2-x1,d2-d1)==width and 0<length<=96
    key='Q%02d'%(len(members)+1)
    assert all(area(clip(p['poly'],box))<1e-6 for p in members)
    boxes[key]=box
    members.append(dict(id=key,unit=unit,kind=kind,poly=poly,bottom=8.25-height,
        height=height,material='2x4' if kind=='rib' else 'plywood',length=length,width=width))
for unit in ('C1','A1','B1'):
    x,u,_,_=windows[unit]
    put(unit,x,x+.75,0,96)
    put(unit,u-.75,u,0,96)
    for d in [0,95.25]:put(unit,x+.75,u-.75,d,d+.75)
    for d in [24,48,72]:put(unit,x+.75,u-.75,d-.75,d+.75,'rib')
put('D1',-72.75,-72,0,96)
put('D2',72,72.75,0,96)
for unit in ('D4','D3','D5'):
    x,u,_,_=windows[unit]
    put(unit,x,u,96,96.75)
    if x>=-24:put(unit,x,x+.75,96.75,114.5,'web')
    if u<=24:put(unit,u-.75,u,96.75,114.5,'web')

# Derive every internal joint from the clipped tops. Verify both edges
# along the entire theoretical joint at the timber contact line.
def interval(poly,axis,x):
    v=[p[1-axis] for p in poly if abs(p[axis]-x)<1e-6]
    return (min(v),max(v)) if len(v)>=2 else None
seams=[]
for a,pa in windows.items():
    for b,pb in windows.items():
        for axis in (0,1):
            x=pa[axis*2+1]
            if x!=pb[axis*2]:continue
            i,j=[interval(panels[k],axis,x) for k in (a,b)]
            if not i or not j:continue
            lo,hi=max(i[0],j[0]),min(i[1],j[1])
            if hi-lo<1.e-6:continue
            for unit in (a,b):
                runs=[interval(p['poly'],axis,x) for p in members if p['unit']==unit]
                edge=lo
                for l,h in sorted(r for r in runs if r):
                    if l<=edge+1.e-6:edge=max(edge,h)
                assert edge>=hi-1.e-6,(unit,x,edge,hi)
            pt=lambda t:[x,t] if axis==0 else [t,x]
            seams.append(dict(id=a+' / '+b,a=pt(lo),b=pt(hi),length=hi-lo))
assert len(seams)==9
data=dict(members=members,seams=seams,status='P03 concept only. No leg or restraint schedule. No cut release.')
Path('alternate15.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf8')

blue='#26599b'; rust='#a13d24'
def title(n,heading,subtitle):
    lab(40,752,'THEATRE NORTHWEST    /    LIARS AT A FUNERAL',11,teal,'b')
    lab(1184,752,'STUDY 15    /    FOUR-SHEET OPTION    /    C0'+str(n),11,teal,'b','r')
    ln(40,740,1184,740,teal,1.4)
    lab(40,699,heading,25,ink,'b')
    lab(40,673,subtitle,12,steel)
    box(911,692,273,32,hot)
    lab(1047,703,'CONCEPT ONLY    /    HOLD CUTS',11,rust,'b','c')
    ln(40,49,1184,49,rule)
    lab(40,26,'P03 only    /    Keep the five-sheet framing and material count separate.',10.5,steel)
    lab(1184,26,'Dimensions in inches    /    Do not scale    /    No load rating',10.5,steel,'r','r')
def note(x,y,w,name,body):
    lab(x,y,name,13,teal,'b')
    return para(x,y-22,w,body,11.4,ink,16.5)

title(5,'P03   /   Seam supports under eight top pieces',
      'Centre C1 with its 48″ end against W8. The audience is below. The original traced plywood edge sets the curve.')
k=4.45;X=lambda x:430+k*x;Y=lambda d:616-k*d
for u,v in panels.items():
    polygon([(X(x),Y(y)) for x,y in v],{'A1':'#ebf2fa','B1':'#ebf2fa','C1':'#e5f3ea'}.get(u,'#fff1da'),steel,.65)
for p in members:
    polygon([(X(x),Y(y)) for x,y in p['poly']],dict(rail=teal,rib=blue,web=rust)[p['kind']],white,.4)
for s in seams:
    (x,y),(r,t)=s['a'],s['b']
    ln(X(x),Y(y),X(r),Y(t),white,.85,[2,2])
for u,x,d in [('D1',-78,36),('A1',-48,36),('C1',0,36),('B1',48,36),('D2',78,36),
              ('D4',-38,102),('D3',0,105),('D5',38,102)]:
    lab(X(x),Y(d)-4,u,13,ink,'b','c')
for a,b in [(-84,-72),(-72,-24),(-24,24),(24,72),(72,84)]:
    ln(X(a),634,X(b),634,steel,.7)
    for x in (a,b):ln(X(x),619,X(x),638,steel,.5)
    lab(X((a+b)/2),640,inches(b-a),10.5,ink,'b','c')
for d in [0,24,48,72,96]:
    lab(47,Y(d)-4,inches(d),10,steel,'b','r')
for x,col,text in [(58,teal,'5¼″ ply frame'),(264,blue,'2×4 rib'),(425,rust,'8¼″ floor web'),(620,steel,'Plywood outline')]:
    box(x,76,20,7,col);lab(x+26,75,text,11,ink,'b')
ln(835,69,835,648,rule)
note(855,630,315,'C1   /   Keep whole','Q01–07 show a reference 48″ × 96″ riser with three internal ribs. Verify the actual stock unit, legs and joint faces before reuse.')
note(855,505,315,'A1 and B1   /   Fit to the trace','Side frames share the 24″ rib grid. Each gets its own rail along C1. Adjacent 12″ strips D1 and D2 have separate inner rails. Profile ends to the plywood template.')
note(855,366,315,'D4, D3 and D5   /   Nose','Provide a straight rear rail per nose piece. Two floor webs meet under each short seam at 24″ either side of centre. Keep the curved edge rimless.')
box(851,77,333,160,hot)
lab(866,214,'SEAM SUPPORTS ONLY',12,rust,'b')
para(866,191,300,'Do not transfer P06 leg stations. Rework outer tips, post seats, wrap joints, legs, floor screws and module restraint around this layout. No capacity or purchase allowance is established.',11.8,ink,17)
c.showPage()

title(6,'P03   /   Check the joints and tapered ends',
      'Measure X from centreline and depth from the face of W8. Lengths follow the trace to the nearest 1/16″.')
lab(40,621,'Nine straight joints   /   top plan',15,ink,'b')
for i,row in enumerate([['TOPS','START   X, D','END   X, D','RUN']]+[[s['id'],', '.join(map(inches,s['a'])),', '.join(map(inches,s['b'])),inches(s['length'])] for s in seams]):
    y=572-31*i
    box(40,y,554,31,ink if i==0 else mist if i%2 else pale)
    for x,t in zip([50,151,318,488],row):lab(x,y+11,t,11.5,white if i==0 else ink,'b' if not i or x==50 else 'r')
note(40,251,537,'What the contact check establishes','Each panel has its own proposed timber at the common edge. All nine joint lines are covered in plan. This checks the line only. It does not prove usable width, screw clearance, end strength or a load path.')
note(40,144,537,'Where to check first','Template the D1 and D2 tips and both ends of the 96″ seam. Timber narrows as the edge curves away. Inspect full-width land and skin clearance before deciding how to support each tip.')
ln(618,70,618,643,rule)
lab(643,621,'Section across D3 and D5   /   X = 24″',15,ink,'b')
z=22; sx=lambda u:906+u*z;sy=lambda y:365+z*y
for x in (-.75,0):
    box(sx(x),sy(0),.75*z,8.25*z,'#f4c4b6',rust,1)
for x,u,id in [(-11,0,'D3'),(0,11,'D5')]:
    box(sx(x),sy(8.25),(u-x)*z,.75*z,'#c7e8dc',teal,1)
    lab(sx((x+u)/2),sy(9)+9,id,11,ink,'b','c')
ln(654,sy(0),1162,sy(0),steel,1.6)
lab(682,sy(5),'8¼″ floor to top underside',11.4,ink,'b')
lab(951,sy(5),'Two ¾″ webs',11.4,rust,'b')
lab(951,sy(4),'One per panel',11.4,ink)
lab(664,sy(.4),'Stage floor',10.5,steel)
lab(906,339,'Mirror at D4 and D3. Leave clearance for the curved fascia.',10.7,steel,'r','c')
note(643,284,525,'Count separately   /   No change to P04–08','Shown for comparison only. The 30 pieces comprise 17 plywood rails, nine 2×4 ribs and four floor webs. This includes seven pieces in C1. Four sheets cover the tops only. No credit for primary framing drops.')
note(643,164,525,'Hold for independent review','Resolve connections, post and rib end support, floor bearing, assembly access and tip fit first. Require structural review of the alternate layout and stage before fabrication or use.')
c.showPage()
c.save()
print('P03 concept',len(members),'pieces,',len(seams),'paired seam checks')
