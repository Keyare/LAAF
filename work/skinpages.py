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
 frame(x,y,'01–10','ONE BLANK EACH')
 lab(x+11,y+ch-50,'Gross width × height',10.7,steel,'b')
 for i in range(1,11):
  Y=y+ch-54-i*15
  id=sheets[i][0][0]
  box(x+12,Y-1,8,8,tint(pieces[id]['wall']),steel,.25)
  lab(x+28,Y,str(i).zfill(2),10.8,steel,'m')
  lab(x+60,Y,id,10.8,ink,'b')
  lab(x+cw-10,Y,dim(pieces[id]['w'],pieces[id]['h']),10.4,steel,'r','r')
 ln(x+10,y+32,x+cw-10,y+32,rule,.65)
 lab(x+10,y+13,'Rip 05 and 06 to 44⅜″ after fitting.',10.3,gold,'b')
def cutcard(x,y,n):
 hint='RIP FIRST' if n<20 or 27<=n<=30 else 'CROSSCUT FIRST'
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
  fitline(id,dx+u*S,dy+v*S,w*S,h*S,r)
  if id in fits:
   fw,edge=fits[id]
   move=p['w']-fw if edge=='L' else 0
   badge(dx+(u+(0 if r else move))*S,dy+(v+(move if r else 0))*S,
         (w if r else fw)*S,(fw if r else h)*S,id,'',9.3)
  elif min(w,h)>2:
   badge(dx+u*S,dy+v*S,w*S,h*S,id,'',min(10.2,h*S*.75))
  else:
   box(dx+u*S,dy+v*S,w*S,h*S,'#755599',ink,.5)
  by=y+ch-49-i*step
  col='#734895' if min(w,h)==2 else gold if id in fits else ink
  lab(x+116,by,id+(' *' if r else ''),10.6 if step<35 else 11.7,col,'b')
  lab(x+116,by-12.2,dim(p['w'],p['h']),10.25 if step<35 else 10.95,steel,'r',maxw=96)
  if i<len(sheets[n])-1:ln(x+116,by-16.25,x+cw-10,by-16.25,rule,.55)
 if n in (16,22,23,28):
  para(x+116,y+54,95,'Purple marks a 2″ reveal strip.',10.2,'#734895',13)
def slot(i):return (40+(i%5)*(cw+10),417-257*(i//5))
head(2,'Sheet assignments 01–19','⅛″ skin on 48″ × 96″ sheets with ⅛″ kerfs. Sizes are gross blanks. Amber dashes mark trial trim lines. Fit against the adjoining timber and check the skins before cutting.')
unsplit(*slot(0))
for j in range(11,20):cutcard(*slot(j-10),j)
textblock(40,62,361,82,f'{len(sheets)} FACE SHEETS  /  {len(layout)} RECTANGULAR BLANKS',f'The blanks use {area:.2f} of {32*len(sheets)} ft² before shaping ({area/(32*len(sheets)):.1%}). Faces use sheets 1–30 and 37. Keep 31–36 for the wrap, alcoves, sightline returns and surround.')
textblock(411,62,375,82,'W8   /   SAVE THE TWO COLUMN CUTOUTS','Shape the niches on W8G and W8C from sheets 13 and 17. Reserve each 9¼″ × 84″ column cutout for two 3½″ × 75″ returns on drawing W11. Check the mantel relief before cutting.')
textblock(796,62,388,82,'W5 AND W11   /   FIT AT THE PILLARS','Keep the 48″ frames. Scribe W5A and W11B to about 45¾″. Fit W5B and W11A at 16⅛″. Match the tops. See W09 for skin stops and W12 for outer pillars.',hot,gold)
c.showPage()
head(3,'Sheet assignments 20–28 and 37','An asterisk (*) marks a blank turned 90°. Read the gross width × height as hung. Amber dashes show trial trim lines. Check the finish direction.')
for j in range(20,29):cutcard(*slot(j-20),j)
cutcard(*slot(9),37)
textblock(40,62,361,82,'SHEETS 20 AND 21   /   CLOSE FIT','Crosscut 59¾″ first. Trim the remaining 36⅛″ to 36″. Cut the 14½″ strip to 57″ after ripping. On 14 and 15 save both 32″ × 15⅛″ ends.')
textblock(411,62,375,82,'SHEETS 26–28   /   W6 AND W10 PATCHES','On 26 crosscut 60″ before turning W1BT. Save 11⅞″ × 35⅞″. Rip 27 and 28 first, saving both 24⅛″ × 35⅞″ ends. Keep an 8″ × 21″ patch each from 26 and 27.')
textblock(796,62,388,82,'W8   /   NICHE TOPS','Crosscut 57″ on 37 for W8CT. On 24 and 25 keep W8GT and W8GT2 together. Their joint lands over the left jamb of the right niche, 189⅞″ from the left edge of W8.',hot,gold)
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
 para(517,170,308,'W6 and W10 extend 21 inches above the lower flats. Reserve patches on 26 and 27. Check the exposed backs on site before cutting.',10.3,gold,13.6,'b')
 # Offset corner. The side is a scribe allowance between two parallel faces.
 box(931,270,108,6,'#e0d5f1',ink,.8)
 box(1033,276,6,38,'#c6dae9',ink,.8)
 box(1039,308,74.25,6,'#abddd6',ink,.8)
 lab(982,284,'F   8',10.8,ink,'b','c')
 lab(1048,288,'S   2',10.8,ink,'b')
 lab(1076,324,'B   5 1/2',10.8,ink,'b','c')
 box(931,276,6,58,'#ffe0a5',ink,.8)
 lab(923,311,'R   3¼',10.5,gold,'b','r')
 lab(1017,251,'W12 from the audience   /   Mirror for W4',10,steel,'r','c')
 para(863,225,308,'The 8″ front and the 5½″ exposed setback run parallel. Fit the 2″ reveal between them. Below the 96″ seam, the mask meets the end of the setback frame.',10.8,ink,14.7)
 para(863,170,308,'Add R and RT opposite the 2″ reveal. From the audience, these go on the right of W4 and the left of W12.',10.3,gold,13.6,'b')
 textblock(40,62,452,65,'FRAME DEPTHS   /   CHECK BEFORE SKINNING','W6 and W10 use full 1×4 fronts and 2¼″ returns. W4 and W12 use 2″ front rails, a shared corner and a bevelled post. Other faces take 1½″ rips.',pale,teal,10.5)
 textblock(504,62,334,65,'SQUARE RETURNS   /   SEE W09','Keep W6 and W10 square. Template each angled joint with its blocks before making cuts.',pale,teal,10.3)
 textblock(850,62,334,65,'FOUR EXTRA RETURNS   /   SEE W13','W4R and W12R use 32 and 33. Both RT tops use 35. Count these separately from the 28 blanks above.',pale,teal,10.3)
 c.showPage()
pillar_page()
c.save()
