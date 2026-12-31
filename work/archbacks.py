"""B02. Paired plywood formers and bent liners for the four entrances and two niches."""
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
# Reuse the same drawing primitives, fonts and palette as the platform plates.
exec(Path('dispo.py').read_text(encoding='utf8').split('def head(')[0].replace("'deck.pdf'", "'archbacks.pdf'"))
c.setTitle('Liars at a Funeral | B02 | Curved heads and bent liners')
ply='#b4e1da'; back='#80c5bc'; tie='#f5ca83'; liner='#9a4620'
skin=.125
thick=.75
clear=2
depth=clear+2*thick
web=2
tieH=1.5
door=(32,8.5,75.75,4,42)
niche=(13,6.5,78.5,2,23)
stations=(.25,.5,.75)
def arcLength(W,B):
    # Half ellipse at the outside of the liner, before trimming.
    N=4096
    return math.pi/N*sum(math.hypot(W/2*math.sin((i+.5)*math.pi/N),B*math.cos((i+.5)*math.pi/N)) for i in range(N))
def fmt(x):
    # Round only the printed shop dimension, keeping the exact geometry.
    q=Fraction(math.floor(x*16+.5),16)
    n=int(q)
    f=' '+str(q-n) if q!=n else ''
    return ((str(n) if n or not f else '')+f).strip()+'″'
def dH(x,u,y,ref,t,sz=10.7):
    for a in (x,u):
        ln(a,ref,a,y+math.copysign(4,y-ref),axis,.9,[1.3,2.3])
        ln(a-2.6,y-2.6,a+2.6,y+2.6,steel,1)
    ln(x-3,y,u+3,y,steel,.9,[1.3,2.3])
    lab((x+u)/2,y+5,t,sz,steel,'b','c')
def dV(a,y,v,ref,t,sz=10.7):
    for k in (y,v):
        ln(ref,k,a+math.copysign(4,a-ref),k,axis,.9,[1.3,2.3])
        ln(a-2.6,k-2.6,a+2.6,k+2.6,steel,1)
    ln(a,y-3,a,v+3,steel,.9,[1.3,2.3])
    lab(a-5,(y+v)/2,t,sz,steel,'b','c',90)
def hold(x,w,head,body):
    box(x,65,w,80,hot);box(x,65,3,80,gold)
    lab(x+14,126,head,10.6,gold,'b')
    bottom=para(x+14,108,w-28,body,11.15,ink,15.25)
    assert bottom>=59,(head,bottom)
