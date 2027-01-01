from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor as hx
from fractions import Fraction
import math,json,os
os.chdir(Path(__file__).parent)
for font,name in [('r','segoeui'),('b','segoeuib'),('m','consola')]:
 fm.registerFont(TTFont(font,'C:/Windows/Fonts/'+name+'.ttf'))
c=canvas.Canvas('deck.pdf',pagesize=(1224,792))
c.setTitle('Liars at a Funeral | Casket platform sheet studies')
c.setAuthor('Scenic coordination, adapted from Hans Saefkow drawings')
ink='#172d41'; teal='#006d6a'; gold='#9d5413'; pale='#eef5f4'; mist='#f2f5f7'; steel='#466173';rule='#b5c7cf'; red='#903e23'; hot='#fff2dc'; white='#ffffff'; axis='#799396'
tints={'A':'#abddd6','B':'#c6dae9','C':'#d0e5ce','D':'#ffda96','M':'#abddd6','L':'#c6dae9','R':'#c6dae9','N':'#ffda96'}
def lab(x,y,t,size=11,col=ink,font='r',al='l',angle=0,maxw=None):
 w=fm.stringWidth(t,font,size)
 if maxw and w>maxw:print("OVERFLOW",w,maxw,t)
 c.saveState(); c.translate(x,y); c.rotate(angle); c.setFont(font,size); c.setFillColor(hx(col)); c.drawString({'l':0,'c':-.5*w,'r':-w}[al],0,t);c.restoreState()
def ln(x,y,u,v,col=ink,wd=1,dash=None):
 c.saveState(); c.setStrokeColor(hx(col));c.setLineWidth(wd)
 if dash:c.setDash(dash)
 c.line(x,y,u,v); c.restoreState()
def box(x,y,w,h,fill=None,stroke=None,wd=1):
 c.saveState()
 if stroke:c.setStrokeColor(hx(stroke));c.setLineWidth(wd)
 if fill:c.setFillColor(hx(fill))
 c.rect(x,y,w,h,stroke=bool(stroke),fill=bool(fill));c.restoreState()
def polygon(pts,fill,stroke=ink,wd=1):
 c.saveState()
 if stroke:c.setStrokeColor(hx(stroke)); c.setLineWidth(wd)
 if fill:c.setFillColor(hx(fill))
 p=c.beginPath();p.moveTo(*pts[0])
 for pt in pts[1:]:p.lineTo(*pt)
 p.close();c.drawPath(p,stroke=bool(stroke),fill=bool(fill));c.restoreState()
def para(x,y,w,t,size=11.2,col=ink,lead=15.8,font='r'):
 buf=''
 for word in t.split(' '):
  if fm.stringWidth((buf+' '+word).strip(),font,size)>w:
   lab(x,y,buf,size,col,font); buf=''; y-=lead
  buf=(buf+' '+word).strip()
 if buf:lab(x,y,buf,size,col,font);y-=lead
 return y
def head(n,title,subtitle):
 lab(40,753,'LIARS AT A FUNERAL    /    THEATRE NORTHWEST',11,teal,'b')
 lab(1184,753,'SCENIC CARPENTRY     /     CASKET PLATFORM     /     P0'+str(n),11,teal,'b','r')
 ln(40,742,1184,742,teal,1.6)
 lab(40,704,title,28,ink,'b')
 lab(40,679,subtitle,12.6,steel)
 box(926,692,258,29,hot);lab(1055,701,'FOR REVIEW   /   HOLD CUTS',11,gold,'b','c')
 ln(40,49,1184,49,rule,.75)
 lab(40,27,'Design by Hans Saefkow   /   Theatre NorthWest   /   16 Dec 2026   /   Sheets 1, 3, 4 and 6',10,steel,'r')
 lab(1184,27,'Top surface only   •   Dimensions in inches   •   Do not scale these diagrams',10,steel,'b','r')
