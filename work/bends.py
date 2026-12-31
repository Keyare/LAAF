"""B01. Bent fascia and perimeter legs, referenced to the saved deck trace."""
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
import platformlayout as p
# Use the same fonts and drawing helpers as the other platform and backing plates.
exec(Path('dispo.py').read_text(encoding='utf8').split('def head(')[0].replace("'deck.pdf'", "'bends.pdf'"))
c.setTitle('Liars at a Funeral | B01 | Full-height edge legs and bent fascia')
ply,skin,leg='#98d6cc','#993826','#ffc66a'
assert all(f['height']==p.rise-p.top for f in p.edge)
joins=p.seams[1:-1]
butts=[min(p.edge,key=lambda f:abs(f['s']-s)) for s in joins]
assert all(abs(f['s']-s)<.002 for f,s in zip(butts,joins))
assert [f['id'] for f in butts]==p.bends['jointLegs']
assert [f['blank'] for f in p.strips]==[93,82,82,93] and all(f['blank']>f['length'] for f in p.strips)
assert (p.rise,p.top,p.frame)==(9,.75,5.25)
assert p.seams==[0,28,p.L/2,p.L-28,p.L]

def num(x):return ('%.3f'%x).rstrip('0').rstrip('.')
def note(x,y,w,h,heading,txt,warn=False):
    col=gold if warn else teal
    box(x,y,w,h,hot if warn else pale)
    box(x,y,3,h,col)
    lab(x+14,y+h-20,heading,11,col,'b',maxw=w-25)
    low=para(x+14,y+h-39,w-28,txt,11.45,ink,15.75)
    assert low+15>=y+8,(heading,low)
def dot(x,y,r,col):
    c.saveState();c.setFillColor(hx(col));c.setStrokeColor(hx(white))
    c.setLineWidth(.9);c.circle(x,y,r,fill=1,stroke=1);c.restoreState()

lab(40,753,'LIARS AT A FUNERAL    /    THEATRE NORTHWEST',11,teal,'b')
lab(1184,753,'SCENIC CARPENTRY     /     BENT TRIM     /     B01',11,teal,'b','r')
ln(40,742,1184,742,teal,1.6)
lab(40,704,'Full-height edge legs and bent fascia',28,ink,'b')
lab(40,679,'The curved ¾ in. deck sets the profile. Run ⅛ in. skin around the plywood edge and the outside faces of the 2×4 legs. See P06 for all leg positions.',12.6,steel,maxw=1144)
box(926,692,258,29,hot);lab(1055,701,'FOR REVIEW   /   HOLD CUTS',11,gold,'b','c')
ln(40,49,1184,49,rule,.75)
lab(40,27,'Scenic design by Hans Saefkow   /   Theatre NorthWest   /   16 Dec 2026   /   Sheet 3',10,steel)
lab(1184,27,'Dimensions in inches    /    Trial rise    /    Do not scale',10,steel,'b','r')

lab(40,639,'Nose plan    /    top removed',16.5,ink,'b')
for x,fill,stroke,t in [(299,ply,teal,'Inset frame'),(411,leg,gold,'2×4 edge leg'),(528,skin,skin,'⅛ skin')]:
    box(x,639,14,8,fill,stroke,.8);lab(x+20,639,t,10.7,steel,'b')
dot(633,643,4.6,skin)
lab(646,639,'Skin joint',10.7,steel,'b')
ln(775,62,775,653,rule,.8)
scale=3.87
def pos(x,d):return 406+scale*x,581-scale*(d-p.curve[0][1])
def station(s,offset=0):return pos(*p.point(s,offset))
def plan(poly,fill,stroke,w=.7):polygon([pos(*q) for q in poly],fill,stroke,w)
c.saveState()
clip=c.beginPath();clip.rect(40,322,718,293);c.clipPath(clip,stroke=0)
for m in p.members:
    if m['kind']=='chord' or m['kind']=='rim' and abs(m['a'][0])>78:
        plan(m['poly'],ply,teal,.75)
    if m['kind']=='rail' and m['unit'].startswith('N'):
        a,b=m['poly'][1:3]
        dx=math.copysign(.85,a[0])
        plan([a,b,(b[0]-dx,b[1]),(a[0]-dx,a[1])],ply,teal,.6)
