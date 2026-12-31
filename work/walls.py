from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit
from math import *
for name,file in [('r','segoeui'),('b','segoeuib'),('t','georgia')]:
 pdfmetrics.registerFont(TTFont(name,'C:/Windows/Fonts/'+file+'.ttf'))
c=Canvas('work/walls.pdf',pagesize=(1224,792))
c.setTitle('Liars at a Funeral | Wall review')
c.setAuthor('Scenic review from Hans Saefkow’s drawings')
ink='#192F3A'; teal='#096E6B'; muted='#4A616B'; line='#B9CDCF'; pale='#E8F1F0'; off='#F2F6F6'; orange='#A44821'; amber='#FBEFE5'; white='#FFFFFF'; blue='#44678D'; lightblue='#E6ECF5'
def txt(x,y,t,sz=11,font='r',col=ink,a='l',mx=None):
 sw=pdfmetrics.stringWidth(t,font,sz)
 if mx and sw>mx: print('too wide',t,sw,mx)
 if a=='c': x-=sw*.5
 if a=='r': x-=sw
 if x<20 or x+sw>1204: print('page edge',x,y,t)
 c.setFillColor(HexColor(col));c.setFont(font,sz);c.drawString(x,y,t)
def para(x,y,w,t,sz=11,lead=15,col=muted,font='r'):
 for l in simpleSplit(t,font,sz,w):txt(x,y,l,sz,font,col);y-=lead
 return y
def L(x,y,X,Y,col=line,lw=.8,dash=None):
 c.setLineWidth(lw);c.setStrokeColor(HexColor(col));c.setDash(dash or []);c.line(x,y,X,Y);c.setDash([])
def rect(x,y,w,h,fill=white,stroke=None,lw=1):
 c.setLineWidth(lw);c.setFillColor(HexColor(fill))
 if stroke:c.setStrokeColor(HexColor(stroke))
 c.rect(x,y,w,h,fill=1,stroke=int(stroke!=None))
def start(n,title,sub,ref):
 txt(36,759,'LIARS AT A FUNERAL    /    THEATRE NORTHWEST                                          SCENIC CARPENTRY    •    WALLS',10.25,'b',teal)
 txt(1188,759,'REVIEW ONLY     /     W0'+str(n),10.5,'b',orange,'r')
 txt(36,719,title,29,'t');txt(1188,720,ref,11,'b',muted,'r')
 txt(36,695,sub,12,'r',muted)
 L(36,680,1188,680,ink,1.4)
 L(36,46,1188,46,ink,1)
 txt(36,26,'Design by Hans Saefkow    •    Theatre NorthWest    /    16 Dec 2026    /    Liars at a Funeral',10,'r',muted)
 txt(1188,26,'17″ × 11″     /     Dimensions in inches unless marked     /     Do not scale     /     W0'+str(n),10,'b',muted,'r')
def title(x,y,t):txt(x,y,t,14,'b')
def note(x,y,w,h,t,b,alert=False):
 rect(x,y,w,h,amber if alert else off)
 L(x+1.25,y,x+1.25,y+h,orange if alert else teal,2.5)
 txt(x+13,y+h-20,t,11.5,'b',orange if alert else teal)
 z=para(x+13,y+h-38,w-26,b,10.8,14.7)
 if z<y-5: print('check note',t,z-y)
def dimh(x,X,y,edge,t,col=teal,sz=10.5):
 L(x,y,X,y,col,.9,[1.25,2.2])
 for a in (x,X):
  L(a,edge,a,y+copysign(4,y-edge or 1),col,.85,[1.25,2.2])
  L(a-2.7,y-2.7,a+2.7,y+2.7,col,1)
 txt((x+X)/2,y+4,t,sz,'b',col,'c')
def dimv(x,y,Y,edge,t,col=teal,sz=10.5):
 L(x,y,x,Y,col,.9,[1.25,2.2])
 for a in (y,Y):
  L(edge,a,x+copysign(4,x-edge or 1),a,col,.85,[1.25,2.2])
  L(x-2.7,a-2.7,x+2.7,a+2.7,col,1)
 c.saveState(); c.translate(x-4,(y+Y)/2);c.rotate(90);c.setFillColor(HexColor(col));c.setFont('b',sz);c.drawCentredString(0,0,t);c.restoreState()