def warn(x,y,w,h,title,body,fs=11.1):
 box(x,y,w,h,hot);box(x,y,3,h,gold);lab(x+14,y+h-19,title,10.7,gold,'b')
 b=para(x+14,y+h-37,w-28,body,fs,ink,15.3)
 if b+13<y:print('LOW WARN',y,b)
def frac(x):
 # Keep full precision in all transforms. Only the finished dimensions round.
 sixteenths=round(abs(x)*16)
 whole,rem=divmod(sixteenths,16)
 txt=(str(whole) if whole or not rem else '')+(' ' if whole and rem else '')+(str(Fraction(rem,16)) if rem else '')
 return ('−' if x<0 and sixteenths else '')+txt+'″'
P=json.load(open('deck.json'))
def depth(x):
 for (u,v),(s,t) in zip(P,P[1:]):
  if u<=x<=s:return v+(t-v)*(x-u)/(s-u)
def outline(a,b,d0=0,d1=200):
 pts=[(a,depth(a))]+[(x,y) for x,y in P if a<x<b]+[(b,depth(b))]
 allpts=[]
 for (x,y),(u,v) in zip(pts,pts[1:]):
  allpts.append((x,y))
  for d in [d0,d1]:
   if (d-y)*(d-v)<0:allpts.append((x+(u-x)*(d-y)/(v-y),d))
 allpts.append(pts[-1]); q=[(x,min(y,d1)) for x,y in allpts if y>=d0]
 return [(q[0][0],d0)]+q+[(q[-1][0],d0)]
# P03 shares its clip windows with the walkthrough, including the uncut C1.
windows=json.loads(Path('platform.json').read_text(encoding='utf8'))['fourSheet']
parts={key:outline(*span) for key,span in windows.items()}
assert windows['C1']==[-24,24,0,96]
assert windows['D3']==[-24,24,96,114.5]
mod={'M1':outline(-48,48,0,48),'M2':outline(-48,48,48,96),'L1':outline(-84,-48,0,96),'R1':outline(48,84,0,96),'N1':outline(-84,0,96),'N2':outline(0,84,96)}
def area(p):return abs(sum((u-x)*(v+y)/2 for (x,y),(u,v) in zip(p,p[1:]+p[:1])))
assert area(parts['C1'])==48*96
assert all(96<=y<=114.5 for key in ('D3','D4','D5') for x,y in parts[key])
assert max(y for x,y in parts['D3'])==max(y for x,y in P)
sq=area(outline(-84,84))/144
for items in (parts,mod):
 assert abs(sum(map(area,items.values()))/144-sq)<.001
print('AREA',sq,'USED',sq/128,sq/160)
def hdim(x,u,y,label,s=10):
 ln(x,y,u,y,steel,.7);ln(x-2.6,y-3,x+2.6,y+3,steel,.9);ln(u-2.6,y-3,u+2.6,y+3,steel,.9)
 lab((x+u)/2,y+5,label,s,steel,'b','c')
def vdim(x,y,v,label):
 ln(x,y,x,v,steel,.7);ln(x-3,y-2.5,x+3,y+2.5,steel,.9);ln(x-3,v-2.5,x+3,v+2.5,steel,.9)
 lab(x-5,(y+v)/2,label,10.2,steel,'b','c',90)
import curve3 as cv
def pivot(cx,cy):
 c.saveState();c.setFillColor(hx(white));c.setStrokeColor(hx(red));c.setLineWidth(1.3);c.circle(cx,cy,4.4,stroke=1,fill=1);c.restoreState()
 ln(cx-8,cy,cx+8,cy,red,1.1);ln(cx,cy-8,cx,cy+8,red,1.1)

def tagp(x,y,t,ds=10,angle=0):
 width=fm.stringWidth(t,'b',ds)
 c.saveState();c.translate(x,y);c.rotate(angle)
 box(-width/2-3,-.62*ds,width+6,1.32*ds,white)
 lab(0,-.32*ds,t,ds,red,'b','c')
 c.restoreState()
def ext(x,y,u,v):
 ln(x,y,u,v,steel,.75,[1.3,2.3])
