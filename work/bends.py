"""B01. Scenic fascia and shaped shoe layout, referenced to the saved deck trace."""
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
import platformlayout as p
# Use the same fonts and drawing helpers as the other platform and backing plates.
exec(Path('dispo.py').read_text(encoding='utf8').split('def head(')[0].replace("'deck.pdf'", "'bends.pdf'"))
c.setTitle('Liars at a Funeral | B01 | Platform fascia and curved backing')
ply,skin,block,leg='#98d6cc','#9a4620','#ffc66a','#d7e6f2'
assert len(p.risers)==24 and len(p.shoes)==8 and len(p.strips)==4
assert [f['blank'] for f in p.strips]==[93,82,82,93] and all(f['blank']>f['length'] for f in p.strips)
assert (p.rise,p.top,p.frame)==(9,.75,5.25)
assert p.seams==[0,28,p.L/2,p.L-28,p.L]

def num(x):return ('%.3f'%x).rstrip('0').rstrip('.')
def table(x,y,w,cols,headers,rows,rh):
    for j,row in enumerate([headers]+rows):
        box(x,y-(j+1)*rh,w,rh,ink if not j else mist if j%2 else white)
        for i,t in enumerate(row):
            f='b' if not j or not i else 'r'
            sz=10.4 if not j else 11.7
            assert fm.stringWidth(t,f,sz)<(cols+[w])[i+1]-cols[i]-2, t
            lab(x+cols[i],y-(j+.67)*rh,t,sz,white if not j else teal if not i else ink,f)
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
lab(40,704,'Platform fascia and curved backing',28,ink,'b')
lab(40,679,'Measure s along the original sheet 3 trace from the left bend to the right. The straight returns are outside this run. See G01–02 for the proposed arcs.',12.6,steel,maxw=1144)
box(926,692,258,29,hot);lab(1055,701,'FOR REVIEW   /   HOLD CUTS',11,gold,'b','c')
ln(40,49,1184,49,rule,.75)
lab(40,27,'Scenic design by Hans Saefkow   /   Theatre NorthWest   /   16 Dec 2026   /   Sheet 3',10,steel)
lab(1184,27,'Dimensions in inches    /    Trial rise    /    Do not scale',10,steel,'b','r')

# Plan detail. Clip returns that continue upstage to W8.
lab(40,639,'Nose plan    /    top removed',16.5,ink,'b')
for x,fill,edge,t in [(293,ply,teal,'Shoe'),(364,block,gold,'Packer'),(445,leg,steel,'Leg position'),(554,skin,skin,'⅛ skin'),(637,mist,axis,'Ply chord')]:
    box(x,639,14,8,fill,edge,.8);lab(x+20,639,t,10.7,steel,'b')
ln(775,62,775,653,rule,.8)
scale=3.87
def pos(x,d):return 406+scale*x,585-scale*(d-p.curve[0][1])
def station(s,offset=0):return pos(*p.point(s,offset))
def plan(poly,fill,stroke,w=.7):polygon([pos(*q) for q in poly],fill,stroke,w)
c.saveState()
clip=c.beginPath();clip.rect(40,313,718,299);c.clipPath(clip,stroke=0)
for m in p.members:
    if m['kind']=='chord' or m['kind']=='rim' and abs(m['a'][0])>80:
        plan(m['poly'],mist,axis,.9)
for shoe in p.shoes:plan(shoe['poly'],ply,teal,.85)
for packer in p.risers:plan(packer['poly'],block,gold,.65)
for foot in p.legs:
    if foot['d']<70 or abs(foot['x'])<=48 and foot['d']<=96:continue
    x,y=pos(foot['x'],foot['d'])
    w,h=scale*foot['w'],scale*foot['l']
    box(x-w/2,y-h/2,w,h,leg,steel,.95)
    xx=x+math.copysign(0 if foot['x']==0 else min(19,abs(foot['x'])/3),-foot['x'])
    yy=y+26 if abs(foot['x'])<40 else y+20
    ln(x,y+h/2,xx,yy-3,steel,.6);lab(xx,yy,foot['id'],10.6,steel,'b','c')
for strip in p.strips:plan(strip['poly'],skin,skin,.92)
c.restoreState()
for shoe in p.shoes:
    s=(shoe['a']+shoe['b'])/2
    x,y=station(s,6.5)
    lab(x,y-4,shoe['id'],12.5,teal,'b','c')
for i,s in enumerate(p.seams):
    x,y=station(s)
    dot(x,y,4.1,teal if i in (0,4) else skin)
    if i in (0,4):
        sign=1 if not i else -1
        ln(x+sign*5,y,x+sign*15,y,teal,.9)
        lab(x+sign*19,y-4,'s '+num(s),11.5,teal,'b','l' if sign>0 else 'r')
        ln(x-6,609,x+6,614,steel,1.15)
        lab(x+sign*18,604,'To W8',10.5,steel,'b','l' if sign>0 else 'r')
    elif i==2:
        ln(x,y-4,x,y-17,skin,.9)
        lab(x,y-30,'CL joint   /   s '+num(s),11.3,skin,'b','c')
    else:
        u,v=station(s,-9)
        ln(x,y,u,v,skin,.9)
        lab(u,v-13,'Joint   /   s '+num(s),11.3,skin,'b','c')
