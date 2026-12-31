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
 f=Fraction(round(x*8),8); i=f.numerator//f.denominator
 return str(i) if f.denominator==1 else (str(i)+' ' if i else '')+str(f-i)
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
parts={'A1':outline(-72,-24,0,96),'B1':outline(24,72,0,96),'C1':outline(-24,24,18.5),
 'D1':outline(-84,-72),'D2':outline(72,84),'D3':outline(-24,24,0,18.5),'D4':outline(-72,-24,96),'D5':outline(24,72,96)}
mod={'M1':outline(-48,48,0,48),'M2':outline(-48,48,48,96),'L1':outline(-84,-48,0,96),'R1':outline(48,84,0,96),'N1':outline(-84,0,96),'N2':outline(0,84,96)}
def area(p):return abs(sum((u-x)*(v+y)/2 for (x,y),(u,v) in zip(p,p[1:]+p[:1])))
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
def tagp(x,y,t,ds=10):
 width=fm.stringWidth(t,'b',ds)
 box(x-width/2-3,y-2.5,width+6,ds+4,white)
 lab(x,y,t,ds,red,'b','c')
def centres(X,Y,k,option):
 for i in range(3):
  q=cv.sweep(i)
  for n in range(0,len(q)-1,2):ln(X(q[n][0]),Y(q[n][1]),X(q[n+1][0]),Y(q[n+1][1]),red,1.2)
  x,d=cv.centres[i];cx,cy=X(x),Y(d)
  a,b=q[36] if i!=1 else q[26]
  ln(cx,cy,X(a),Y(b),red,.84,[4,3])
  pivot(cx,cy)
  if i!=1:
   sig=-1 if x<0 else 1
   tx=X(sig*33);ty=cy+9 if option==1 else cy-11
   tagp(tx,ty,('C01' if i==0 else 'C03')+'   R 37',10.6)
   tagp(tx,ty-13,f'X {x:+.0f}   D 62.924',9.7)
   ln(cx+(-5*sig),cy,tx+sig*19,ty+2,red,.7)
  else:
   tagp(cx+78,cy-3,'C02    R 120.810    X 0    D −6.467',9.4)
 for sign in (-1,1):
  a,b=X(sign*cv.tx),Y(cv.td)
  box(a-2,b-2,4,4,red)
  lab(a+sign*12,b-8,'T',10,red,'b','c')
def leader(x,y,u,v):
 ln(x,y,u,v,red,1,[4,2]);angle=math.atan2(v-y,u-x)
 for t in (angle-.45,angle+.45):ln(u,v,u-6*math.cos(t),v-6*math.sin(t),red,1.3)