def arch(x,y,w,h,r,col=ink):
 p=c.beginPath();p.moveTo(x,y);p.lineTo(x,y+h-r)
 p.curveTo(x,y+h-.448*r,x+.224*w,y+h,x+.5*w,y+h);p.curveTo(x+.776*w,y+h,x+w,y+h-.448*r,x+w,y+h-r)
 p.lineTo(x+w,y);c.setFillColor(HexColor(white));c.setStrokeColor(HexColor(col));c.setLineWidth(1.1);c.drawPath(p,fill=1,stroke=1)
 L(x+.6,y,x+w-.6,y,white,1.65)
def num(v):
 return (str(int(v)) if int(v)>0 else '')+{0:'',.25:'¼',.5:'½',.75:'¾',.625:'⅝'}[v-int(v)]+'″'
def row(x,y,ws,vals,head=False):
 rect(x,y,sum(ws),27,ink if head else off)
 for i,(w,v) in enumerate(zip(ws,vals)):
  txt(x+8,y+8.25,v,10.6 if head else 11,'b' if head or i==0 else 'r',white if head else ink,'l',w-11);x+=w
start(1,'Wall locations & entrances','Read from the audience. The wall numbers follow the designer’s sequence, starting at the downstage end of stage right.','Source sheets 2–4, 6 & 8')
title(36,652,'Plan key')
txt(785,651,'UPSTAGE',10.25,'b',muted,'r')
cx=409;cy=274;s=1.275
def pt(x,y):return cx+x*s,cy+y*s
def seg(a,b,col=ink,w=5):L(*pt(*a),*pt(*b),col,w)
def flag(x,y,t,col=ink):
 x,y=pt(x,y); w=33 if len(t)>2 else 28
 rect(x-w/2,y-9,w,18,col);txt(x,y-3.45,t,10.2,'b',white,'c')
def pin(a,b,t,col=ink):
 seg(a,b,col,.85);flag(*b,t,col)
L(45,cy,775,cy,muted,1)
L(cx,cy-6,cx,621,muted,.7,[7,4,1,4])
txt(cx+7,622,'CL',10,'b',muted)
x,y=pt(-84,169);pp=c.beginPath();pp.moveTo(x,cy+232*s);pp.lineTo(x,y)
pp.curveTo(x,cy+141*s,cx-47*s,cy+117.75*s,cx,cy+117.75*s);pp.curveTo(cx+47*s,cy+117.75*s,cx+84*s,cy+141*s,cx+84*s,y);pp.lineTo(cx+84*s,cy+232*s);pp.close()
c.setFillColor(HexColor(off));c.setStrokeColor(HexColor(line));c.setLineWidth(1);c.drawPath(pp,fill=1,stroke=1)
txt(cx,cy+173*s,'Casket platform',12,'b',muted,'c')
txt(cx,cy+158*s,'14′–0″ wide',10.5,'r',muted,'c')
seg((-126,232),(126,232));pin((0,232),(0,255),'W8')
for side in (-1,1):
 def A(x,y):return x*side,y
 def J(x,y,X,Y,col=ink,w=5):seg(A(x,y),A(X,Y),col,w)
 def P(x,y,X,Y,i):
  pin(A(x,y),A(X,Y),'W'+str(i if side<0 else 16-i),teal if i%2==0 else ink)
 J(277,70.5,198.75,70.5);P(241,70.5,241,49,1)
 # The outer entrance frames butt behind the fronts and their 1/8″ skins.
 outer=70.5+3.5+.125
 jamb=outer+9
 J(198.75,outer,198.75,jamb,ink);J(198.75,jamb+32,198.75,outer+50.25);J(198.75,jamb,198.75,jamb+32,teal,1.15)
 P(198.75,99,171,99,3)
 J(198.75,124.25,188.5,124.25);J(188.5,124.25,126,160.25);P(157,142.25,143,122,5)
 J(126,160.25,126,174.75);J(126,206.75,126,232);J(126,174.75,126,206.75,teal,1.15);P(126,190.75,101,190.75,7)
 J(199,124.25,270,124.25,blue,3.5);J(126,214,181.75,214,blue,3.5)
 pin(A(245,124.25),A(245,142),'M1' if side<0 else 'M4',blue)
 pin(A(163,214),A(163,231),'M2' if side<0 else 'M3',blue)
 for nx,ny,xx,yy,i in [(198.75,70.5,174,48,2),(191,124.25,203,147,4),(126,160.25,115,138,6)]:
  hx,hy=pt(*A(nx,ny));rect(hx-4.75,hy-4.75,9.5,9.5,teal);P(nx,ny,xx,yy,i)
 for xn,yn,i in [(225,99,1),(153,190.75,2)]:
  txt(*pt(*A(xn,yn-3)),'E'+str(i if side<0 else 5-i),11,'b',teal,'c')
 txt(*pt(*A(226,10)),'STAGE RIGHT' if side<0 else 'STAGE LEFT',11,'b',muted,'c')
