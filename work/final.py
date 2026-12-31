from pathlib import Path
import os,json,collections
os.chdir(Path(__file__).parent)
exec(Path('dispo.py').read_text(encoding='utf8').split('def head(')[0].replace("'deck.pdf'","'intro.pdf'"))
from pypdf import PdfReader,PdfWriter
fm.registerFont(TTFont('title','C:/Windows/Fonts/georgia.ttf'))
# Coordinates are in inches from the lower left of each frame. The model
# provides one record per piece, including the horizontal skin supports.
parts = json.loads(Path('sticks.json').read_text(encoding='utf8'))
skins = json.loads(Path('skins.json').read_text(encoding='utf8'))
flats = ['W1','W3','W5','W7','W8','W9','W11','W13','W15']
masks = ['M1','M2','M3','M4']
pillars = ['W2','W4','W6','W10','W12','W14']
returns = [p+suffix for p in pillars for suffix in 'FS']
by_face = collections.defaultdict(list)
for part in parts:
    key,kind,length,x0,y0,x1,y1=part
    assert length>0 and x1>x0 and y1>y0,part
    by_face[key].append(part)
assert set(by_face)==set(flats+masks+returns), 'Regenerate sticks.json from the current model.'
assert all(any(p[1]=='toggle' for p in a) for a in by_face.values()), 'Missing toggle group'
stock=144
kerf=Fraction(1,8)
def length_num(v):
    z=Fraction(v).limit_denominator(1024)
    assert abs(float(z)-float(v))<1e-7,(v,z)
    return z

def fmt(x):
    x=length_num(x)
    return str(x.numerator) if x.denominator==1 else (str(int(x))+' ' if x>=1 else '')+str(x%1)

def pack(keys):
    # First fit, longest first. Keep exact fractions including the saw loss.
    bins=[]
    remnants=[]
    lengths=[length_num(i[2]) for key in keys for i in by_face[key]]
    for L in sorted(lengths,reverse=True):
        assert L+kerf<=stock, f'{L} in. part exceeds usable 12 ft stock'
        idx=next((i for i,left in enumerate(remnants) if L+kerf<=left),len(bins))
        if idx==len(bins):
            bins.append([])
            remnants.append(Fraction(stock))
        bins[idx].append(L)
        remnants[idx]-=L+kerf
    assert min(remnants)>=0
    assert collections.Counter(v for r in bins for v in r)==collections.Counter(lengths)
    assert sum(lengths)+sum(remnants)+len(lengths)*kerf==stock*len(bins)
    return bins

boards=pack(flats+masks)
strips=pack(returns)
rip_boards=(len(strips)+1)//2
board_count=len(boards)+rip_boards
toggle_count=sum(p[1]=='toggle' for p in parts)
skin_count=len({piece['sheet'] for piece in skins})
assert Fraction(7,2)>=2*(Fraction(3,2)+kerf)
print(f'{len(parts)} frame pieces including {toggle_count} toggles on {len(boards)} full boards + {rip_boards} boards for {len(strips)} strips.')

def pieces_text(values,always_count):
    out=[]
    for L,n in sorted(collections.Counter(values).items(),reverse=True):
        out.append((f'{n} × ' if always_count or n>1 else '')+fmt(L))
    return out or ['–']

def wrap_cells(tokens,width,size,sep):
    lines=[]
    for token in tokens:
        assert fm.stringWidth(token,'r',size)<=width,token
        if lines and fm.stringWidth(lines[-1]+sep+token,'r',size)<=width:
            lines[-1]+=sep+token
        else:
            lines.append(token)
    return lines

def pages_of(rows,available):
    pages=[]
    used=0
    for row in rows:
        height=row[-1]
        assert height<=available,'A single cut row exceeds available page height'
        if not pages or used+height>available:
            pages.append([])
            used=0
        pages[-1].append(row)
        used+=height
    return pages

# One set of cut sheets per stock type. Never treat the narrow rips as boards.
runs=[]
for code,keys,bins in [('A',flats+masks,boards),('B',returns,strips)]:
    cut_rows=[]
    for key in keys:
        items=by_face[key]
        cols=[]
        for kind,width in [('rail',211),('upright',267),('toggle',440)]:
            lengths=[length_num(p[2]) for p in items if (p[1] if p[1] in ('rail','toggle') else 'upright')==kind]
            cols.append(wrap_cells(pieces_text(lengths,True),width,11.8,'    /    '))
        cut_rows.append((key,cols,len(items),29+15*(max(map(len,cols))-1)))
    cut_pages=pages_of(cut_rows,455)
    patterns=collections.Counter(tuple(row) for row in bins)
    pattern_rows=[]
    for idx,(pieces,n) in enumerate(sorted(patterns.items(),reverse=True),1):
        left=stock-sum(pieces)-kerf*len(pieces)
        lines=wrap_cells(pieces_text(pieces,False),345,11.4,'   +   ')
        pattern_rows.append((idx,pieces,n,left,lines,30+14*(len(lines)-1)))
    pattern_columns=pages_of(pattern_rows,481)
    runs.append((code,keys,bins,cut_pages,pattern_columns))