for foot in p.edge:plan(foot['poly'],leg,gold,.85)
for strip in p.strips:plan(strip['poly'],skin,skin,1.35)
c.restoreState()
for foot in p.edge:
    s=foot['s']
    if not 0<s<p.L:continue
    x,y=station(s,2.5)
    u,v=station(s,7.3)
    a,b=station(s,10)
    if abs(foot['x'])>60:a+=(4 if foot['x']<0 else -4)
    col=skin if foot in butts else steel
    ln(x,y,u,v,col,.55)
    lab(a,b-3.4,foot['id'],10.4,col,'b','c')
for s in (0,p.L):
    x,y=station(s)
    sign=1 if s==0 else -1
    ln(x+sign*9,y,x+sign*23,y,teal,.9)
    lab(x+sign*28,y-3,'s '+num(s),10.9,teal,'b','l' if sign>0 else 'r')
    ln(x-6,612,x+6,617,steel,1.15)
    lab(x+sign*18,604,'To W8',10.5,steel,'b','l' if sign>0 else 'r')
for i,s in enumerate(joins):
    x,y=station(s)
    dot(x,y,4.15,skin)
    u,v=station(s,-7)
    ln(x,y,u,v,skin,.8)
    lab(u+12*(i-1),v-15,['F1 / F2','F2 / F3','F3 / F4'][i]+'    s '+num(s),10.6,skin,'b','c')
lab(406,600,'Four long strips    /    three joints over legs',14.8,ink,'b','c')
lab(406,580,'Measure s along the traced curve from the left bend.',11.4,steel,'r','c')
u=219
k=374/sum(f['length'] for f in p.strips)
for i,f in enumerate(p.strips):
    w=k*f['length']
    box(u,541,w,23,ply if i%2==0 else pale,teal,.8)
    lab(u+w/2,548,f['id']+'   /   '+str(f['blank'])+' rough',10.6,ink,'b','c',maxw=w-7)
    lab(u+w/2,524,num(f['length'])+' run',10.65,steel,'r','c')
    u+=w
lab(406,502,'F1 and F4 each include the '+num(p.curve[0][1])+' in. straight side.',11.45,teal,'b','c')
lab(406,484,'Long grain follows the sweep. Dry-fit both shoulders.',11.35,steel,'r','c')
ln(40,320,752,320,rule,.8)

