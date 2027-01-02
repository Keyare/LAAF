"""C01–04. Symbols describe work areas, never rated fixings or screw quantities."""
from pathlib import Path
import json,math,os
from collections import Counter
from fractions import Fraction
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor as hx
from reportlab.pdfgen import canvas
from reportlab.lib.utils import simpleSplit
os.chdir(Path(__file__).resolve().parent)
def read(name):return json.loads(Path(name+'.json').read_text(encoding='utf8'))
bk,zones,frame,sticks=map(read,['backing','connections','platform','sticks'])
assert len(set(q['id'] for q in bk))==len(bk)==138
assert Counter(z['kind'] for z in zones)==dict(floor=40,post=24,free=12,tie=72,head=2,base=10,brace=8)
for k,f in [('r','segoeui'),('b','segoeuib')]:fm.registerFont(TTFont(k,'C:/Windows/Fonts/'+f+'.ttf'))
c=canvas.Canvas('connections.pdf',pagesize=(1224,792),invariant=True)
c.setTitle('Study 15 • Connections and removable backing')
ink,teal,blue,gray,pale,hot,rust,amber,plum='#172d41','#006d6a','#196a98','#4b6273','#eaf3f4','#fff2df','#973b27','#b75c16','#754d92'
white='#ffffff'
def box(x,y,w,h,col):
 c.setFillColor(hx(col));c.rect(x,y,w,h,stroke=0,fill=1)
def dot(x,y,r,col):
 c.setFillColor(hx(col));c.circle(x,y,r,stroke=0,fill=1)
def txt(x,y,s,size=12,col=ink,b=0,align=0,mw=None):
 f='b' if b else 'r'
 if mw:size=min(size,mw*size/max(.01,fm.stringWidth(s,f,size)))
 assert size>=8,s
 c.setFont(f,size);c.setFillColor(hx(col));[c.drawString,c.drawCentredString,c.drawRightString][align](x,y,str(s))
def ln(x,y,u,v,col=gray,w=1):
 c.setLineWidth(w);c.setStrokeColor(hx(col));c.line(x,y,u,v)
def dim(n):
 f=Fraction(round(abs(n)*16),16);i=int(f)
 return ('−' if n<0 else '')+((str(i)+' ' if i else '')+str(f-i) if f!=i else str(i))+'″'
def page(no,title,sub):
 txt(40,753,'THEATRE NORTHWEST    /    LIARS AT A FUNERAL                                      STUDY 15    /    DRAFT',11,teal,1)
 txt(1184,753,no,15,teal,1,2);ln(40,741,1184,741,teal,1.4)
 txt(40,698,title,26,ink,1);txt(40,672,sub,13,gray)
 box(946,690,238,29,hot);txt(1065,700,'HOLD CUTS    /    FOR REVIEW',11,rust,1,1)
 ln(40,49,1184,49);txt(40,26,'Study only    /    Confirm the actual floor, fastening details, installed loads and temporary support before use.',11,gray)
 txt(1184,26,'INCHES    /    DO NOT SCALE     •     '+no,10,teal,1,2)
def note(x,y,w,h,title,body,hold=False):
 box(x,y,w,h,hot if hold else pale);txt(x+14,y+h-23,title,13,rust if hold else teal,1)
 lines=simpleSplit(body,'r',12,w-28);assert 45+16*(len(lines)-1)<h-3,(title,lines)
 for i,line in enumerate(lines):txt(x+14,y+h-44-16*i,line,12)
def legend(x,y,col,t):dot(x,y+4,4,col);txt(x+12,y,t,11,ink,1)
page('C01','Floor connections and brace space','Plan looking down. W8 is upstage. Match the symbols to Connections in the walkthrough. One marker identifies an area to inspect.')
def plan(x,d):return 612+x*1.94,545-d*1.94
def line(a,b,col,w):ln(*plan(*a),*plan(*b),col,w)
def group(k):return [p for p in zones if p['kind']==k]
flat={'W1':(-277.375,161.6875,0),'W3':(-198.75,158.0625,90),'W5':(-131.75-64.125*math.cos(math.pi/6),107.8125,30),'W7':(-126,72.3125,90),'W8':(-126,0,0),'W9':(126,-.125,-90),'W11':(131.75,75.75,-30),'W13':(198.75,107.8125,-90),'W15':(198.875,161.6875,0),'M1':(-269.75,107.9375,0),'M4':(198.75,107.9375,0),'M2':(-185.375,14.8875,0),'M3':(129.625,14.8875,0)}
def local(k,u,d=0):
 x,z,a=flat[k];a=math.radians(a);return (x+u*math.cos(a)-d*math.sin(a),z-u*math.sin(a)-d*math.cos(a))