def plan(x0,y0,k,option=1):
 def X(x):return x0+k*x
 def Y(y):return y0-k*y
 items=mod if option==1 else parts
 for i,pts in items.items():polygon([(X(x),Y(y)) for x,y in pts],tints[i[0]],ink,1.1)
 polygon([(X(x),Y(y)) for x,y in outline(-84,84)],None,ink,1.55)
 ln(x0,Y(0)+9,x0,Y(114.35)-11,teal,.85,[6,4,1,4])
 lab(x0,Y(114.35)-24,'CL   /   DOWNSTAGE',10,teal,'b','c')
 cuts=[-84,-48,48,84] if option==1 else [-84,-72,-24,24,72,84]
 for xx in cuts:ln(X(xx),y0+2,X(xx),y0+(45 if abs(xx)==84 else 17),axis,.65)
 hdim(X(-84),X(84),y0+43,'168  /  14 ft    -    W8 face',11)
 for a,b in zip(cuts,cuts[1:]):hdim(X(a),X(b),y0+13,str(b-a))
 for d in [0,96,114.34275]:
  end={0:-84,96:-64.30,114.34275:0}[d]
  ln(X(-84)-21,Y(d),X(end)-1,Y(d),axis,.6,[3,2])
 vdim(X(-84)-17,y0,Y(96),'96');vdim(X(-84)-17,Y(96),Y(114.34),'~18 3/8')
 if option==1:
  for i,xx,d,t in [('M1',0,23,'96 x 48   /   centre module'),('M2',0,71,'96 x 48   /   centre module'),('L1',-66,40,'36 x 96 blank'),('R1',66,40,'36 x 96 blank')]:
   if xx==0:box(x0-93,Y(d)-23,186,44,tints[i[0]])
   lab(X(xx),Y(d),i,18,ink,'b','c');lab(X(xx),Y(d)-18,t,11.5,ink,'r','c')
  for i,xx in [('N1',-23),('N2',23)]:lab(X(xx),Y(105),i,13,ink,'b','c')
  for yy in [0,48,96]:lab(X(48)-6,Y(yy)+(-15 if yy==0 else 6),'D '+str(yy),9.2,teal,'b','r')
  lab(X(-66),Y(7),'STAGE RIGHT',9.5,teal,'b','c');lab(X(66),Y(7),'STAGE LEFT',9.5,teal,'b','c')
  lab(X(-83),Y(112),'120.5 sq ft   /   top only',10.2,steel,'b')
  lab(X(83),Y(112),'2 modules + 3 sheets',10.2,steel,'b','r')
 else:
  for i,xx,d,t in [('A1',-48,44,'48 x 96'),('B1',48,44,'48 x 96'),('C1',0,58,'48 x 96'),('D3',0,8.3,'48 x 18 1/2')]:
   if xx==0:box(x0-41,Y(d)-18,82,35,tints[i[0]])
   lab(X(xx),Y(d),i,15,ink,'b','c');lab(X(xx),Y(d)-15,t,11.2,ink,'r','c')
  for i,xx in [('D1',-78),('D2',78)]:
   lab(X(xx),Y(40),i,13,ink,'b','c');lab(X(xx),Y(40)-14,'12',10,ink,'r','c')
  for i,xx in [('D4',-37),('D5',37)]:lab(X(xx),Y(103.3),i,12,ink,'b','c')
  for xx in [-72,72]:
   ln(X(xx),Y(89.39),X(xx),Y(96),axis,.65,[3,2])
   ln(X(xx),Y(96),X(math.copysign(64.30,xx)),Y(96),axis,.65,[3,2])
  lab(X(-81),Y(0)-16,'SR',9.5,teal,'b');lab(X(81),Y(0)-16,'SL',9.5,teal,'b','r')
  lab(X(-83),Y(112),'D = 96 at nose seams',10.2,steel,'b')
  lab(X(83),Y(112),'8 pieces   /   4 sheets',10.2,steel,'b','r')
 centres(X,Y,k,option)
head(1,'Casket platform  /  two centre modules','Red crosses locate three pivots. Red dashes show the swing. The dark edge follows sheet 3. Check up to 0.684 in. difference on a template first.')
plan(414,608,3.965)
ln(811,66,811,652,rule,.85)
lab(836,638,'Original trace stations',17,ink,'b')
para(836,615,344,'Measure X either way from centreline. Measure D downstage from the face of wall 8. Fair a smooth curve through the points. Values are scaled to the nearest 1/8 in.',11.4,steel,15.9)
box(836,543,348,21,ink)
for xx,t in [(849,'X  /  OFFSET'),(1052,'D  /  DEPTH'),(1172,'PAST 96')]:lab(xx,549,t,10,white,'b','l' if xx==849 else 'r')
stations=[0,6,12,18,24,30,36,42,48,54,60,64,66,72,75,78,80,82,83,83.5,84]
for i,x in enumerate(stations):
 y=527-i*16.65; d=(depth(x)+depth(-x))/2
 if i%2==0:box(836,y-4.5,348,16.65,mist)
 if x in [0,24,48,72,84]:box(836,y-4.5,3,16.65,teal)
 for xx,t in [(849,frac(x)),(1052,frac(d)),(1172,frac(d-96) if d>96 else '-')]:lab(xx,y,t,10.9,ink,'m','l' if xx==849 else 'r')
