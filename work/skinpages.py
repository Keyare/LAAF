from skinpdf import *
cw=220.8
ch=246
S=1.985
def frame(x,y,a,b):
 box(x,y,cw,ch,white,rule,.8)
 box(x,y+ch-31,cw,31,mist)
 lab(x+10,y+ch-20,a,12.5,ink,'b')
 lab(x+cw-10,y+ch-20,b,10.3,teal,'b','r')
def unsplit(x,y):
 frame(x,y,'01–10','KEEP FULL SIZE')
 lab(x+11,y+ch-50,'One 48 × 96 blank per sheet',10.7,steel,'b')
 for i in range(1,11):
  Y=y+ch-54-i*15
  id=sheets[i][0][0]
  box(x+12,Y-1,8,8,tint(pieces[id]['wall']),steel,.25)
  lab(x+28,Y,str(i).zfill(2),10.8,steel,'m')
  lab(x+60,Y,id,10.8,ink,'b')
  lab(x+cw-10,Y,'Niche' if i in [5,6] else ('Mask' if i>6 else 'Flat'),10.4,steel,'r','r')
 ln(x+10,y+32,x+cw-10,y+32,rule,.65)
 lab(x+10,y+13,'Shape W8C and W8G after layout.',10.3,gold,'b')
def cutcard(x,y,n):
 hint='RIP FIRST' if n<20 or n==26 or n>=29 else 'CROSSCUT FIRST'
 frame(x,y,'Sheet '+str(n),hint)
 dx=x+10;dy=y+12
 box(dx,dy,S*48,S*96,white,steel,.8)
 if n in offcuts:
  for u,v,w,h in offcuts[n]:
   box(dx+u*S,dy+v*S,w*S,h*S,'#f1f6f6',teal,.5)
   badge(dx+u*S,dy+v*S,w*S,h*S,'KEEP','',8.5)
 step=min(44,193/len(sheets[n]))
 for i,(id,u,v,w,h,r) in enumerate(sheets[n]):
  p=pieces[id]
  box(dx+u*S,dy+v*S,w*S,h*S,tint(p['wall']),ink,.64)
  if min(w,h)>2:
   badge(dx+u*S,dy+v*S,w*S,h*S,id,'',min(10.2,h*S*.75))
  else:
   box(dx+u*S,dy+v*S,w*S,h*S,'#755599',ink,.5)
  by=y+ch-49-i*step
  col='#734895' if min(w,h)==2 else ink
  lab(x+116,by,id+(' *' if r else ''),10.6 if step<35 else 11.7,col,'b')
  lab(x+116,by-12.2,dim(p['w'],p['h']),10.25 if step<35 else 10.95,steel,'r',maxw=96)
  if i<len(sheets[n])-1:ln(x+116,by-16.25,x+cw-10,by-16.25,rule,.55)
 if n in (16,17,22,23):
  para(x+116,y+54,95,'Purple line marks the 2-inch reveal strip.',10.2,'#734895',13)
def salvage(x,y):
 frame(x,y,'Keep list','FIVE OFFCUTS')
 lab(x+11,y+ch-53,'Reserve these before cleanup.',10.5,steel,'b')
 for i,(n,ps) in enumerate(offcuts.items()):
  a,b,w,h=ps[0]
  by=y+ch-77-i*18.5
  lab(x+12,by,'Sheet '+str(n),10.6,teal,'b')
  lab(x+cw-12,by,dim(w,h),10.8,ink,'r','r')
 ln(x+11,y+82,x+cw-11,y+82,rule,.65)
 keep=sum(w*h for ps in offcuts.values() for a,b,w,h in ps)/144
 lab(x+11,y+62,('%.1f ft² in usable rectangles'%keep),11.3,ink,'b')
 para(x+11,y+44,cw-22,'On sheet 26, set aside two 8 × 21 patches for the upper returns on W6 and W10. Check fit first.',10.3,steel,13)