txt(cx,cy-20,'DOWNSTAGE EDGE    /    AUDIENCE',10.5,'b',muted,'c')
for x,t,col in [(39,'Wall face',ink),(171,'Corner or return',teal),(338,'Masking wall',blue)]:
 L(x,222,x+23,222,col,4);txt(x+31,218,t,10.5,'r',muted)
txt(785,218,'E = entrance     •     M = mask',10.5,'r',muted,'r')
L(800,202,800,662)
title(820,652,'Floor reference points')
para(820,628,356,'Measure out from the centreline and upstage from the downstage edge on sheet 3. Use the same offsets on both sides.',11.3,15.5)
for i,r in enumerate([('Reference','Out','Upstage'),('Outer end, W1 / W15','277','70½'),('Front turn, W2 / W14','198¾','70½'),('Start of angle, W4 / W12','188½','124¼'),('Inner turn, W6 / W10','126','160¼'),('Platform nose at CL','0','117¾')]):
 row(820,548-29*i,(188,78,102),r,i==0)
title(820,368,'Entrance & mask pairs')
for i,r in enumerate([('Entrance','Opening','Mask','Mask size'),('E1  ·  SR','W3','M1','71 × 96'),('E2  ·  SR','W7','M2','55¾ × 96'),('E3  ·  SL','W9','M3','55¾ × 96'),('E4  ·  SL','W13','M4','71 × 96')]):
 row(820,326-29*i,(94,86,69,119),r,i==0)