ln(836,187,1184,187,rule,.7)
para(836,166,346,'T = arc change at X ±67.749, D 93.558. C01 and C03 start on the straight sides. C02 is 6.467 in. upstage of W8. See G01–02 for the three swings.',11.2,steel,15)
para(836,99,347,'At D 96, trace X ≈ ±64.30. Swing X ≈ ±64.00. Verify before cutting.',11.2,gold,15,'b')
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
head(2,'Module option  /  three sheets for the wings and nose','Allow a 1/8 in saw kerf between blanks. Start with usable 48 x 96 sheets and check actual stock sizes. The two centre tops stay intact.')
kk=3.75
for x,part,which in [(40,'L1','Stage right wing'),(432,'R1','Stage left wing')]:
 lab(x,635,part+'    /    '+which,15,ink,'b')
 stock(x,618,kk,{part:(mod,lambda u,v:(v,-48-u if part=='L1' else 84-u))},[(22,17,part+'   /   96 x 36',11),(24,42,'Keep   /   96 x 11 7/8',10)])
 px=x+cv.s*kk;py=618-kk*(-1 if part=='L1' else 37)
 pivot(px,py);a,b=cv.sweep(0 if part=='L1' else 2)[36]
 ln(px,py,x+b*kk,618-kk*(-48-a if part=='L1' else 84-a),red,1,[4,2])
 tagp(px-24,569 if part=='L1' else 519,('C01' if part=='L1' else 'C03')+'   R 37',11)
 lab(x,419,'Pivot 62.924 from left, 1 in. '+('above blank.' if part=='L1' else 'below 36 in. blank.'),10.8,red,'b')
 tagp(x+302,453,'C02  R 120.810',9.4)

lab(824,635,'N1 + N2    /    Downstage nose',15,ink,'b')
stock(824,618,kk,{'N1':(mod,lambda x,y:(65+x,y-96)),'N2':(mod,lambda x,y:(x,y-96+18.625))},
 [(44,6.8,'N1   /   CL at right',10.5),(19,25.45,'N2   /   CL at left',10.5),(48,42.5,'Keep   /   96 x 10 3/4',11)])
for i in range(2):
 ln(824+65*kk,618-i*18.625*kk,824+65*kk,618-i*18.625*kk-18.5*kk,steel,.6,[4,2])
 lab(824+80.5*kk,618-(9.25+i*18.625)*kk-3,'30 7/8 x 18 1/2',10,steel,'b','c')
 ln(824,618-(18.5+i*18.625)*kk,1184,618-(18.5+i*18.625)*kk,steel,.6,[4,2])
for j,u in enumerate([65,0]):
 xx=824+u*kk; yy=618-j*18.625*kk
 leader(xx,yy-52,xx,yy+9)
 tagp(xx+(-57 if not j else 61),yy-45,'C02   R 120.810',10)
lab(824,419,'Pivot 102.467 above each D 96 edge, on its CL extension.',10.7,red,'b')

ln(40,400,1184,400,rule,.8)
lab(40,368,'Lay out the curved edges',17,ink,'b')
def item(x,y,num,title,desc,w=502):
 box(x,y-6,24,21,pale);lab(x+12,y,num,10.8,teal,'b','c')
 lab(x+37,y,title,12.2,teal,'b')
 return para(x+37,y-18,w-37,desc,11.3,ink,16)
item(40,335,'01','L1 and R1    /    Side radius 37','Rotate the wings as shown. Lay out the marked pivot 1 in. beyond the 36 in. width. Swing from D 62.924 to T at D 93.558, 19.749 from the inner seam.',547)
item(40,249,'02','C02    /    Finish each wing with the centre swing','Extend the W8 end 6.467 in. to the left. The pivot is 48 in. beyond the inner seam toward centreline. Swing R 120.810 from T to the nose seam. Use a full-size template to transfer this short segment.',547)
item(40,166,'03','N1 and N2    /    Use the same centre','At D 96, the three-centre swing meets each blank 63.996 in. from CL. The saved trace meets it about 64.30 in. out. Reconcile the difference before trimming. See G01–02.',547)
ln(610,70,610,373,rule,.8)
lab(636,368,'Save these offcuts',17,ink,'b')
lab(636,345,'Option B uses 5¼ in. rails and an 8¼ in. centre support. Check grade and size.',11.4,steel)
box(636,305,548,24,ink)
for xx,t in [(646,'SOURCE'),(765,'OFFCUT STOCK'),(962,'POSSIBLE YIELD')]:lab(xx,313,t,10.6,white,'b')
for ii,r in enumerate([('L1 and R1','2 at 96 x 11 7/8','4 at 96 x 5 1/4'),('Nose rip','1 at 96 x 10 3/4','2 at 96 x 5 1/4  *'),('Nose ends','2 at 30 7/8 x 18 1/2','Reserve one end for CL-01')]):
 yy=285-ii*25
 if ii%2==0:box(636,yy-7,548,25,mist)
 for xx,t in zip([646,765,962],r):lab(xx,yy,t,11.2,ink)