for a,b in zip(frame['outline'],frame['outline'][1:]+frame['outline'][:1]):line(a,b,gray,1.4)
for k,t,l,x,y,u,v in sticks:
 if k in flat and t=='rail' and y==0:line(local(k,x,1.875),local(k,u,1.875),ink,7)
for z in group('brace'):
 x,d=z['x'],z['d'];line((x,d),(x,d+30),rust,2);dot(*plan(x,d),4,rust)
for z in group('floor')+group('post')+group('free'):
 x,y=plan(z['x'],z['d']);dot(x,y,4.3,white);dot(x,y,3.1,dict(floor=teal,post=blue,free=amber)[z['kind']])
for k,x,d in [('W1',-241,175),('W2',-202,173),('W3',-185,136),('W4',-198,99),('W5',-166,80),('W6',-140,63),('W7',-114,36),('W8',0,-14),('M1',-227,119),('M2',-154,27)]:
 for sign in ([1] if k=='W8' else [1,-1]):
  name=k if sign==1 else k[0]+str((16 if k[0]=='W' else 5)-int(k[1:]))
  txt(*plan(x*sign,d),name,11,ink,1,1)
legend(54,628,teal,'40 bottom rail areas incl. 12 pillar rails');legend(391,628,blue,'24 posts with side contact');legend(637,628,amber,'12 without side contact');legend(920,628,rust,'8 brace space studies')
txt(612,287,'AUDIENCE',11,gray,1,1)
note(40,64,365,115,'01    Before standing walls','Confirm stage layers, services, fixing zones and screw penetration. Mark both sides of each opening and mask. Keep audience and backstage paths clear. Review first and last unit restraint.')
note(420,64,368,115,'02    Before the fascia','Use screws at the flats. Check floor and upper restraint at each post. Orange marks D02–03, E02–06 and E08–12. Verify driver and removal access. See P06 for positions.')
note(803,64,381,115,'03    Brace study only','Red lines reserve 30″ of space behind selected frames. Determine actual locations, sweep, fixings and loads with the venue and reviewer. Do not infer a brace design or screw count.',True)
c.showPage()
page('C02','Timber first, skins last','Review the bare joints and tool paths before enclosing them. Geometry shows contact only. Screws join the timber. Pneumatic staples attach the skins.')
txt(45,622,'W8    /    FRONT FRAME AND REAR ACCESS TARGETS',14,teal,1)
X=lambda x:65+(x+3.625)*2.74
Y=lambda y:157+y*2.74
for k,t,l,x,y,u,v in sticks:
 if k=='W8':box(X(x),Y(y),(u-x)*2.74,(v-y)*2.74,gray if t!='backer' else amber)
for p in bk:
 if p['wall']=='W8' and p['role']!='rear':box(X(p['x']),Y(p['y']),p['w']*2.74,p['h']*2.74,teal)
for z in group('base')+group('head'):
 x,y=X(z['x']+126),Y(z['y']);dot(x,y,6,white);dot(x,y,4,rust if z['kind']=='head' else plum)
for a,b in [(-3.625,44.375),(44.375,78.5),(78.5,174.75),(174.75,207.625),(207.625,255.625)]:txt(X((a+b)/2),592,dim(b-a),12,ink,1,1)
txt(X(126.5),Y(75),'W8 recess omitted for clarity',12,gray,1,1)
txt(X(126.5),Y(67),'Access unchanged and on hold',12,rust,1,1)
legend(64,119,plum,'Ten trial surround lands');legend(279,119,rust,'Head ends at 93″ • hold');legend(492,119,teal,'BK edge and relief backing')
txt(64,81,'Confirm the two neighbouring 36″ stile joints near the right end before standing W8. See W08 and F02.',11,gray)
for i,(h,s) in enumerate([
 ('01   Stand and restrain','Stabilize the first unit independently. Keep restraint during transfer, splitting and strike. Verify lifting and handling room for the 153″ units.'),
 ('02   Join bare frames','Run W8 behind W7 and W9. Check all six pillar corners and 16 wedges. Trial the driver at the 48″ rows before closing returns. Check mask ties at 24″, 48″ and 72″.'),
 ('03   Support the head','The 96¼″ × 60″ centre frame needs defined support at both ends and temporary lifting support. Confirm bearing, lateral restraint and overhead retention. No fixings sized.'),
 ('04   Fit and inspect','Fit columns to bare timber. Check the ten rear targets on W10. Resolve shelf and lamp loads. Mock up the removable mantel, then scribe backing and trim to the actual deck.'),
 ('05   Close and strike','Check joints before skinning. Keep removal paths accessible. Disconnect electrics and remove loose props, wraps and crossing trim before separating units under restraint.')]):
 note(805,536-i*117,379,108,h,s,i==2)