# Front detail. True heights and front-edge trace shown to one axonometric scale.
lab(40,293,'Centre joint    /    one side shown open',16.5,ink,'b')
lab(40,271,'F3 wraps the right half here. F2 meets it on E13. The same joint falls on E07 and E19 at the shoulders.',11.45,steel,maxw=704)
def ax(x,d,z):
    return 396+9.5*x,106+9.5*(.52*(p.curve[len(p.curve)//2][1]-d)+.8542*z)
def front(pts,z0,z1,fill,edge=ink):
    polygon([ax(x,d,z0) for x,d in pts]+[ax(x,d,z1) for x,d in pts[::-1]],fill,edge,.7)
def rim(x):return (x,p.on(p.curve,x))
span=36
curve=[rim(-span)]+[q for q in p.curve if abs(q[0])<span]+[rim(span)]
c.saveState()
clip=c.beginPath();clip.rect(396-9.5*span,87,19*span,172);c.clipPath(clip,stroke=0)
for m in p.members:
    if m['kind']=='chord' and m['unit'].startswith('N'):
        front(m['poly'][:2],3,8.25,ply,teal)
for f in p.edge:
    if abs(f['x'])>33:continue
    a,b,r,l=f['poly']
    front([a,l],0,8.25,'#dda15d',gold)
    front([b,r],0,8.25,'#dda15d',gold)
    front([a,b],0,8.25,leg,gold)
front(curve,8.25,9,'#c3d7e3')
polygon([ax(x,d,9) for x,d in curve+[(span,102),(-span,102)]],'#eaf3f8',ink,.75)
ln(*ax(0,102,9),*ax(*rim(0),9),steel,.65,[3,3])
face=[p.point(p.L/2+p.L/4*i/80,-.125) for i in range(81)]
front(face,0,9,'#bb6244',skin)
c.restoreState()
lab(214,214,'¾ in. plywood deck',11.6,steel,'b','c')
lab(578,214,'¾ in. plywood deck',11.6,steel,'b','c')
lab(564,141,'F3    /    ⅛ in. bent skin',12.1,white,'b','c')
for f in p.edge:
    if -34<f['x']<=0:
        u,v=ax(*f['poly'][0],0)
        x,y=ax(f['x'],f['d'],0)
        ln(x,min(y,v)-5,x,91,steel,.7)
        lab(x,75,f['id'] if f['x'] else 'E13   /   CL joint',11.4,gold,'b','c')
lab(737,75,'Continues to E19',11,skin,'b','r')

# Section through a full-height perimeter leg looking along the run.
lab(795,639,'Section through an edge leg',16.5,ink,'b')
lab(795,618,'Trial rise of 9 in. above stage level',11.6,steel)
u,y,k=870,393,22.5
def section(z,h,w,fill,edge=ink,x=0):
    box(u+k*x,y+k*z,w*k,h*k,fill,edge,.9)
section(8.25,.75,3.8,'#eaf3f8')
section(3,5.25,.75,ply,teal,1.5)
section(0,8.25,1.5,leg,gold)
section(0,9,.125,skin,skin,-.125)
ln(u-17,y,u+87,y,ink,1.1)
for z,txt in [(0,'0'),(3,'3'),(8.25,'8¼'),(9,'9')]:
    v=y+k*z
    ln(827,v,u-6,v,axis,.7)
    lab(821,v-3.5,txt,10.8,steel,'b','r')
ln(833,y,833,y+9*k,axis,.7)
lab(857,y+4.5*k,'⅛ in. skin',11.3,skin,'b','c',90)
for z,depth,v,t,col in [(8.625,3.8,587,'¾ in. curved deck',ink),(5.75,2.25,522,'Inset plywood frame',teal),
                         (1.9,1.5,437,'2×4 edge leg',gold)]:
    a,b=u+k*depth,y+k*z
    ln(a,b,968,v,steel,.75);ln(968,v,977,v,steel,.75)
    lab(984,v-4,t,12.2,col,'b')
lab(984,560,'Leg meets underside at 8¼ in.',11.45,steel)
lab(984,497,'¾ in. thick × 5¼ in. high',11.45,steel)
lab(984,480,'Leg back against frame face',11.45,steel)
lab(984,412,'3½ in. face × 1½ in. deep',11.45,steel)
lab(984,393,'From stage to underside of top',11.45,steel)
note(795,269,389,94,'01    /    FRAME AND DECK',
     'Build the inset frame and fit the curved top. Check the full-size template before cutting. See P01 and G01–02 for the original trace and the proposed three arcs.')
note(795,153,389,106,'02    /    EDGE LEGS AND SKIN',
     'Fit the legs tight under the deck and attach to the frame wherever possible. Check the wide faces against the curve. Test the bend, then wrap the long strips over the leg faces and the plywood edge. Fit the joints on the legs.')
note(795,65,389,78,'HOLD FOR STRUCTURAL REVIEW',
     'Confirm rise, leg placement, bearing, attachments and bracing before construction. No load rating is established.',True)
c.showPage();c.save()
print('B01 checked',len(p.edge),'full-height edge legs and joints at',p.bends['jointLegs'])