frame_pages=3+sum(len(cuts)+(len(cols)+1)//2 for _,_,_,cuts,cols in runs)

def section_range(prefix,pages):
    return f'{prefix}01–{pages:02}' if pages>1 else prefix+'01'

sections=[('deck','P','Module layouts and curve stations'),('walls','W','Wall positions and dimensions'),('skins','S','Skin cuts and offcuts')]
section_names={name:section_range(prefix,len(PdfReader(name+'.pdf').pages))+'    '+title for name,prefix,title in sections}
frame_title=section_range('F',frame_pages)+'    Skin supports and 1×4 stock patterns'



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
box(0,724,1224,68,ink)
lab(40,748,'THEATRE NORTHWEST     /     SCENIC CARPENTRY',13,'#9ed8cb','b')
lab(1184,748,'SKIN SUPPORT STUDY      /      FOR REVIEW ONLY',12,'#ffc894','b','r')
photo('house',0,392,1224,332)
lab(40,337,'Liars at a Funeral',40,ink,'title')
lab(40,309,'Scenic design by Hans Saefkow     /     Directed by Joshua Beaudry     /     Based on the 12 sheets dated 16 December 2026',13,steel)
ln(40,284,1184,284,rule)

for x,n,title,body in [
 (40,'05','¾ in. plywood tops','Two full 4 × 8 tops, two side wings and a two-piece nose. Save the long rips for review as perimeter stock.'),
 (429,str(skin_count),'⅛ in. skins',f'{len(skins)} blanks for nine broad faces, four masks and six pillars. Confirm corner returns, arch templates and alcove lining.'),
 (817,str(board_count),'12 ft lengths of 1×4',f'{len(parts)} pieces including {toggle_count} toggles. Use {len(boards)} full-width boards and rip {rip_boards} boards for the pillars. Bracing and anchors are separate.')]:
 lab(x,231,n,32,teal,'b');lab(x+fm.stringWidth(n,'b',32)+16,234,title,16,ink,'b')
 para(x,205,349,body,12.4,steel,17)
note(40,67,736,78,'ACTOR PLATFORM   /   STRUCTURAL DESIGN OPEN','The five actors and casket could total 1,900 lb before movement or deck weight. The surface plan gives no load rating. Hold the support design and hidden entrance for venue and engineering review.',True)
lab(805,131,'FIND A DRAWING',11,teal,'b')
for i,t in enumerate(['A01–02    Platform section and actor route',*section_names.values(),frame_title]):lab(805,113-14*i,t,11,ink)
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

# Framing diagrams and cutting tables use exactly the same rectangles.
rail_col='#AE671D'
toggle_col='#185CC0'
open_col='#AA4521'
grid_col='#CDD9E2'
def member_color(kind):
    return {'toggle':toggle_col,'rail':rail_col}.get(kind,teal)

def extents(key):
    return max(a[5] for a in by_face[key]),max(a[6] for a in by_face[key])

def count_for(key):
    return sum(p[1]=='toggle' for p in by_face[key])

def frame_key(y):
    x=40
    for col,label,dx in [(teal,'Upright',129),(rail_col,'Rail',108),(toggle_col,'Toggle / skin support',217),(open_col,'Opening to template',227)]:
        box(x,y,20,4,col)
        lab(x+27,y-2,label,11,ink,'b')
        x+=dx
    lab(1184,y-2,'Dimensions in inches   /   Floor = 0   /   Confirm all finished sizes',11,steel,'b','r')

def opening(x,y,w,h,rise,k):
    # These are reference arcs only. A shop template governs the final curves.
    X,Y,W,H,R=x,y,w*k,h*k,rise*k
    if h<60:
        ln(X,Y,X+W,Y,open_col,1.1)
    ln(X,Y,X,Y+H-R,open_col,1.1)
    ln(X+W,Y,X+W,Y+H-R,open_col,1.1)
    c.saveState()
    c.setStrokeColor(hx(open_col))
    c.setLineWidth(1.1)
    c.arc(X,Y+H-2*R,X+W,Y+H,0,180)
    c.restoreState()

def elevation(key,x,y,k,scale_marks=True):
    w,h=extents(key)
    if scale_marks:
        for n in [0]+list(range(24,int(h)-3,24))+[h]:
            yy=y+n*k
            ln(x-5,yy,x+w*k+3,yy,grid_col,.6,[1.3,2])
            lab(x-8,yy-3,fmt(n),9.5,steel,'r','r')
    for _,kind,L,a,b,d,e in by_face[key]:
        box(x+a*k,y+b*k,(d-a)*k,(e-b)*k,member_color(kind))
    if key in ('W3','W7','W9','W13'):
        off={'W3':9,'W7':14.5,'W9':27,'W13':9.25}[key]
        opening(x+off*k,y,32,84.25,8.25,k)
        lab(x+(off+16)*k,y+39*k,'32',10.5,open_col,'b','c')
    if key=='W8':
        for a in (50,190.25):
            opening(x+a*k,y+38.75*k,13,46.25,6.5,k)
        for a in (78.5,174.75):
            ln(x+a*k,y,x+a*k,y+93*k,open_col,1.1)
        ln(x+78.5*k,y+93*k,x+174.75*k,y+93*k,open_col,1.1)
    return w,h

hdr('F01','Skin supports on the side flats','Read each flat from its audience face. Check the left and right jambs separately. The vertical scale marks the 24 in. support grid.')
frame_key(645)
sides=[('W1','Front wall'),('W3','Entrance 1'),('W5','Table wall'),('W7','Entrance 2'),
       ('W15','Front wall'),('W13','Entrance 4'),('W11','Chair wall'),('W9','Entrance 3')]
for i,(key,name) in enumerate(sides):
    x=40+(i%4)*289
    y=395-(i//4)*255
    w,h=extents(key)
    box(x,y+201,277,27,mist)
    lab(x+9,y+209,key,13,teal,'b')
    lab(x+54,y+209,name,11.6,ink,'b')
    lab(x+267,y+209,'SR' if i<4 else 'SL',10.7,steel,'b','r')
    k=1.18
    elevation(key,x+35,y+8,k)
    tx=x+145
    lab(tx,y+160,'FRAME   /   W × H',10,steel,'b')
    lab(tx,y+142,fmt(w)+' × '+fmt(h),12.7,ink,'b')
    lab(tx,y+108,'TOGGLES',10,toggle_col,'b')
    lab(tx,y+90,str(count_for(key)),15,toggle_col,'b')
    if name.startswith('Entrance'):
        lab(tx,y+53,'ARCH PEAK',10,steel,'b')
        lab(tx,y+35,'84¼ above floor',11.5,ink)
    else:
        lab(tx,y+53,'FRAME JOINT',10,steel,'b')
        lab(tx,y+35,'96 above floor',11.5,ink)
note(40,64,552,61,'24 IN. SUPPORT GRID','Rails carry skin edges at joints. Fit the remaining supports between uprights.',False)
note(610,64,574,61,'VERIFY THE MIRRORED PAIRS','Resolve W5 vs W11 and W7 vs W9 before trimming the ¼ in. allowances.',True)
c.showPage()

hdr('F02','W8 alcove and entrance masking','Keep the alcove, both niches and the concealed actor route clear. The masking frames are separate units behind the entrances.')
frame_key(645)
lab(40,604,'W8   /   Upstage wall',15,ink,'b')
k=1.93
x=82
y=277
elevation('W8',x,y,k)
lab(x+126.625*k,y+51*k,'96¼ × 93',14,open_col,'b','c')
lab(x+126.625*k,y+39*k,'KEEP CLEAR',10.5,open_col,'b','c')
lab(x+126.625*k,y+24*k,'Rear access   /   A02',10.7,steel,'r','c')
lab(x+126*k,y-24,f'252 × 153   /   {count_for("W8")} toggles',12,teal,'b','c')
ln(596,242,596,621,rule)
lab(624,604,'M1–M4   /   Masking flats',15,ink,'b')
for i,key in enumerate(masks):
    ax=630+(i%2)*290
    ay=442-(i//2)*172
    w,h=elevation(key,ax+31,ay,1.38)
    lab(ax+151,ay+99,key,14,teal,'b')
    lab(ax+151,ay+77,'Entrance '+key[1:],11.2,ink,'b')
    lab(ax+151,ay+52,fmt(w)+' × '+fmt(h),11.5,steel)
    lab(ax+151,ay+29,f'{count_for(key)} toggles',11.3,toggle_col,'b')
ln(40,222,1184,222,rule)
note(40,76,550,126,'W8 OPENINGS','Template both 13 in. niches at the 38¾ in. sill and 85 in. peak. The rectangular supports stop outside each opening. The 96¼ × 93 in. recess is at the front. Confirm the opening in the rear wall separately with the casket and occupied route in place.',True)
note(610,76,574,126,'MASKING AND SUPPORT LEVELS','The M numbers here identify entrance masks. The platform uses a separate set of module numbers on P01. Match the skin seams on the S sheets. Check the returns, sightlines and clear paths behind each entrance with the full assembly in place.')
c.showPage()

hdr('F03','Pillar frames and returns','F identifies the front frame. S identifies the return or setback frame. The front and side elevations are shown unfolded, with a gap for clarity.')
frame_key(645)
for i,key in enumerate(pillars):
    ax=40+i*192
    yy=267
    k=1.92
    fk,sk=key+'F',key+'S'
    fw,h=extents(fk)
    sw,sh=extents(sk)
    assert sh==h
    box(ax,592,182,29,mist)
    lab(ax+91,601,key+'   /   '+fmt(h)+' high',12.5,ink,'b','c')
    for n in [0]+list(range(24,int(h)-3,24))+[h]:
        ln(ax+37,yy+n*k,ax+160,yy+n*k,grid_col,.6,[1.3,2])
        lab(ax+31,yy+n*k-3,fmt(n),9.5,steel,'r','r')
    for cx,side,width in [(ax+70,fk,fw),(ax+132,sk,sw)]:
        elevation(side,cx-width*k/2,yy,k,False)
        lab(cx,yy-19,side,10.8,teal,'b','c')
        lab(cx,yy-35,fmt(width),10.5,ink,'r','c')
    lab(ax+92,209,f'{count_for(fk)+count_for(sk)} toggles / pair',10.6,toggle_col,'b','c')
ln(40,194,1184,194,rule)
for ax,title,body in [
    (40,'W2 / W14   •   Front corners','Use an 8 in. front skin and 7⅞ in. return. Check the overlap at the corner. The frame widths above are smaller than the skin blanks. Stock B uses 1½ in. rips.'),
    (426,'W4 / W12   •   Setbacks','The 8 in. front skin meets a 2 in. reveal and a 5½ in. setback face. Verify the 2 in. offset and the stepped corner fit before fixing either frame.'),
    (812,'W6 / W10   •   Inner pillars','Treat the 8 in. front and 7⅞ in. return as gross blanks. Template the mitre and relief at W5 / W11. Check the 21 in. upper step and edge fit before trimming.')]:
    note(ax,65,372,113,title,body,ax!=40)
c.showPage()


next_frame=4
def frame_heading(title,sub):
    global next_frame
    hdr('F'+str(next_frame).zfill(2),title,sub)
    next_frame+=1

def note_pair(is_strip):
    if is_strip:
        note(40,66,552,72,'PILLAR STOCK ONLY',f'Rip {rip_boards} of the 12 ft boards into {len(strips)} usable strips at 1½ in. wide. Allow ⅛ in. per saw pass. Check the actual board width and edge condition.')
        note(610,66,574,72,'VERIFY THE CORNERS','Check the step, reveal, mitres and fastening space against the full-size corner. The layouts omit custom fittings, braces and anchors.',True)
    else:
        note(40,66,552,72,'WALLS AND MASKS',f'These pieces use {len(boards)} full-width boards. Use stock B for the pillar frames. Both groups together need {board_count} boards before allowance for defects and waste.')
        note(610,66,574,72,'HOLD FOR REVIEW','Skin supports do not establish wall stability. Confirm custom opening details, attachments, bracing, anchorage and joints before construction.',True)

for code,keys,bins,cut_pages,pattern_columns in runs:
    strip=code=='B'
    face_name='pillars' if strip else 'walls and masks'
    stock_name='1½ in. strips' if strip else 'full-width 1×4'
    unit='strips' if strip else 'boards'
    unit_count=len(bins)
    part_count=sum(map(len,bins))
    util=float(sum(sum(row) for row in bins)/(len(bins)*stock))
    for page_no,rows in enumerate(cut_pages,1):
        frame_heading(f'{code}   /   Frame pieces for {face_name}',
            f'Stock {code} uses {stock_name} on edge. Read each entry as quantity × length in inches. The slash between groups separates different lengths.')
        y=650
        offsets=[10,89,325,617,1087]
        box(40,y-29,1144,29,ink)
        for label,dx in zip(['ID','RAILS','UPRIGHTS','TOGGLES AND OPENING SUPPORTS','PCS'],offsets):
            lab(40+dx,y-19,label,10.5,white,'b')
        y-=29
        for i,(key,cols,num,h) in enumerate(rows):
            if i%2==0:box(40,y-h,1144,h,mist)
            lab(50,y-18,key,12,teal,'b')
            for j,lines in enumerate(cols,1):
                for n,line in enumerate(lines):
                    lab(40+offsets[j],y-18-15*n,line,11.8,ink)
            lab(40+offsets[4],y-18,str(num),11.8,ink,'b')
            y-=h
        assert y>=164
        ln(40,y,1184,y,rule)
        lab(40,149,f'Stock {code} total   /   {part_count} pieces from {unit_count} {unit}   /   {sum(count_for(k) for k in keys)} toggles',11.6,teal,'b')
        lab(1184,149,f'Frame schedule   {page_no} of {len(cut_pages)}',11,steel,'b','r')
        note_pair(strip)
        c.showPage()
    for j in range(0,len(pattern_columns),2):
        frame_heading(f'{code}   /   12 ft cutting patterns for {face_name}',
            f'Each row shows cuts from one 144 in. length of {stock_name}. Repeat it for the quantity shown. Each crosscut uses ⅛ in. No end trim is allowed.')
        for col_no,column in enumerate(pattern_columns[j:j+2]):
            x=40+col_no*582
            y=650
            box(x,y-27,562,27,ink)
            for dx,label in [(10,'ID'),(58,'QTY'),(109,'CUT LENGTHS   /   INCHES'),(473,'LEFTOVER')]:
                lab(x+dx,y-18,label,10.4,white,'b')
            y-=27
            for i,(idx,pieces,n,left,lines,h) in enumerate(column):
                if i%2==0:box(x,y-h,562,h,mist)
                lab(x+10,y-16,f'{code}{idx:02}',11,teal,'b')
                lab(x+60,y-16,str(n),11.4,ink,'b')
                for t,line in enumerate(lines):
                    lab(x+109,y-16-14*t,line,11.4,ink)
                lab(x+473,y-16,fmt(left),11.4,gold,'b',maxw=85)
                # Length map in cut order. The grey tail is unassigned stock.
                x0=x+109
                scl=344/stock
                box(x0,y-h+5,344,4,'#CED9DF')
                for t,L in enumerate(pieces):
                    box(x0,y-h+5,scl*float(L),4,teal if t%2==0 else '#59A798')
                    x0+=scl*float(L+kerf)
                y-=h
            assert y>=142
            ln(x,y,x+562,y,rule)
        ln(611,144,611,649,rule)
        if j+1==len(pattern_columns):
            note(624,402,555,147,'READING THE CUT PATTERNS',
                f'QTY counts 12 ft {unit}. Multipliers apply to one stock length. A plus sign adds another cut on that same length. Green segments show the cut sequence and the grey tail shows remaining stock. Label parts by face using the stock {code} frame schedule.')
        lab(40,118,f'Stock {code}    /    {unit_count} {unit}    /    {part_count} pieces    /    {util:.1%} of length in parts',13,teal,'b')
        lab(1184,118,f'Pattern sheet   {1+j//2} of {(len(pattern_columns)+1)//2}',11,steel,'b','r')
        text=(f'Allow {rip_boards} boards for {unit_count} pillar strips. Each 3½ in. board yields two 1½ in. strips after two ⅛ in. rip cuts. '
              if strip else 'Use full-width boards here. Keep the pillar rips separate. ')
        text+=('The grey tail is unused stock. Check each pattern against actual board length and blade kerf. Reserve suitable sound offcuts for reviewed short parts.')
        para(40,94,1130,text,11.5,steel,15.4)
        c.showPage()
assert next_frame==frame_pages+1
c.save()
w=PdfWriter()
def add(file,ns,title):
    r=PdfReader(file+'.pdf')
    start=len(w.pages)
    for i in ns:
        w.add_page(r.pages[i])
    w.add_outline_item(title,start)
add('intro',range(3),'Overview, platform section and actor route')
for name,_,_ in sections:
    add(name,range(len(PdfReader(name+'.pdf').pages)),section_names[name])
add('intro',range(3,3+frame_pages),frame_title)
w.add_metadata({'/Title':'Liars at a Funeral • Scenic carpentry study','/Author':'Scenic study based on the design by Hans Saefkow for Theatre NorthWest'})
out='../outputs/Liars-Carpentry-Study.pdf'
w.write(out)
doc=PdfReader(out)
assert len(doc.pages)==3+frame_pages+sum(len(PdfReader(name+'.pdf').pages) for name,_,_ in sections)
print(len(doc.pages),'pages,',frame_pages,'framing sheets,',Path(out).stat().st_size,'bytes')