def leader(x,y,u,v):
 ln(x,y,u,v,red,1.12,[1.7,2.2]);angle=math.atan2(v-y,u-x)
 for t in (angle-.45,angle+.45):ln(u,v,u-6*math.cos(t),v-6*math.sin(t),red,1.3)
def radius(cx,cy,u,v,r,ratio=.5,ds=10.8):
 leader(cx,cy,u,v)
 angle=math.degrees(math.atan2(v-cy,u-cx))
 angle=(angle+90)%180-90
 tagp(cx+(u-cx)*ratio,cy+(v-cy)*ratio,frac(r)+' radius',ds,angle)
 pivot(cx,cy)

# Intersection of each outline with the nose seam, measured from centre.
seam=96
swing=math.sqrt(cv.R**2-(seam-cv.c)**2)
trace=max(x for x,d in mod['N2'] if abs(d-seam)<1e-6)
def centres(X,Y,k,option):
 x0,y0=X(0),Y(0)
 for i in range(3):
  q=cv.sweep(i)
  for n in range(0,len(q)-1,2):ln(X(q[n][0]),Y(q[n][1]),X(q[n+1][0]),Y(q[n+1][1]),red,1.3)
  x,d=cv.centres[i];cx,cy=X(x),Y(d)
  if i!=1:
   # Both side centres are on a single line parallel to W8.
   ext(cx,cy,X(math.copysign(cv.w,x))+(30 if x>0 else 0),cy)
   hdim(min(cx,x0),max(cx,x0),cy,'')
   # On the four-sheet plan the midpoint sits directly over a plywood joint.
   lab(X(math.copysign(32 if option==2 else abs(x)/2,x)),cy+5,frac(abs(x)),11.4,steel,'b','c')
   a,b=q[36]
   radius(cx,cy,X(a),Y(b),cv.r)
  else:
   # The third centre is on the centreline extension, behind the back of the deck.
   ext(cx,cy,cx+36,cy)
   vdim(cx+32,y0,cy,'')
   lab(cx+39,(cy+y0)/2-3,frac(-d)+' behind W8',10.8,steel,'b')
   a,b=q[47]
   radius(cx,cy,X(a),Y(b),cv.R,.735 if option==1 else .712)
 for sign in (-1,1):
  a,b=X(sign*cv.tx),Y(cv.td)
  box(a-2.7,b-2.7,5.4,5.4,red)
  u=a+sign*(18 if option==1 else 12)
  leader(u,b-18,a,b)
  lab(u,b-31,'Change radius',9.6,red,'b','c')
