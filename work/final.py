from pathlib import Path
import os,json,collections
os.chdir(Path(__file__).parent)
exec(Path('dispo.py').read_text(encoding='utf8').split('def head(')[0].replace("'deck.pdf'","'intro.pdf'"))
from pypdf import PdfReader,PdfWriter
fm.registerFont(TTFont('title','C:/Windows/Fonts/georgia.ttf'))
s=json.load(open('sticks.json'))
bins=[]
for L in sorted((i[2] for i in s), reverse=True):
 row=next((r for r in bins if sum(r)+L+.125*(len(r)+1)<=144),None)
 if row is None:row=[];bins.append(row)
 row.append(L)
assert len(bins)==86 and len(s)==182
assert collections.Counter(v for r in bins for v in r)==collections.Counter(i[2] for i in s)
def hdr(n,t,sub):
 lab(40,753,'LIARS AT A FUNERAL    /    THEATRE NORTHWEST',11,teal,'b')
 lab(1184,753,'SCENIC CARPENTRY      /      PLANNING STUDY      /      '+n,11,teal,'b','r')
 ln(40,742,1184,742,teal,1.6)
 lab(40,703,t,27,ink,'b')
 lab(40,678,sub,12.5,steel)
 box(940,692,244,29,hot);lab(1062,701,'FOR REVIEW   /   HOLD CUTS',11,gold,'b','c')
 ln(40,49,1184,49,rule,.75)
 lab(40,27,'Theatre NorthWest   /   Scenic design by Hans Saefkow   /   Sheets 1–12, 16 Dec 2026   /   Shop information from Brad',10,steel)
 lab(1184,27,'Planning only    •    Verify all dimensions before cutting    /    '+n,10,steel,'b','r')
def photo(file,x,y,w,h):
 c.saveState()
 p=c.beginPath();p.rect(x,y,w,h);c.clipPath(p,stroke=0)
 sc=max(w/1536,h/868)
 if file=='platform': sc=h/805; box(x,y,w,h,'#000000')
 c.drawImage(file+'.jpg',x+(w-1536*sc)/2,y+(h-868*sc)/2,1536*sc,868*sc)
 c.restoreState()
def note(x,y,w,h,t,s,flag=False):
 box(x,y,w,h,hot if flag else pale);col=gold if flag else teal;box(x,y,3,h,col);lab(x+14,y+h-23,t,12,col,'b')
 if para(x+14,y+h-43,w-28,s,12.2,ink,17)<y-7:print('NOTE OVERFLOW',t)
def tab(x,y,w,cols,head,rows,hh=27,sz=12):
 box(x,y-hh,w,hh,ink)
 for l,off in zip(head,cols):lab(x+off,y-.66*hh,l,10.5,white,'b')
 for i,row in enumerate(rows):
  yy=y-hh*(i+2)
  if not i%2:box(x,yy,w,hh,mist)
  for j,(l,off) in enumerate(zip(row,cols)):
   lab(x+off,yy+.31*hh,str(l),sz,ink if j else teal,'r' if j else 'b',maxw=(cols+[w])[j+1]-off-4)
def fmt(x):
 x=Fraction(x).limit_denominator(16)
 return (str(int(x))+' ' if x>=1 and x.denominator>1 else '')+str(x if x.denominator==1 else x%1)
box(0,724,1224,68,ink)
lab(40,748,'THEATRE NORTHWEST     /     SCENIC CARPENTRY',13,'#9ed8cb','b')
lab(1184,748,'STUDY  01      /      FOR REVIEW ONLY',12,'#ffc894','b','r')
photo('house',0,392,1224,332)
lab(40,337,'Liars at a Funeral',40,ink,'title')
lab(40,309,'Scenic design by Hans Saefkow     /     Directed by Joshua Beaudry     /     Based on the 12 sheets dated 16 December 2026',13,steel)
ln(40,284,1184,284,rule)
for x,n,title,body in [(40,'05','¾ in. plywood tops','Two full 4 × 8 tops, two side wings and a two-piece nose. Save the long rips for review as perimeter stock.'),(429,'28','⅛ in. skins','57 blanks for nine broad faces and four masks. Reuse suitable offcuts for the fascia after confirming the rise and bend.'),(817,'86','12 ft lengths of 1×4','182 pieces for the rectangular flat concept. Excludes bracing, attachment, corner returns, arch backing and niche framing.')]:
 lab(x,231,n,32,teal,'b');lab(x+63,234,title,16,ink,'b')
 para(x,205,349,body,12.4,steel,17)