lab(406,594,'Four continuous lengths of ⅛ in. skin',15,ink,'b','c')
lab(406,572,'Straight return     +     '+num(p.L)+' curved     +     straight return',11.5,steel,'r','c')
# Developed strip diagram, drawn to relative length. The dotted marks are bends, not seams.
u=213
k=386/sum(f['length'] for f in p.strips)
for i,f in enumerate(p.strips):
    w=k*f['length']
    box(u,532,w,25,ply if i%2==0 else pale,teal,.8)
    lab(u+w/2,540,f['id']+'   /   '+str(f['blank'])+' rough',10.6,ink,'b','c',maxw=w-7)
    lab(u+w/2,515,num(f['length'])+' run',10.8,steel,'r','c')
    u+=w
for x in [213+k*p.curve[0][1],599-k*p.curve[-1][1]]:
    ln(x,558,x,567,teal,1.4)
lab(406,493,'F1 and F4 each include the full '+num(p.curve[0][1])+' in. straight side.',11.5,teal,'b','c')
lab(406,474,'Place the outer joints 28 in. into the curve from each end.',11.5,steel,'r','c')

# Stations give the full set of packer centres and the relief at each shoe end.
lab(40,311,'Curved shoes    /    three upright packers per shoe',16.2,ink,'b')
lab(40,291,'Trace a 1½ in. band on each 4 in. wide plywood blank. Leave the gaps between shoes clear for the proposed feet.',11.6,steel,maxw=714)
rows=[]
for i,shoe in enumerate(p.shoes):
    ss=[r['s'] for r in p.risers if r['shoe']==i+1]
    assert len(ss)==3 and all(shoe['a']+.75<s<shoe['b']-.75 for s in ss)
    rows.append([shoe['id'],num(shoe['a']),num(shoe['b']),str(shoe['blank'])+' × 4',*map(num,ss)])
table(40,277,714,[12,84,177,263,385,490,602],
      ['SHOE','START s','END s','ROUGH BLANK','PACKER 1 s','PACKER 2 s','PACKER 3 s'],rows,23.2)

# Radial section at a packer away from a leg. Skin sits outside the saved face.
lab(795,639,'Section at a packer',16.5,ink,'b')
lab(795,618,'Trial rise of 9 in. above stage level',11.6,steel)
u,y,k=862,393,22.5
def section(z,h,w,fill,edge=ink,x=0):
    box(u+k*x,y+k*z,w*k,h*k,fill,edge,.9)
section(8.25,.75,3.4,mist)
section(3,5.25,.75,'#cee1eb')
section(.75,2.25,.75,block,gold)
section(0,.75,1.5,ply,teal)
section(0,9,.125,skin,skin,-.125)
ln(u-17,y,u+90,y,ink,1.1)
for z in [0,.75,3,8.25,9]:
    v=y+k*z
    ln(837,v,u-6,v,axis,.7)
    lab(831,v-3.5,['0','¾','3','8¼','9'][[0,.75,3,8.25,9].index(z)],10.8,steel,'b','r')
ln(842,y,842,y+9*k,axis,.7)
lab(852,y+4.5*k,'⅛ in. fascia',10.7,skin,'b','c',90)
for z,depth,v,t,col in [(8.625,3.4,585,'¾ in. top',ink),(5.75,.75,519,'¾ × 5¼ in. plywood chord',ink),
                         (1.875,.75,440,'Upright packer',gold),(.375,1.5,402,'Curved shoe',teal)]:
    a,b=u+k*depth,y+k*z
    ln(a,b,946,v,steel,.75);ln(946,v,958,v,steel,.75)
    lab(965,v-4,t,12.2,col,'b')
lab(965,498,'Scribe the backing flush to',11.5,steel)
lab(965,482,'the traced edge. Pack out',11.5,steel)
lab(965,466,'any chord setback.',11.5,steel)
lab(965,419,'1½ along × ¾ deep × 2¼ high',11.25,ink)
lab(965,381,'1½ deep × ¾ thick',11.25,ink)
note(795,261,389,99,'FIT THE LEGS AND CENTRE JOINT',
     'Align the 24 packers under the chords. Scribe around projecting feet at J18–J20 and J23–J26. Fit solid backing at each joint, especially at J26 on centre. Keep leg bearing intact.')
note(795,162,389,89,'BEND THE SKIN    /    STOCK ON B03',
     'Check the rise before ripping four 9 in. strips. Test the bend and dry-fit each run. Trim the ends on the assembled frame. Recheck all stations if the trace changes.')
note(795,68,389,84,'SCENIC BACKING ONLY',
     'The shoes and packers support the finish only. Review the leg positions, bearing and platform structure separately before actor use.',True)
c.showPage();c.save()
print('B01 checked', len(p.shoes),'shoes,',len(p.risers),'packers,',len(p.strips),'strips.')