note(36,70,559,105,'Use the reference points to locate the scenic faces.','The outer ends are 554″ apart. W3 and W13 move ⅛″ upstage to butt against W1 and W15. Their near ends sit 74⅛″ from the downstage edge. The plan key omits mouldings, lighting and the theatre shell.')
note(612,70,576,105,'Check the paired walls before making duplicate cuts.','Some paired dimensions differ by ¼″ on sheets 6 and 8. W02 preserves the written sizes. See W04 for discrepancies and W09 for the proposed fit of W5 and W11. Template against the actual pillars before making any cuts.',True)
c.showPage()
start(2,'Side walls & door openings','Read from the playing area. Widths below each face are the designer’s elevations. Teal lines inside W5 and W11 show the proposed fit. See W09.','Bare elevations on sheets 6 & 8')
def elev(x,y,n,desc,w,h,left=None,entry=None,flag=False):
 s=1.34
 cx=x+129; X=cx-w*s/2; Y=y+h*s
 txt(x,y+220,'W'+str(n),15,'b',teal)
 txt(x+41,y+220,desc,11,'b',ink)
 if flag: txt(x+262,y+220,'CHECK',9.75,'b',orange,'r')
 rect(X,y,w*s,h*s,pale,ink,1.2)
 dimh(X,X+w*s,y-44 if left else y-24,y-2,num(w)+(' *' if n==9 else ''),orange if flag else teal,11)
 dimv(X+w*s+27,y,Y,X+w*s+2,num(h),teal,11)
 if left is not None:
  xx=X+left*s
  arch(xx,y,32*s,84.25*s,8.5*s)
  txt(xx+16*s,y+55,entry,11.5,'b',muted,'c')
  dimv(X-22,y,y+84.25*s,xx+16*s,'84¼″')
  for a,b in [(0,left),(left,left+32),(left+32,w)]:
   if (b-a)*s<20:
    dimh(X+a*s,X+b*s,y-21,y-1.5,'',teal,9.7)
    aa=-1 if a==0 else 1
    nn=X+(a if a==0 else b)*s
    L(nn,y-21,nn+aa*23,y-21,teal,.7)
    txt(nn+aa*13.5,y-17,num(b-a),9.7,'b',teal,'c')
   else:dimh(X+a*s,X+b*s,y-21,y-1.5,num(b-a),teal,9.4)
 elif n in (5,11):
  # Preserve the source elevation. Show the shorter trial wall inside it.
  trial=64.125*s
  outer=X if n==5 else X+w*s
  inner=outer+(trial if n==5 else -trial)
  rect(inner if n==5 else X+1,y+1,(w-64.125)*s-1,h*s-2,amber)
  L(inner,y,inner,Y,teal,1.2,[2,2])
  dimh(min(inner,outer),max(inner,outer),y+45,y+30,'64⅛″ trial',teal,10.8)
  txt(cx,y+99,'Template first',10.2,'b',orange,'c')
  txt(cx,y+83,'See W09',10.2,'b',orange,'c')
 else:
  txt(cx,y+68,'Solid',10.5,'r',muted,'c')
for j,(x,y) in enumerate([(36,426),(329,426),(622,426),(915,426),(36,132),(329,132),(622,132),(915,132)]):
 d=[(1,'SR front',78.5,132),(3,'SR outer entrance',50.25,132,9,'E1'),(5,'SR angle',69.25,132,None,None,True),(7,'SR inner entrance',73.5,153,14.5,'E2',True),(15,'SL front',78.5,132),(13,'SL outer entrance',50.25,132,9.25,'E4'),(11,'SL angle',69,132,None,None,True),(9,'SL inner entrance',73.25,153,27,'E3',True)][j]
 elev(x,y,*d)
for x in (314,607,900):L(x,89,x,661)

txt(36,64,'* W9 width is the sum of the three labels. Template W5 and W11 against both pillars before any cuts. All four entrance crowns are 84¼″ above the floor. Confirm the spring height and arch layout on G03.',10.4,'b',orange)
c.showPage()
start(3,'Upstage wall & backstage masking','The recess and the actor access are separate features. The dimensioned 96¼″ × 93″ opening belongs to the front of W8.','Bare elevations on sheets 6 & 8')
title(36,650,'W8   /   Funerary alcove')
txt(710,650,'AUDIENCE VIEW',10,'b',muted,'r')
x=105;y=244;s=2.15
def wx(v):return x+v*s
def wy(v):return y+v*s
rect(x,y,252*s,153*s,pale,ink,1.4)
dimh(x,wx(252),wy(153)+24,wy(153)+2,'252″   /   21′–0″')
dimv(wx(252)+48,y,wy(153),wx(252)+2,'153″')
for a,b in [(0,78.5),(78.5,174.75),(174.75,252)]:dimh(wx(a),wx(b),y-30,y-2,num(b-a),teal,11.5)
rect(wx(78.5),y,96.25*s,93*s,white,ink,1.1)
L(wx(78.5)+.6,y,wx(174.75)-.6,y,white,1.7)
txt(wx(126.625),wy(67),'Front recess',13,'b',ink,'c')
txt(wx(126.625),wy(57),'96¼″ × 93″',11.5,'b',teal,'c')
dimv(wx(164),y,wy(93),wx(174.75),'93″')
for v in (50,190.25):
 arch(wx(v),wy(38.75),13*s,46.25*s,6.5*s)
 L(wx(v),wy(38.75),wx(v+13),wy(38.75),ink,1.1)