note(40,67,736,78,'ACTOR PLATFORM   /   STRUCTURAL DESIGN OPEN','The five actors and casket could total 1,900 lb before movement or deck weight. The surface plan gives no load rating. Hold the support design and hidden entrance for venue and engineering review.',True)
lab(805,131,'FIND A DRAWING',11,teal,'b')
for i,t in enumerate(['A01–02    Platform section and actor route','P01–03    Module layouts and curve stations','W01–04    Wall positions and dimensions','S01–03    Skin cuts and offcuts','F01–02    Flat concept and 1×4 patterns']):lab(805,113-14*i,t,11,ink)
lab(40,26,'PRELIMINARY MATERIAL ALLOWANCES    /    17 × 11 IN.    /    DO NOT SCALE    /    EXCLUDES STRUCTURAL SUPPORTS, HARDWARE, FINISHES AND WASTE RESERVE',10,steel,'b')
c.showPage()
hdr('A01','How your 4 × 8 platforms fit','Place the long sides across the stage. Both centre tops stay whole. Align the rear edge of the first module with the face of W8.')
photo('platform',40,343,658,307)
lab(40,321,'Exploded view   /   Top panels and centre rims only. All supports remain open.',11.8,steel,'b')
lab(728,627,'Section through the outer edge',18,ink,'b')
lab(728,605,'9 in. visual assumption   /   Finish thickness excluded',11.5,gold,'b')
sx=754;sy=387;k=20
box(sx-17,sy-11,421,11,ink)
box(sx,sy+3*k,232,5.25*k,'#f3d29c',ink)
box(sx,sy+8.25*k,232,.75*k,'#a5dbcc',ink)
box(sx+232,sy,3,9*k,'#ba7259',ink)
ln(sx-6,sy+3*k,sx+232,sy+3*k,ink,1)
for y,tag in [(sy+8.625*k,'¾ in. plywood top'),(sy+5.625*k,'5¼ in. frame depth'),(sy+1.5*k,'3 in. difference*')]:
 ln(sx+238,y,sx+257,y,steel)
 lab(sx+265,y-4,tag,12,ink,'b')