def plan(x0,y0,k,option=1):
 def X(x):return x0+k*x
 def Y(y):return y0-k*y
 items=mod if option==1 else parts
 for i,pts in items.items():polygon([(X(x),Y(y)) for x,y in pts],tints[i[0]],ink,1.1)
 polygon([(X(x),Y(y)) for x,y in outline(-84,84)],None,ink,1.55)
 ln(x0,Y(cv.c)+8,x0,Y(cv.h)-6,teal,.85,[6,4,1,4])
 lab(x0,Y(cv.h)-18,'CENTRELINE   /   AUDIENCE',10,teal,'b','c')
 for xx in [-84,84]:ext(X(xx),y0+2,X(xx),y0+51)
 hdim(X(-84),X(84),y0+47,'168″   /   W8 straight edge',11)
 for d,end in [(0,-84),(seam,-trace),(cv.h,0)]:ext(X(-84)-22,Y(d),X(end)-1,Y(d))
 vdim(X(-84)-18,y0,Y(seam),'96″')
 vdim(X(-84)-18,Y(seam),Y(cv.h),frac(cv.h-seam))
 ext(X(84),y0,X(84)+31,y0)
 vdim(X(84)+26,y0,Y(cv.s),frac(cv.s))
 if option==1:
  for i,xx,d,t in [('M1',-20,23,'96″ × 48″'),('M2',-20,79,'96″ × 48″'),('L1',-66,38,'36″ × 96″ blank'),('R1',66,38,'36″ × 96″ blank')]:
   lab(X(xx),Y(d),i,18,ink,'b','c');lab(X(xx),Y(d)-18,t,11.5,ink,'r','c')
  for i,xx in [('N1',-23),('N2',33)]:lab(X(xx),Y(104),i,13,ink,'b','c')
  for yy,t in [(48,'48″ from W8'),(96,'96″ from W8')]:lab(X(48)-6,Y(yy)+6,t,9.5,teal,'b','r')
  lab(X(-66),Y(7),'STAGE RIGHT',9.5,teal,'b','c');lab(X(66),Y(7),'STAGE LEFT',9.5,teal,'b','c')
  lab(X(-83),Y(112),'120.5 sq ft   /   top only',10.2,steel,'b')
  lab(X(83),Y(112),'2 modules + 3 sheets',10.2,steel,'b','r')
 else:
  for i,xx,d,t in [('A1',-48,38,'48″ × 96″ blank'),('B1',48,38,'48″ × 96″ blank'),('C1',-12,38,'48″ × 96″')]:
   lab(X(xx),Y(d),i,15,ink,'b','c');lab(X(xx),Y(d)-15,t,10.7,ink,'r','c')
  lab(X(-12),Y(38)-29,'KEEP WHOLE',9.4,teal,'b','c')
  lab(X(-10),Y(104),'D3',13,ink,'b','c')
  lab(X(-21),Y(96)+6,'96″ from W8',9.6,teal,'b')
  for i,xx in [('D1',-78),('D2',78)]:
   lab(X(xx),Y(38),i,13,ink,'b','c');lab(X(xx),Y(38)-14,'12″',10,ink,'r','c')
  for i,xx in [('D4',-37),('D5',37)]:lab(X(xx),Y(103.3),i,12,ink,'b','c')
  for xx in [-72,72]:
   ext(X(xx),Y(depth(xx)),X(xx),Y(96))
   ext(X(xx),Y(96),X(math.copysign(trace,xx)),Y(96))
  lab(X(-83),Y(112),'Nose seams at 96″ from W8',10.2,steel,'b')
  lab(X(83),Y(112),'8 pieces   /   4 sheets',10.2,steel,'b','r')
 centres(X,Y,k,option)
legend='Red crosses locate the three centres. Dotted arrows show radii. The red arcs differ from the dark sheet 3 trace by up to '+frac(cv.err)+'. Verify on a template.'
head(1,'Casket platform  /  two centre modules',legend)
plan(414,604,3.965)
ln(811,66,811,652,rule,.85)
lab(836,638,'Original traced edge',17,ink,'b')
para(836,615,344,'Measure either way from centreline and downstage from the straight W8 edge. The last column shows the overhang past the nose seam. Dimensions round to 1/16″.',11.4,steel,15.9)
box(836,543,348,21,ink)
for xx,t in [(849,'FROM CENTRE'),(1052,'FROM W8'),(1172,'PAST 96″')]:lab(xx,549,t,10,white,'b','l' if xx==849 else 'r')
stations=[0,6,12,18,24,30,36,42,48,54,60,64,66,72,75,78,80,82,83,83.5,84]
for i,x in enumerate(stations):
 y=527-i*16.65; d=(depth(x)+depth(-x))/2
 if i%2==0:box(836,y-4.5,348,16.65,mist)
 if x in [0,24,48,72,84]:box(836,y-4.5,3,16.65,teal)
 for xx,t in [(849,frac(x)),(1052,frac(d)),(1172,frac(d-96) if d>96 else '–')]:lab(xx,y,t,10.9,ink,'r','l' if xx==849 else 'r')