def elev(x,y,k,part,shape):
    width,rise,spring,count,rough=part
    a=width/2
    span=width*k
    top=y+(rise+web)*k
    assert rough>arcLength(width,rise) and tieH<web
    curve=[]; inside=[]
    for i in range(201):
        t=math.pi*(1-i/200)
        # The skin is an inward normal offset, not a reduced ellipse.
        xx=a*math.cos(t); yy=rise*math.sin(t)
        nx=xx/a**2; ny=yy/rise**2
        s=skin/math.hypot(nx,ny)
        curve.append((x+(a+xx)*k,y+yy*k))
        inside.append((x+(a+xx-s*nx)*k,y+(yy-s*ny)*k))
    box(x,top,span,.75*k,mist,steel,.8)
    polygon([(x,top)]+curve+[(x+span,top)],ply,teal,1.05)
    polygon(curve+inside[::-1],liner,liner,.38)
    for f in stations:
        # Ties shown behind the audience-side former.
        xx=x+k*(width*f-thick/2)
        c.saveState();c.setDash(2.4,1.8);c.setLineWidth(.85)
        c.setStrokeColor(hx(gold));c.rect(xx,top-tieH*k,thick*k,tieH*k,fill=0,stroke=1);c.restoreState()
    dV(x-16,y,y+rise*k,x-2,fmt(rise)+' rise')
    dV(x+span+19,y,top,x+span+2,fmt(rise+web)+' blank')
    dH(x,x+span,y-31,y-2,fmt(width)+' rough span',11.1)
    mid=x+span/2
    ln(x-4,y,x+span+4,y,axis,.9,[1.3,2.3])
    ln(mid-6,y,mid+6,y,red,1.45);ln(mid,y-6,mid,y+6,red,1.45)
    if rise==a:
        # Mark the true centre and point to the rough opening, outside the liner.
        angle=math.radians(46)
        X=mid+a*k*math.cos(angle);Y=y+a*k*math.sin(angle)
        ln(mid,y,X,Y,steel,1.15,[1.4,2.1])
        for sign in (-1,1):
            t=angle+sign*.39
            ln(X,Y,X-8*math.cos(t),Y-8*math.sin(t),steel,1.2)
        lab(mid-8,y+77,fmt(a)+' radius',11.75,ink,'b','c')
        lab(mid-22,y+55,'Spring '+fmt(spring),11,steel,'r','c')
        lab(mid-31,y+36,'Crown '+fmt(spring+rise),11,steel,'r','c')
        lab(mid-38,y+16,'Header at '+fmt(spring+rise+web),11,teal,'b','c')
    else:
        focus=math.sqrt(a*a-rise*rise)
        for sign in (-1,1):
            pin=mid+sign*focus*k
            ln(pin-4,y,pin+4,y,red,1.3);ln(pin,y-4,pin,y+4,red,1.3)
            lab(pin,y+22,'Pin',10,red,'b','c')
        lab(mid,y+80,shape+'   /   See G03',12,ink,'b','c')
        lab(mid,y+60,'Spring '+fmt(spring)+'   /   Crown '+fmt(spring+rise),11.2,steel,'r','c')
        lab(mid,y+40,'Header underside '+fmt(spring+rise+web),11.4,teal,'b','c')
        dH(mid,mid+focus*k,y+11,y+3,fmt(focus)+' to each pin',10.8)
    for xx in (x,x+span):
        ln(xx,y-13,xx,y+2,ink,1)
        ln(xx+math.copysign(skin*k,mid-xx),y-13,xx+math.copysign(skin*k,mid-xx),y,axis,.6,[2,2])
# Sheet title and limits
lab(40,753,'LIARS AT A FUNERAL    /    THEATRE NORTHWEST',11,teal,'b')
lab(1184,753,'SCENIC CARPENTRY     /     ARCH BACKING     /     B02',11,teal,'b','r')
ln(40,742,1184,742,teal,1.6)
lab(40,704,'Arch backing and bent liners',28,ink,'b')
lab(40,679,'Pair two 3/4″ plywood formers at each head. Bend one short-grain 1/8″ strip inside the opening from spring to spring. Heights are above the stage floor.',12.5,steel,maxw=1144)
box(926,692,258,29,hot);lab(1055,701,'FOR REVIEW   /   HOLD CUTS',11,gold,'b','c')
ln(40,49,1184,49,rule,.75)
lab(40,27,'Scenic design by Hans Saefkow   /   Theatre NorthWest   /   16 Dec 2026   /   Sheets 5–8',10,steel)
lab(1184,27,'Dimensions in inches   •   Rough openings   •   Do not scale these diagrams',10,steel,'b','r')
# Front elevations and a depth section through the centre tie
lab(40,639,'Four entrance heads',16,ink,'b')
lab(40,618,'W3, W7, W9 and W13    /    One pair per entrance',11.6,steel)
lab(601,639,'Two niche heads',16,ink,'b')
lab(601,618,'W8    /    Semicircle per niche',11.6,steel)
lab(925,639,'Section at the crown',16,ink,'b')
lab(925,618,'Both types    /    Front at left',11.6,steel)
ln(579,398,579,649,rule,.7);ln(900,398,900,649,rule,.7)
elev(78,435,14,door,'Half ellipse')
elev(633,435,17.6,niche,'Semicircle')
x=954;y=441;k=55
box(x,y+web*k,depth*k,.75*k,mist,steel,.85)
lab(x+depth*k/2,y+web*k+16,'Header',11.8,steel,'b','c')
for i,s in enumerate([0,clear+thick]):
    box(x+s*k,y,thick*k,web*k,[ply,back][i],teal,1)
    lab(x+(s+thick/2)*k+4,y+web*k/2,['Front  3/4″','Rear  3/4″'][i],11,ink,'b','c',90)