lab(sx+12,sy+5.4*k,'¾ in. plywood rim',13,ink,'b')
lab(sx+12,sy+1.32*k,'Support detail pending',12,steel)
lab(sx+9,sy-30,'Stage floor',11,ink,'b')
lab(sx+136,sy-30,'⅛ in. scenic fascia shown at right',11,steel)
para(728,335,447,'* 9 − 5¼ − ¾ = 3 in. to the rim underside. A leg fixed alongside a rim can extend above it. Confirm the bearing and connection before cutting legs.',11.8,gold,16,'b')
ln(40,277,1184,277,rule)
lab(40,247,'Can the offcuts supply the two centre rims?',18,ink,'b')
para(40,223,535,'If two 96 in. side rails run full length, each 48 in. end fits between two ¾ in. rails at 46½ in. The two rectangular rims would take four 96 in. strips and four 46½ in. strips, all 5¼ in. wide.',12,steel,17)
para(40,150,535,'The wing offcuts can yield four 96 in. strips. The nose remainder can yield two more, each long enough for two ends. Check the actual widths and veneer direction. The nose rip leaves no trim margin. See P02.',12,steel,17)
note(613,78,571,172,'HOLD THE 2×4 LEG COUNT AND FRAME ORDER','The rim calculation covers only the rectangular edges. It does not size ribs, seams, legs, blocking, braces, feet or connections. The side wings and curved edge also need a support design. Confirm panel grade, actual thickness, bearing at the theatre floor and how modules join. Use the approved support layout to nest the remaining ¾ in. material and 8 ft 2×4 stock.',True)
c.showPage()
hdr('A02','The hidden casket entrance','W8 shows an opening in the wall behind the recess. The casket door is a separate opening. Check the entire route between the two.')
photo('secret',40,362,537,287);photo('seat',597,362,587,287)
lab(40,337,'Backstage   /   Orange marks the route to check.',12,teal,'b')
lab(597,337,'Seat check   /   Orange marks the exposed part of W8.',12,teal,'b')
para(40,313,535,'The W8 backing opening scales to about 36 × 36 in. If the top stays 36 in. above the stage, a 9 in. deck leaves only 27 in. vertically at the step. Confirm the actual floor on each side, threshold, casket door and sightline before framing.',12,steel,17)
para(597,313,574,'Sample only, 320 in. above stage and 188 in. from the lip at centre. Use Seat check in the model for measured positions. Test the casket shut and open. Mock up both openings. Check light leaks, movement and crew access. Keep supports and masking clear of the route.',12,steel,17)
tab(40,220,532,[12,205,383],['STATIC CASE','ARITHMETIC','SUBTOTAL'],[['Five actors at 120 lb','5 × 120 + 300','900 lb'],['Five actors at 320 lb','5 × 320 + 300','1,900 lb'],['Extra person inside*','6 × 320 + 300','2,220 lb']],27,11.5)
para(40,92,532,'* Only if a sixth person is present. The 300 lb casket is treated as separate from occupants. Include the stand, furniture and deck weight if additional.',11,steel,15)
note(597,99,587,121,'REVIEW CONCENTRATED LOADS AND MOVEMENT','Give the reviewer the actual blocking, casket contact points, possible clustering near the lip and action at the door. Check ventilation, communication, pinch hazards, inside release and assisted exit with the production team before occupied use.',True)
lab(597,79,'BC reference   /   Actsafe, Safe Buildings & Structures, inspection focus 3',10.8,teal,'b')
c.linkURL('https://actsafe.ca/wp-content/uploads/2023/09/Inspection-Focus-3-Safe-Buildings-Structures.pdf',(596,74,1140,94),relative=0)
c.showPage()

hdr('F01','Rectangular frames behind the skins','A 1×4 layout for estimating the unbraced scenic flats. Use the wall numbers from W01 and skin IDs from S01.')
def framepic(key,cx,y,scale):
 parts=[v for v in s if v[0]==key];w=max(r[5] for r in parts)
 x=cx-w*scale/2
 for wall,kind,l,a,b,d,e in parts:
  box(x+a*scale,y+b*scale,(d-a)*scale,(e-b)*scale,'#b77726' if kind=='rail' else teal)
 if key in ('W3','W7','W9','W13'):
  off={'W3':9,'W7':14.5,'W9':27,'W13':9.25}[key]
  c.saveState();c.setStrokeColor(hx(red));c.setLineWidth(1.5)
  c.arc(x+off*scale,y+(76-8.25)*scale,x+(off+32)*scale,y+84.25*scale,0,180);c.restoreState()
 if key=='W8':
  for a in (50,190.25):box(x+a*scale,y+38.75*scale,13*scale,46.25*scale,None,red,1.5)
 lab(cx,y-19,key,11,ink,'b','c')
for key,cx in zip(['W1','W3','W5','W7','W8','W9','W11','W13','W15'],[101,205,300,410,656,901,1010,1103,1161]):
 pass
ls=['W1','W3','W5','W7','W8','W9','W11','W13','W15'];marker=42
for key in ls:
 w=max(a[5] for a in s if a[0]==key)*1.22
 framepic(key,marker+w/2,435,1.22);marker+=w+21