ln(836,187,1184,187,rule,.7)
para(836,166,346,f'Each red square marks a change of radius. Measure {frac(cv.tx)} either way from centreline and {frac(cv.td)} from W8. See G01–02 for the full layout.',11.2,steel,15)
para(836,105,347,f'At the 96″ nose seam, the trace reaches {frac(trace)} from centre. The arc reaches {frac(swing)}. Check before cutting.',11.2,gold,15,'b')
warn(40,63,744,62,'ACTOR-BEARING PLATFORM   /   LOAD REVIEW REQUIRED','Five actors at 320 lb each plus a 300 lb casket total 1,900 lb before movement, scenery and deck weight. Review concentrated loads and the hidden access route with the venue and structural designer. This is a surface layout only.')
c.showPage()
def stock(x0,y0,k,mappts,names):
 def X(x):return x0+k*x
 def Y(y):return y0-k*y
 box(x0,y0-48*k,k*96,k*48,mist,rule)
 for i,(item,func) in mappts.items():
  pts=[func(x,y) for x,y in item[i]]
  assert all(-.001<=x<=96.001 and -.001<=y<=48.001 for x,y in pts),(i,pts)
  polygon([(X(x),Y(y)) for x,y in pts],tints[i[0]],ink,.85)
 for x,y,txt,sz in names:lab(X(x),Y(y)-sz*.32,txt,sz,ink,'b','c')
 box(x0,y0-48*k,k*96,k*48,None,ink,.9)

head(2,'Module option  /  three sheets for the wings and nose','Allow a 1/8″ saw kerf between blanks. Start with usable 48″ × 96″ sheets and check actual stock sizes. The two centre tops stay intact.')
kk=3.75
ytop=590
for x,part,which in [(40,'L1','Stage right wing'),(432,'R1','Stage left wing')]:
 lab(x,646,part+'    /    '+which,15,ink,'b')
 left=part=='L1'
 def rot(a,b):return b,-48-a if left else 84-a
 stock(x,ytop,kk,{part:(mod,rot)},[(23,18,part+'   /   96″ × 36″',11),(24,42,'Keep   /   96″ × 11 7/8″',10)])
 u,v=rot(*cv.centres[0 if left else 2])
 px,py=x+u*kk,ytop-v*kk
 ext(x,ytop,x,618);ext(px,py,px,618)
 hdim(x,px,614,frac(cv.s),11)
 a,b=rot(*cv.sweep(0 if left else 2)[36])
 radius(px,py,x+a*kk,ytop-b*kk,cv.r,.52,10.4)
 leader(px+37,py+11 if left else py-13,px+6,py)
 lab(px+40,py+(8 if left else -16),'1″ '+('above' if left else 'below'),10.1,red,'b')
 # Point directly to the short continuation of the nose arc on this blank.
 a,b=rot((cv.tx+swing)*(-.5 if left else .5),(cv.td+seam)/2)
 ks=kk*(8 if left else 28)
 leader(x+302,ytop-ks,x+a*kk,ytop-b*kk)
 tagp(x+292,ytop-ks,'Nose arc',9.8)
 lab(x,388,'Side centre is 1″ '+('above' if left else 'below')+' the 36″ blank, measured from its inner edge.',10.7,red,'b')
lab(824,646,'N1 + N2    /    Downstage nose',15,ink,'b')
stock(824,ytop,kk,{'N1':(mod,lambda x,y:(65+x,y-96)),'N2':(mod,lambda x,y:(x,y-96+18.625))},
 [(44,6.8,'N1   /   centreline at right',10.4),(20,25.45,'N2   /   centreline at left',10.4),(48,42.5,'Keep   /   96″ × 10 3/4″',11)])
for xx in [824,824+65*kk,1184]:ext(xx,ytop,xx,618)
hdim(824,824+65*kk,614,'65″ blank',11)
hdim(824+65*kk,1184,614,'30 7/8″ offcut',10.1)
for i in range(2):
 y=ytop-i*18.625*kk
 ext(824+65*kk,y,824+65*kk,y-18.5*kk)
 lab(824+80.5*kk,y-9.25*kk-3,'30 7/8″ × 18 1/2″',10,steel,'b','c')
 ext(824,y-18.5*kk,1184,y-18.5*kk)
 ax=824+kk*(21 if i==0 else 44)
 ay=y-kk*(cv.depth3(44)-96)
 leader(ax+(39 if i else -39),y-11,ax,ay)
 tagp(ax+(39 if i else -39),y-11,'Nose arc',9.5)