dimh(wx(50),wx(63),wy(26),wy(38.75)-1,'13″')
dimh(wx(63),wx(78.5),wy(13),wy(38.75)-1,'15½″')
dimv(x-22,y,wy(38.75),wx(50)-1,'38¾″')
dimv(x-22,wy(38.75),wy(85),wx(50)-1,'46¼″')
# Locate both niche centres from the left edge of the W8 face.
for v,dy in [(56.5,117),(196.75,137)]:
 cx=wx(v);cy=wy(78.5)
 dimh(x,cx,wy(dy),cy,num(v)+' to centre',teal,10.7)
 L(cx-5,cy,cx+5,cy,orange,1.2);L(cx,cy-5,cx,cy+5,orange,1.2)
 sign=-1 if v<100 else 1
 dx=6.5*s/sqrt(2)
 tipx=cx+sign*dx;tipy=cy+dx
 u=cx+sign*36
 L(cx,cy,u,cy+36,orange,1,[1.3,2])
 L(tipx,tipy,tipx-sign*5,tipy-2,orange,1)
 L(tipx,tipy,tipx-sign*2,tipy-5,orange,1)
 L(u,cy+36,u+sign*62,cy+36,orange,.85)
 txt(u+sign*31,cy+41,'6½″ radius',10.2,'b',orange,'c')
dimv(wx(233),y,wy(78.5),wx(196.75),'78½″ to centre')
txt(wx(196.75),wy(27),'Verify offset',9.8,'b',orange,'c')
c.setDash([4,3]);rect(wx(108.625),y,36*s,36*s,amber,orange,1.2);c.setDash([])
txt(wx(126.625),wy(20),'ACCESS',10,'b',orange,'c')
txt(wx(126.625),wy(13),'HOLD',10,'b',orange,'c')
L(733,197,733,660)
title(753,650,'M1–M4   /   Masking elevations')
txt(753,626,'Each mask is 96″ high. The bottom of the chair rail is at 40½″.',11,'r',muted)
for i,(cx,by) in enumerate([(851,455),(1071,455),(851,253),(1071,253)]):
 a=[71,55.75,55.75,71][i];m=1.30;xx=cx-a*m/2
 rect(xx,by,a*m,96*m,lightblue,ink,1)
 rect(xx,by+40.5*m,a*m,2.5*m,white,blue,.8)
 dimh(xx,xx+a*m,by-22,by-2,num(a),blue)
 dimv(xx+a*m+20,by,by+96*m,xx+a*m+2,'96″',blue)
 dimv(xx-17,by,by+40.5*m,xx-1,'40½″',blue,9.5)
 txt(cx,by+96*m+9,'M'+str(i+1)+'   /   E'+str(i+1),11,'b',ink,'c')
txt(753,194,'Confirm trim stops at the masking returns on sheet 8.',10.6,'r',muted)
note(36,65,351,109,'Leave the inset tops open for lighting.','The left niche starts 50″ from the left edge. Its top is at 85″. The right niche repeats the shape here, using the same 15½″ gap at the recess. Confirm that offset.')
note(398,65,343,109,'Check the recess centreline.','78½″ + 96¼″ + 77¼″ = 252″. The opening centre is 126⅝″ from the left, or ⅝″ toward stage left from the wall centre. Check the portal trim against that offset.',True)
note(752,65,436,109,'Hold the concealed actor opening.','Sheet 6 gives no opening size and flags balcony sightlines. The dashed shape is indicative. Confirm clear passage into the casket, an unobstructed exit and access for assistance with the performer and theatre team before cutting.',True)
c.showPage()
start(4,'Returns, trim & checks before cutting','Use sheets 6 and 8 for the bare walls, sheets 5 and 7 for trim placement and sheet 9 for profile shapes. The sketches below show handedness.','Source sheets 1, 5–10')
title(36,649,'Corner pieces')
txt(649,650,'TOP VIEWS    /    ROOM BELOW',10,'b',muted,'r')
def shape(x,y,pts,m,mirror):
 p=c.beginPath()
 for i,(dx,dy) in enumerate(pts):
  (p.lineTo if i else p.moveTo)(x+(-1 if mirror else 1)*dx*m,y+dy*m)
 p.close(); c.setStrokeColor(HexColor(ink));c.setFillColor(HexColor(pale));c.setLineWidth(1.2);c.drawPath(p,fill=1,stroke=1)