para(636,206,548,'* Two full strips here leave no trim allowance with two 1/8 in saw passes. These quantities describe recoverable stock only. Check suitability and orientation before counting any piece toward framing.',11.2,steel,15.5)
warn(636,66,548,85,'BEFORE RELEASE','Verify seams, support under the narrow tips, load paths, panel orientation, module connections and access with the qualified structural reviewer. Test the bend of the 1/8 in fascia against the confirmed template.')
c.showPage()
head(3,'Alternate  /  four sheets from fresh stock','Red crosses locate pivots. T marks changes at X ±67.749, D 93.558. The three swings differ from the dark trace by up to 0.684 in. Verify before cutting.')
plan(327,600,3.045,2)
ln(626,65,626,648,rule,.85)
lab(658,625,'Sheet D   /   five pieces from one sheet',16.2,ink,'b')
k=5.44
stock(658,603,k,{'D1':(parts,lambda x,y:(y,-x-72)),'D2':(parts,lambda x,y:(y,84-x+12.125)),
 'D3':(parts,lambda x,y:(x+24,24.25+y)),'D4':(parts,lambda x,y:(48.125-24-x,24.25+y-96)),'D5':(parts,lambda x,y:(96-x+24,48-y+96))},
 [(24,6,'D1   /   96 x 12 blank',12),(24,18,'D2   /   96 x 12 blank',12),(24,33.5,'D3   /   48 x 18 1/2',12),(57,28.8,'D4',11),(87,43.5,'D5',11)])
ln(658+48*k,603-42.75*k,658+48*k,603-48*k,steel,.75,[3,2])
for n,txt in enumerate(['D1 / C01  R 37','D2 / C03  R 37']):
 xx=658+cv.s*k; yy=603-k*(6+n*12.125)
 leader(xx,yy,xx,yy+(31 if n==0 else -32));tagp(xx-60,yy-3,txt,10.3)
tagp(1045,412,'C02   R 120.810',10.5)
para(658,326,528,'D1 and D2 pivots are 62.924 from the left, 25 beyond the inner long edge toward CL. D4 and D5 use C02 on the CL extension, 102.467 upstage of their D 96 seam.',10.6,red,13.3,'b')
ln(658,302,1184,302,rule,.75)
item(658,272,'01','Assign the outer strips and rear cap','Allow a 1/8 in kerf per pass. Rip two 12 in strips, leaving 23 3/4 in. Crosscut 48 in from the remaining strip and rip it to 18 1/2 in for D3. Trace D1 and D2 with the wall edge at left.',524)
item(658,188,'02','Nest the tips from opposite corners','Use the P01 curve beyond D = 96, from X = 24 to about 64.30. D4 begins against the upper left of the small blank and D5 against its lower right. D4 reverses its face in this nest.',524)
para(658,105,524,'D4 reverses face. Transfer the approved template before nesting. Use the same three pivots shown on the assembled plywood diagram.',11.3,teal,16.3,'b')
lab(40,202,'A1 and B1   /   R 37 to T, then R 120.810',15.5,ink,'b')
para(40,177,555,'Each side pivot is 23 in. from the inner A1 or B1 edge, D 62.924. C1 starts at D 18½. Its C02 pivot lies 24.967 in. behind that edge on CL. Check template fit.',11.3,ink,16.2)
warn(40,65,553,75,'94.1% TOP AREA USE   /   120.5 OF 128 SQ FT','Four sheets are the area minimum for one top layer. This excludes all framing, legs, fascia and finish. Resolve every seam and support with the structural reviewer before fabrication.')
c.showPage()
c.save()