ln(40,396,1184,396,rule)
for i,key in enumerate(['M1','M2','M3','M4']):framepic(key,101+144*i,240,1.32)
lab(40,186,'Green uprights   /   Ochre rails   /   Red opening details on hold',12.2,teal,'b')
para(40,160,536,'Read from the audience face. Each rectangular section has full-width rails with upright lengths reduced by 1½ in. in total. The horizontal join is at 96 in. where shown. Arch heads bridge over the 84¼ in. peak. Mask IDs on wall sheets are independent of the platform module numbers.',12,steel,16)
photo('framing',594,167,590,211)
note(594,66,590,90,'HOLD TALL FLATS AND ALL CONNECTIONS','The rectangular frames need a reviewed scheme for seam backing, crosspieces, openings, bracing, joints, attachments and tipping resistance. No flats are assumed freestanding.',True)
c.showPage()
hdr('F02','12 ft stock patterns for the flat concept','All lengths in inches. Each row gives the pattern for one 144 in. board and how many boards use that pattern. Verify the build method first.')
items=collections.Counter(tuple(t) for t in bins)
rows=[]
for pats,n in sorted(items.items(),key=lambda a:(-a[0][0],-a[0][1] if len(a[0])>1 else 0)):
 rows.append([n,'  +  '.join(fmt(l) for l in pats),fmt(144-sum(pats)-.125*len(pats))])
tab(40,651,524,[13,105,420],['BOARDS','PIECES FROM EACH BOARD','LEFT OVER'],rows,24,11.7)
lab(40,139,'86 boards   /   182 pieces   /   88.0% of length in parts',14,teal,'b')
para(40,113,524,'Includes 1/8 in. for every crosscut and no end trim. Thirteen boards each leave 49 3/8 in. after a single 94 1/2 in. piece. Keep those lengths labelled for approved backing or bracing details.',11.5,steel,16)
def itemsfmt(key,rail):
 arr=collections.Counter(a[2] for a in s if a[0]==key and (a[1]=='rail')==rail)
 return '   '.join(str(n)+' × '+fmt(l) for l,n in sorted(arr.items(),reverse=True))
rows=[[key,itemsfmt(key,True),itemsfmt(key,False)] for key in ls+['M1','M2','M3','M4']]
tab(592,651,592,[12,70,326],['FACE','RAILS   /   QTY × LENGTH','UPRIGHTS   /   QTY × LENGTH'],rows,26,11.1)
para(593,260,578,'The takeoff assumes ¾ × 3½ in. actual stock on edge, with ⅛ in. skin added. Check whether each drawn 3½ in. depth includes its face. W9 and W11 use sheet 8 dimensions for the estimate. Their skin blanks include an extra ¼ in. pending review.',12,steel,17)
note(592,69,592,102,'ESTIMATE ONLY   /   EXCLUDES CUSTOM DETAILS','Allow separately for W2, W4, W6, W10, W12 and W14, arch curves, niche framing, backing, the W8 access wall, stage anchorage, joints and bracing. Recalculate the patterns after detailing.',True)
c.showPage();c.save()
w=PdfWriter()
def add(file,ns,title):
 r=PdfReader(file+'.pdf');start=len(w.pages)
 for i in ns:w.add_page(r.pages[i])
 w.add_outline_item(title,start)
add('intro',[0,1,2],'Overview, platform section and actor route')
add('deck',range(3),'P01–03   Platform layout and sheet studies')
add('walls',range(4),'W01–04   Wall positions, elevations and trim')
add('skins',range(3),'S01–03   Wall skin locations and sheet cuts')
add('intro',[3,4],'F01–02   1×4 concept and stock patterns')
w.add_metadata({'/Title':'Liars at a Funeral • Scenic carpentry study','/Author':'Scenic study based on the design by Hans Saefkow for Theatre NorthWest'})
out='../outputs/Liars-Carpentry-Study.pdf'
w.write(out)
doc=PdfReader(out);assert len(doc.pages)==15;print(len(doc.pages),Path(out).stat().st_size)
for i,p in enumerate(doc.pages):
 t=p.extract_text()
 if 'existing' in t:print('existing',i,[l for l in t.splitlines() if 'existing' in l])