lab(824,388,'Both blanks are 65″ × 18 1/2″. See the centre layout below.',10.7,red,'b')
ln(40,371,1184,371,rule,.8)
lab(40,343,'Nose arc  /  same centre for both wings and nose',16.2,ink,'b')
# Layout in assembly orientation, including the off-sheet centre of the nose.
def nose_locator(x,y,k):
 def pt(a,b):return x+k*a,y-k*(b-cv.c)
 for i in ['N1','N2']:polygon([pt(a,b) for a,b in mod[i]],tints['N'],ink,.9)
 xx,yy=pt(0,seam)
 ext(x,y,x+143,y);ext(xx,yy,xx+143,yy)
 vdim(xx+136,y,yy,frac(seam-cv.c))
 ln(x,y,x,y-k*cv.R-10,teal,.85,[6,3,1,3])
 u,v=pt(*cv.sweep(1)[19])
 radius(x,y,u,v,cv.R,.49,10.2)
 lab(x+11,y-22,'Centreline',10,teal,'b')
 lab(x+11,yy+7,'96″ seam',10.2,steel,'b')
 for n in (-1,1):lab(x+32*n,yy-12,'N1' if n<0 else 'N2',10.2,ink,'b','c')
nose_locator(150,311,1.61)
para(40,89,270,f'Extend the centreline {frac(seam-cv.c)} behind the straight seam to locate the nose centre.',10.8,steel,14)
def item(x,y,num,title,desc,w=502):
 box(x,y-6,24,21,pale);lab(x+12,y,num,10.8,teal,'b','c')
 lab(x+37,y,title,12.2,teal,'b')
 return para(x+37,y-18,w-37,desc,11.3,ink,16)
item(307,310,'01','Mark the radius change',f'On each wing mark {frac(cv.td)} from the W8 end and {frac(cv.tx-48)} from the inner edge. Swing the {frac(cv.r)} radius to that point.',292)
item(307,226,'02','Finish the wing tips',f'The nose centre lies {frac(-cv.c)} left of the W8 end and 48″ beyond the inner edge, above L1 or below R1 as shown. Swing the {frac(cv.R)} radius to the seam.',292)
item(307,127,'03','Check the nose blanks',f'At the seam, mark {frac(swing)} from centreline. The original trace reaches {frac(trace)}. Verify on a template before trimming.',292)
ln(610,70,610,352,rule,.8)
lab(636,343,'Save these offcuts',17,ink,'b')
lab(636,322,'Option B uses 5 1/4″ rails and an 8 1/4″ centre support. Check grade and size.',11.4,steel)
box(636,286,548,24,ink)
for xx,t in [(646,'SOURCE'),(765,'OFFCUT STOCK'),(962,'POSSIBLE YIELD')]:lab(xx,294,t,10.6,white,'b')
for ii,r in enumerate([('L1 and R1','2 at 96″ × 11 7/8″','4 at 96″ × 5 1/4″'),('Nose rip','1 at 96″ × 10 3/4″','2 at 96″ × 5 1/4″  *'),('Nose ends','2 at 30 7/8″ × 18 1/2″','Reserve one end for CL-01')]):
 yy=266-ii*25
 if ii%2==0:box(636,yy-7,548,25,mist)
 for xx,t in zip([646,765,962],r):lab(xx,yy,t,11.2,ink)