for j,(a,b,h,desc,body) in enumerate([(2,14,132,'Front return','The bare corner is 8 × 8. Check the corner overlap, edge thickness and trim mitres at each end.'),(4,12,132,'Angled transition','Keep the front and setback square. Confirm the rear width and template the joint with W5 or W11. See W09.'),(6,10,153,'Inner column','Keep the 8″ × 8″ return square. The top projects 21″ above the 132″ flat. W09 shows the separate triangular blocks.')]):
 y=535-j*112
 for k,n in enumerate((a,b)):
  cx=94+k*107
  txt(cx,y+72,'W'+str(n),11,'b',teal,'c')
  if j in (0,2):shape(cx,y+14,[(-4,0),(4,0),(4,8),(2,8),(2,2),(-4,2)],6,k)
  if j==1:
   shape(cx,y+18,[(-6.75,2),(2.5+.25*k,2),(2.5+.25*k,3.5),(-6.75,3.5)],6,k)
   shape(cx,y+18,[(-1.25,0),(6.75,0),(6.75,2),(-1.25,2)],6,k)
  txt(cx,y-1,str(h)+' high',10.5,'b',muted,'c')
 txt(264,y+58,desc,12,'b')
 para(264,y+38,375,body,11,15)
 L(36,y-15,650,y-15)
title(36,269,'Profile envelopes')
txt(650,268,'HEIGHT × PROJECTION   /   SHEET 9',9.75,'b',muted,'r')
for i,r in enumerate([('Crown / column','9¾ × 2½','Baseboard','5½ × ¾'),('Column base','9 × 1¼','Chair rail','2½ × ¾'),('Portal mantle','8 × 4','Wall panel','1¾ × ½')]):
 row(36,220-29*i,(168,135,164,147),r,False)
note(36,65,614,81,'Trim heights share the same floor reference.','The panel frames typically run from 10½ to 35½. The underside of the chair rail is at 40½. Check the angled wall end details on sheets 5 and 7 before repeating the trim.')
L(669,66,669,661)
title(688,649,'Items for the designer and technical director')
items=[
('W4 / W12   •   Corner block','The rear block measures 9¼ on sheet 6 and 9½ on sheet 8. Sheets 5 and 7 both call out 9¼. Agree on one return detail or mark the two sides separately.'),
('W5 / W11   •   Angled faces','The elevations say 69¼″ and 69″. Both trim chains total 68¾″. W09 proposes 64⅛″ square-ended frames with four blocks at each end. Template against the actual pillars before any cuts.'),
('W7 / W9   •   Inner entrances','W7 totals 14½ + 32 + 27 = 73½. W9 totals 27 + 32 + 14¼ = 73¼. Resolve the ¼ difference at the short jamb. Confirm the spring height and curve of all four entrance arches.'),
('W15   •   Panel frames','Sheet 7 shows two frames but labels three 16 in positions. Sheets 1 and 10 show chairs in front. Confirm whether to omit the third frame at the chair stack.'),
('W8   •   Hidden actor route','Check the W8 recess offset and the rear access against the platform height, casket interior and balcony view. Sheet 6 shows 8½ behind the flat to the inner face of the backing. This depth leaves the passage dimensions unresolved.'),
('Tall walls   •   Available lengths','At 153 in the highest walls exceed the 144 in stock by 9 in. Confirm the framing, joints, bracing, anchorage and electrical clearances separately. The sketches show finished geometry only.')]
for i,(label,body) in enumerate(items):
 y=616-i*93
 rect(688,y-4,21,17,amber);txt(698.5,y,str(i+1),10.5,'b',orange,'c')
 txt(720,y,label,12,'b',ink)
 z=para(720,y-19,465,body,11.25,15.5)
 if z<y-86:print('long',label)
 if i<5:L(688,y-70,1188,y-70)
c.showPage()
c.save()