def slot(i):return (40+(i%5)*(cw+10),417-257*(i//5))
head(2,'Sheet assignments 01–19','Use 1/8-inch scenic skin on 48 × 96 sheets. Cut sizes show width × height as hung. The layout includes a 1/8-inch kerf. Purple marks the pillar pieces shown on S04.')
unsplit(*slot(0))
for j in range(11,20):cutcard(*slot(j-10),j)
textblock(40,62,361,82,'30 SHEETS  /  85 RECTANGULAR BLANKS','The blanks use 920.81 of 960 ft² before shaping, or 95.9%. Sixteen pillar pieces share stock with the flats and masks. The other twelve use sheets 29 and 30.')
textblock(411,62,375,82,'SCOPE OF THIS ESTIMATE','Includes nine broad walls, four masks and six pillars. Allow separately for alcove and arch linings, trim, extra fascia, spares and the walkable surface.')
textblock(796,62,388,82,'CHECK THE STOCK BEFORE RELEASING CUTS','The layout assumes full-size sheets, square factory edges and no trimming allowance. Verify actual kerf, surface direction, edge condition and joint backing.',hot,gold)
c.showPage()
head(3,'Sheet assignments 20–28','An asterisk (*) marks a blank turned 90° on the stock sheet. Dimensions show installed width × height. Check grain and finish direction before using these layouts.')
for j in range(20,29):cutcard(*slot(j-20),j)
salvage(*slot(9))
textblock(40,62,361,82,'SHEETS 20 AND 21  /  CLOSE FIT','Separate the 59 3/4 section first. Trim the remaining 36 1/8 to 36. Cut the 14 1/2-wide strip to 57 after ripping. Check for undersized stock.')
textblock(411,62,375,82,'SHEETS 26–28  /  CUT ORDER','On 26, rip 30 1/2 first for W8HT and W15AT. On 27 and 28, crosscut 60 first. Take a 36-wide strip from the remainder for the turned pieces. Keep the 11 7/8-wide drop.')
textblock(796,62,388,82,'OPTIONAL 9-INCH FASCIA  /  VERIFY HEIGHT AND BEND','After reserving both patches, the five drops can supply up to 152 1/2 linear inches in short lengths. Allow extra stock for the balance. Confirm joints and actual lengths on the deck.',hot,gold)
c.showPage()
def pillar_page():
 head(4,'Pillars  /  28 blanks on six corners','The panels are laid flat and widened for clarity. F is front, S is side or reveal and B is the setback. T marks the upper blank. The small number is the stock sheet.')
 for i,wall in enumerate(['W2','W14','W4','W12','W6','W10']):
  wid,h=walls[wall]
  mid=40+(i+.5)*1144/6
  X=mid-wid*4.45
  Y=401
  lab(mid,642,wall+'    /    '+str(h)+' high',11.5,ink,'b','c')
  for b in [v for v in layout if v['wall']==wall]:
   x,y=X+b['x']*8.9,Y+b['y']*1.48
   w,ht=b['w']*8.9,b['h']*1.48
   fill={'front':'#e0d5f1','side':'#c6dae9','back':'#abddd6'}[b['face']]
   box(x,y,w,ht,fill,ink,.7)
   if b['w']==2:
    badge(x,y,w,ht,b['id'],str(b['sheet']),9.7)
   else:
    badge(x,y,w,ht,b['id'],str(b['sheet']),10.4)
    if not b['y']:lab(x+w/2,y+12,frac(b['w']),10.3,steel,'b','c')
  if i<5:ln(40+(i+1)*1144/6,401,40+(i+1)*1144/6,650,rule,.6)
 cutcard(40,141,29)
 cutcard(270.8,141,30)
 # Exploded sections. The line weight illustrates layer order, not the skin gauge.
 for x,t in [(504,'W2, W14, W6 AND W10'),(850,'W4 AND W12')]:
  box(x,141,334,ch,white,rule,.7)
  box(x,141+ch-31,334,31,mist)
  lab(x+10,367,t,11.7,ink,'b')
  lab(x+324,367,'PLAN',10,teal,'b','r')
 # L return. The side butts to the rear of the front face.
 box(603,270,108,6,'#e0d5f1',ink,.8)
 box(705,276,6,66,'#c6dae9',ink,.8)
 lab(651,284,'F   8',10.8,ink,'b','c')
 lab(720,307,'S   7 7/8',10.8,ink,'b')
 lab(671,251,'Audience side',10,steel,'r','c')
 para(517,225,308,'Allow the full 8-inch front to cover the side edge. The 7 7/8-inch side butts behind it, leaving an 8-inch outer dimension with the 1/8-inch skin.',10.8,ink,14.7)
 para(517,170,308,'W6 and W10 extend 21 inches above the lower flats. Fit the extra return patches from sheet 26 on site.',10.3,gold,13.6,'b')
 # Offset corner. The side is a scribe allowance between two parallel faces.
 box(931,270,108,6,'#e0d5f1',ink,.8)
 box(1033,276,6,38,'#c6dae9',ink,.8)
 box(1039,308,74.25,6,'#abddd6',ink,.8)
 lab(982,284,'F   8',10.8,ink,'b','c')
 lab(1048,288,'S   2',10.8,ink,'b')
 lab(1076,324,'B   5 1/2',10.8,ink,'b','c')
 lab(1017,251,'Audience side',10,steel,'r','c')
 para(863,225,308,'The 8-inch front and 5 1/2-inch setback run parallel. Allow 2 inches for the reveal. Scribe it between the two faces, accounting for both skin edges.',10.8,ink,14.7)
 para(863,170,308,'Verify the backing at the angled joint. Sheets 6 and 8 differ on its length, 9 1/4 versus 9 1/2.',10.3,gold,13.6,'b')
 textblock(40,62,452,65,'PROPOSED PILLAR FRAMES','Use two frames of 3/4 × 1 1/2 ripped stock on edge per pillar. Keep centres at 24 inches maximum and confirm backing at the 96-inch seam.',pale,teal,10.5)
 textblock(504,62,334,65,'L-SHAPED CORNERS','Pair a front frame with a perpendicular return. Mirror the assembly to suit its position on stage.',pale,teal,10.3)
 textblock(850,62,334,65,'STEPPED CORNERS','Pair the front frame with a parallel setback frame. Verify the reveal backing and corner angles before cutting.',pale,teal,10.3)
 c.showPage()
pillar_page()
c.save()