box(x+thick*k,y+(web-tieH)*k,clear*k,tieH*k,tie,gold,.9)
lab(x+depth*k/2,y+web*k-30,'2″ tie',12.2,ink,'b','c')
lab(x+depth*k/2,y+web*k-50,'flush at top',10.8,ink,'r','c')
box(x,y-skin*k,depth*k,skin*k,liner)
dV(x+depth*k+20,y,y+web*k,x+depth*k+2,'2″ above crown')
dH(x,x+depth*k,y-37,y-skin*k-1,'3 1/2″ overall',11.1)
lab(x+depth*k/2,y+9,'1/8″ bent liner',10.6,liner,'b','c')
ln(40,384,1184,384,rule,.85)
# Looking down at the assembly with the header omitted
lab(40,355,'Tie positions in plan',16,ink,'b')
lab(40,334,'Measure to the centres of the three ties from the left end of the opening.',11.55,steel)
x=78;y=232;k=14;w=32*k
box(x,y,w,thick*k,ply,teal,.9)
box(x,y+(thick+clear)*k,w,thick*k,back,teal,.9)
for f,t in zip(stations,['¼','½','¾']):
    u=x+w*f
    box(u-thick*k/2,y+thick*k,thick*k,clear*k,tie,gold,.9)
    ln(u,y-3,u,y+depth*k+15,steel,.67,[2,2])
    lab(u,y+depth*k+21,t+' span',10.9,ink,'b','c')
lab(x,y+depth*k+8,'REAR',9.8,teal,'b')
lab(x,y-16,'FRONT',9.8,teal,'b')
dV(x+w+19,y+thick*k,y+(thick+clear)*k,x+w+1,'2″')
lab(40,190,'Entrances',11.4,teal,'b');lab(119,190,'8″, 16″ and 24″',11.5,ink)
lab(253,190,'Niches',11.4,teal,'b');lab(312,190,'3 1/4″, 6 1/2″ and 9 3/4″',11.5,ink)
lab(40,166,'The ties span the 2″ gap. Leave the top of each niche behind the head open for lighting.',11.3,steel,maxw=529)
ln(579,162,579,357,rule,.7)
# Blank schedule
lab(601,355,'Blanks for all six heads',16,ink,'b')
lab(1184,355,'B03   /   STOCK LAYOUT',10.9,teal,'b','r')
cols=(612,837,978,1087)
box(601,311,583,27,ink)
for u,t in zip(cols,['PART','BLANK SIZE','QTY','ARC RUN']):
    lab(u,320,t,10.3,white,'b')
for i,row in enumerate([
    ('3/4″ ply   /   entrance formers','32″ × 10 1/2″','8',''),
    ('3/4″ ply   /   niche formers','13″ × 8 1/2″','4',''),
    ('3/4″ × 1 1/2″ rips   /   cross ties','2″ long','18',''),
    ('1/8″ skin   /   entrance liners','42″ × 3 1/2″','4','≈ '+fmt(arcLength(*door[:2]))),
    ('1/8″ skin   /   niche liners','23″ × 3 1/2″','2','≈ '+fmt(arcLength(*niche[:2])))]):
    v=311-25*i
    if i%2==0:box(601,v-25,583,25,mist)
    for j,(u,t) in enumerate(zip(cols,row)):
        lab(u,v-17,t,11.25,ink,'b' if j==2 else 'r')
lab(601,166,'Arc runs follow the rough curve. Leave both liner ends long and trim after fitting.',11.25,steel,maxw=580)
hold(40,522,'CHECK THE LINER ON A FULL-SIZE TEMPLATE',
     'Cut short grain across the 48″ width of sheet 35. Test both profiles on a full-size former. The tightest entrance bend is at the spring, about 4 1/2″ radius. The niche radius is 6 1/2″.')
hold(601,583,'CHECK CLEARANCES AND LIGHTING',
     'Raise the header underside 2″ above the rough crown. Allow 1/8″ at the peak and each spring edge. Lined spans are 31 3/4″ and 12 3/4″. Check lighting and attachments. No straight jamb liners are included.')
c.showPage()
c.save()
