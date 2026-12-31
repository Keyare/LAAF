from skinpdf import *
cw=220.8
ch=246
S=1.985
offcuts={14:[(0,80.875,32,15.125)],15:[(0,80.875,32,15.125)],25:[(38.25,0,9.75,57)],26:[(30.625,60.125,16.25,35.875)],27:[(0,69.25,48,26.75)],28:[(0,60.125,48,35.875)]}
for j,sc in offcuts.items():
 for x,y,w,h in sc:
  assert x+w<=48 and y+h<=96
  for k,a,b,t,v,_ in sheets[j]:
   assert x+w+K<=a or y+h+K<=b or a+t+K<=x or b+v+K<=y,(j,k)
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
 hint='RIP FIRST' if n<20 or n==26 else 'CROSSCUT FIRST'
 frame(x,y,'Sheet '+str(n),hint)
 dx=x+10;dy=y+12
 box(dx,dy,S*48,S*96,white,steel,.8)
 if n in offcuts:
  for u,v,w,h in offcuts[n]:
   box(dx+u*S,dy+v*S,w*S,h*S,'#f1f6f6',teal,.5)
   badge(dx+u*S,dy+v*S,w*S,h*S,'KEEP','',8.5)
 for i,(id,u,v,w,h,r) in enumerate(sheets[n]):
  p=pieces[id]
  box(dx+u*S,dy+v*S,w*S,h*S,tint(p['wall']),ink,.64)
  badge(dx+u*S,dy+v*S,w*S,h*S,id,'',10.2)
  by=y+ch-55-i*44
  lab(x+117,by,id+(' *' if r else ''),11.7,ink,'b')
  lab(x+117,by-15,dim(p['w'],p['h']),10.95,steel,'r',maxw=96)
  if i<len(sheets[n])-1:ln(x+117,by-23,x+cw-10,by-23,rule,.55)
 if n==27:lab(x+117,y+21,'* Rotate 90°',10.2,gold,'b')
def salvage(x,y):
 frame(x,y,'Keep list','SIX OFFCUTS')
 lab(x+11,y+ch-53,'Reserve these before cleanup.',10.5,steel,'b')
 for i,(n,ps) in enumerate(offcuts.items()):
  a,b,w,h=ps[0]
  by=y+ch-77-i*18.5
  lab(x+12,by,'Sheet '+str(n),10.6,teal,'b')
  lab(x+cw-12,by,dim(w,h),10.8,ink,'r','r')
 ln(x+11,y+64,x+cw-11,y+64,rule,.65)
 keep=sum(w*h for ps in offcuts.values() for a,b,w,h in ps)/144
 lab(x+11,y+43,('%.1f ft² in usable rectangles'%keep),11.3,ink,'b')
 para(x+11,y+26,cw-22,'Check each piece for damage and grain before reuse.',10.3,steel,13)
def slot(i):return (40+(i%5)*(cw+10),417-257*(i//5))
head(2,'Sheet assignments 01–19','Use 1/8-inch scenic skin on one face. Each stock sheet is 48 × 96. Dimensions beside each diagram give blank width × height as hung. The layout includes a 1/8-inch kerf.')
unsplit(*slot(0))
for j in range(11,20):cutcard(*slot(j-10),j)
textblock(40,62,361,82,'28 SHEETS  /  57 RECTANGULAR BLANKS','The 13 faces use 829.55 of 896 ft² before shaping, or 92.6%. Separate stocks would require at least 31 sheets by face area. Pooling cuts saves at least three.')
textblock(411,62,375,82,'SCOPE OF THIS ESTIMATE','Includes nine broad walls and four masks. Excludes corners, returns, alcove lining, trim, spares and the walkable surface. The masks assume one continuous skin per face.')
textblock(796,62,388,82,'CHECK THE STOCK BEFORE RELEASING CUTS','The layout assumes full-size sheets, square factory edges and no trimming allowance. Verify actual kerf, surface direction, edge condition and joint backing.',hot,gold)
c.showPage()
head(3,'Sheet assignments 20–28','Read width × height in installed orientation. Lay out from the lower left of each stock sheet. Cut on the waste side and keep the marked offcuts for scenic details.')
for j in range(20,29):cutcard(*slot(j-20),j)
salvage(*slot(9))
textblock(40,62,361,82,'SHEETS 20 AND 21  /  CLOSE FIT','Separate the 59 3/4 section first. Trim the remaining 36 1/8 to 36. Cut the 14 1/2-wide strip to 57 after ripping. Check for undersized stock.')
textblock(411,62,375,82,'SHEETS 26 AND 27  /  CUT ORDER','On 26, rip a 30 1/2-wide strip first for W8HT and W15AT. On 27, crosscut the 60-inch section first. W13CT turns 90° in the nest. Confirm grain direction.')
textblock(796,62,388,82,'OPTIONAL FASCIA  /  CHECK FINISHED HEIGHT AND BEND','For a 9-inch face, 27 and 28 yield five 48-inch strips. Keep 32-inch lengths from 14 and 15 plus 31 inches each from 25 and 26 for the sides. Test the bend and field-fit the joints.',hot,gold)
c.showPage()
c.save()