para(636,191,548,'* Two full strips leave no trim allowance with two 1/8″ saw passes. Check suitability and orientation before counting any offcut toward framing.',11.2,steel,15.5)
warn(636,66,548,85,'BEFORE RELEASE','Verify seams, support under the narrow tips, load paths, panel orientation, module connections and access with the qualified structural reviewer. Test the bend of the 1/8″ fascia against the confirmed template.')
c.showPage()
head(3,'Four-sheet alternative  /  keep C1 whole',legend)
plan(327,600,3.045,2)
ln(626,65,626,648,rule,.85)
lab(658,644,'Sheet D   /   five pieces from one sheet',16.2,ink,'b')
k=5.44
# D3 uses the left 48″ of the 23¾″ strip. Show its full rough blank
# under the traced shape and keep the later ⅛″ crosscut outside that blank.
stock(658,597,k,{'D1':(parts,lambda x,y:(y,-x-72)),'D2':(parts,lambda x,y:(y,84-x+12.125)),
 'D3':(parts,lambda x,y:(x+24,24.25+y-seam)),'D4':(parts,lambda x,y:(48.125-24-x,24.25+y-96)),'D5':(parts,lambda x,y:(96-x+24,48-y+96))},
 [(24,6,'D1   /   96″ × 12″ blank',12),(24,18,'D2   /   96″ × 12″ blank',12),(24,33.5,'D3   /   48″ × 18½″ blank',12),(57,28.8,'D4',11),(87,43.5,'D5',11)])
for a,b,u,v in [(0,42.75,48,42.75),(0,24.25,0,42.75),(48,24.25,48,48)]:
 ext(658+a*k,597-b*k,658+u*k,597-v*k)
lab(658+24*k,597-45.9*k,'D3 blank limit shown dotted',10.5,steel,'b','c')
xx=658+cv.s*k
ext(658,597,658,624);ext(xx,597,xx,624)
hdim(658,xx,620,frac(cv.s),10.8)
ext(xx,597,xx,597-24.125*k)
for n in range(2):
 yy=597-k*(6+n*12.125)
 leader(xx,yy,xx,yy+(31 if n==0 else -32))
 tagp(xx+63,yy,frac(cv.r)+' radius',10.3)
 tagp(xx-61,yy,'Centre 25″ '+('above' if not n else 'below'),10.3)
for u,v in [(24.125+48,24.25+cv.depth3(48)-96),(120-48,48-cv.depth3(48)+96)]:
 leader(1050,400.5,658+k*u,597-k*v)
tagp(1050,400.5,frac(cv.R)+' radius',10.5,23)
para(658,313,528,f'For D1 and D2, measure {frac(cv.s)} from the left. Place the centre 25″ past the inner long edge, above D1 or below D2 as shown. Lay out each strip separately.',10.7,red,14.1,'b')
ln(658,281,1184,281,rule,.75)
item(658,254,'01','Keep C1 square. Cut the nose from sheet D.',
 'Allow ⅛″ per cut. Rip two 12″ strips for D1 and D2. Crosscut 48″ from the 23¾″ remainder. The 48″ section yields the 18½″ deep D3 blank. Save the 47⅞″ × 23¾″ offcut for D4 and D5.',524)
item(658,181,'02','Mark one continuous nose across D4, D3 and D5',
 f'Centre D3 against C1. Mark its midpoint 24″ from either end. Extend the centreline {frac(seam-cv.c)} behind the straight seam to locate the pivot. Swing a {frac(cv.R)} radius. On the trace, D3 measures {frac(cv.h-seam)} at centre and {frac(depth(24)-seam)} at each end.',524)
para(658,96,524,'Nest the two tips in opposite corners as shown. Reverse the face of D4. Verify the grain and both faces before cutting.',11.3,teal,16.3,'b')
lab(40,205,'C1   /   48″ × 96″ standard riser',15.5,teal,'b')
para(40,180,555,f'Centre the 48″ end against W8. Run the full 96″ toward the audience. On A1 and B1, mark each side centre 23″ from the inner edge and {frac(cv.s)} from W8. Change radius at {frac(cv.tx)} from centreline and {frac(cv.td)} from W8.',11.3,ink,16.2)
warn(40,65,553,75,'94.1% TOP AREA USE   /   ALTERNATE DECK ONLY','With a matching C1 riser, allow three more sheets for the top. P04–08 cover the five-sheet option. Review the alternate framing, joint support and connections before use.')
c.showPage()
c.save()