c.showPage()
page('C03','Removable skin backing    /    138 pieces','Each BK number identifies one piece in the walkthrough. Use Hold I in Frames. Nothing here changes the ten reusable flat frames.')
for j,(m,origin) in enumerate([('W7',70),('W8',325)]):
 scale=3.12;tx=lambda x:origin+scale*x;ty=lambda y:123+scale*y
 for k,t,l,x,y,u,v in sticks:
  if k==m:box(tx(x),ty(y),max(2,(u-x)*scale),(v-y)*scale,'#93a7b2')
 for p in bk:
  if p['wall']==m and p['role']!='rear':box(tx(p['x']),ty(p['y']),p['w']*scale,p['h']*scale,teal if p['role']!='mantel' else amber)
 txt(origin,622,m+'   /   FRONT',13,ink,1)
 if m=='W7':
  txt(tx(27),ty(63),'32″ rough',11,ink,1,1);txt(tx(27),ty(54),'31¾″ lined',11,rust,1,1)
 else:
  for x in (50,190.25):
   for p in bk:
    if p['wall']==m and p['role']=='rear' and abs(p['x']-x-6.5)<9:box(tx(p['x']),ty(p['y']),p['w']*scale,p['h']*scale,plum)
  for p in bk:
   if p['role']=='mantel':txt(tx(p['x']+p['w']/2),ty(113),dim(p['length']),10,rust,1,1)
  txt(tx(126),ty(70),'Mantel cut edge at 109″',12,rust,1,1)
  txt(tx(126),ty(59),'12′ stock • full 1×4 at the three rails',11,gray,0,1)
  txt(tx(126),ty(46),'Rear cleats shown separately in the model',10,plum,1,1)
legend(45,83,teal,'Trimmed edges, centre arch blanks and W8 cutouts');legend(463,83,amber,'Mantel row at 109″');legend(660,83,plum,'Rear niche cleats');legend(858,83,'#93a7b2','Existing frame')
c.showPage()
page('C04','Backing cut list    /    ten additional 1×4s','Start with ten 12′ boards. Count the ⅛″ kerf at every crosscut. Confirm dressed dimensions, available length, rip kerf and edge quality.')
full=[q for q in bk if q['role']=='mantel']
assert [q['length'] for q in full]==[23,47.25,23]
tail=144-sum(q['length']+.125 for q in full)
runs=[(tail,[]),(tail,[])]+[(144,[]) for _ in range(18)]
for p in sorted((q for q in bk if q not in full),key=lambda p:(p['length']==31.875,-p['length'])):
 assert abs(p['t']-1.5)<.0001 and min(p['w'],p['h'])==.75
 for n,b in runs:
  if sum(x['length']+.125 for x in b)+p['length']+.125<=n-1:
   b.append(p);break
 else:raise ValueError(p)
def names(row):return '   '.join('%03d'%int(v['id'][2:]) for v in row)
txt(40,627,'01   Crosscut '+names(full)+' at 23″, 47¼″ and 23″. Rip the 50⅜″ tail and boards 02–10 into two 1½″ strips each.',14,teal,1)
for j,(n,row) in enumerate(runs):
 x=40+(j//10)*580;y=565-(j%10)*24
 if j%10==0:
  box(x,y+20,559,24,ink)
  for pos,t in [(9,'STRIP'),(65,'BK IDs IN CUT ORDER'),(480,'TAIL')]:txt(x+pos,y+28,t,10,white,1)
 if j%2==0:box(x,y-8,559,23,pale)
 txt(x+9,y,str(j//2+1).zfill(2)+'AB'[j%2],11,teal,1)
 txt(x+65,y,names(row),11,ink,1,mw=401);txt(x+480,y,dim(n-sum(v['length']+.125 for v in row)),11,ink)
txt(40,308,'LENGTH LOOKUP    /    ¾″ × 1½″ RIPS ONLY     •     MATCH ID TO THE WALKTHROUGH BEFORE INSTALLATION',12,teal,1)
groups={}
for q in bk:
 if q not in full:groups.setdefault(q['length'],[]).append(q)
def ranges(row):
 ids=sorted(int(v['id'][2:]) for v in row);a=b=ids[0];r=[]
 for i in ids[1:]+[999]:
  if i!=b+1:r.append('%03d'%a+('–%03d'%b if b>a else ''));a=i
  b=i
 return ', '.join(r)
for j,(size,row) in enumerate(sorted(groups.items())):
 x=40+(j//8)*580;y=278-(j%8)*27
 if j%2==0:box(x,y-8,559,24,pale)
 txt(x+7,y,dim(size),11,teal,1);txt(x+71,y,'× '+str(len(row)),10,ink,1);tokens=ranges(row).split(', '); n=len(tokens)
 parts=[tokens] if n<=14 else [tokens[:n//2],tokens[n//2:]]
 for i,items in enumerate(parts):txt(x+110,y+5*(len(parts)-1)-i*10,', '.join(items),9.4 if len(parts)==2 else 11,ink,mw=441)
c.showPage();c.save()
