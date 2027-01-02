from pathlib import Path
import os,json,collections,recess,contacts,surround,sightlines
os.chdir(Path(__file__).parent)
exec(Path('dispo.py').read_text(encoding='utf8').split('def head(')[0].replace("'deck.pdf'","'intro.pdf'"))
from pypdf import PdfReader,PdfWriter
fm.registerFont(TTFont('title','C:/Windows/Fonts/georgia.ttf'))
# Coordinates are in inches from the lower left of each frame. The model
# provides one record per piece, including the horizontal skin supports.
parts = json.loads(Path('sticks.json').read_text(encoding='utf8'))
skins = json.loads(Path('skins.json').read_text(encoding='utf8'))
standard = json.loads(Path('standards.json').read_text(encoding='utf8'))
assert (standard['width'],standard['stileThickness'],standard['depth'],
        standard['skinThickness'],standard['seamThickness'])==(48,.75,3.5,.125,1.5)
assert standard['heights']['153']['jointCentresBackView']==[108,36]
assert standard['heights']['153']['backerLength']==16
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
assert all(any(p[1]=='toggle' for p in a) for k,a in by_face.items() if k not in returns), 'Missing toggle group'
# The extra 2 in. above the crown houses the B02 spandrels. Check the
# source before publishing the member lengths or drawing raised headers.
entrance_offsets={'W3':9,'W7':13.4375,'W9':27,'W13':9.25}
niche_offsets=(50,190.25)
for key,offset in entrance_offsets.items():
    assert any(p[1]=='rail' and p[3:]==[offset,86.25,offset+32,87] for p in by_face[key]), 'Rebuild sticks.json with the B02 entrance headers'
for offset in niche_offsets:
    assert any(p[1]=='toggle' and p[3]==offset and p[5]==offset+13 and (p[4]+p[6])/2==87.375 for p in by_face['W8']), 'Rebuild sticks.json with the B02 niche caps'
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

from stock08 import stock_groups,WIDE,C_PATTERNS,seam_patterns,narrow_patterns,DEEP,D_PATTERNS,A_RECOVERY
boards,narrow_parts,wide_parts=stock_groups(parts,recess)
seam_boards=seam_patterns(parts)
seams=[p for p in parts if p[1]=='seam']
backers=[p for p in parts if p[1]=='backer']
assert all( (p[4],p[6])==(95.25,96.75) for p in seams)
assert sorted(length_num(p[2]) for p in seams if p[0] in flats)==sorted(v for r in seam_boards for v in r)
assert all(sum(r)+len(r)*kerf<=96 for r in seam_boards)
assert all(p[0] in ('W7','W8','W9','W6F','W10F','W6S','W10S') and p[2]==16 and (p[4]+p[6])/2 in (36,108) for p in backers)
deep_fronts=['W6F','W10F']
returns=[key for key in returns if key not in WIDE and key not in deep_fronts and key not in DEEP]
strips=narrow_patterns(narrow_parts)
rip_boards=(len(strips)+1)//2
board_count=len(boards)+rip_boards+len(C_PATTERNS)+len(D_PATTERNS)
toggle_count=sum(p[1]=='toggle' for p in parts)
skin_count=len({piece['sheet'] for piece in skins})
assert Fraction(7,2)>=2*(Fraction(3,2)+kerf)
print(f'{len(parts)} frame pieces including {toggle_count} toggles. A {len(boards)} full boards, B {rip_boards} ripped pairs, C {len(C_PATTERNS)}, D {len(D_PATTERNS)} plus the W06 and W11 drops.')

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
for code,keys,bins in [('A',flats+masks+deep_fronts,boards),('B',returns,strips)]:
    cut_rows=[]
    for key in keys:
        items=[p for p in by_face[key] if p[1]!='seam']
        cols=[]
        for kind,width in [('rail',190),('upright',258),('toggle',434),('backer',95)]:
            lengths=[length_num(p[2]) for p in items if (p[1] if p[1] in ('rail','toggle','backer') else 'upright')==kind]
            cols.append(wrap_cells(pieces_text(lengths,True),width,11.8,'    /    '))
        cut_rows.append((key,cols,len(items),23+15*(max(map(len,cols))-1)))
    assert sum(row[2] for row in cut_rows)==sum(map(len,bins))+(2 if code=='B' else len(A_RECOVERY))
    cut_pages=pages_of(cut_rows,455)
    patterns=collections.Counter(tuple(row) for row in bins)
    pattern_rows=[]
    for idx,(pieces,n) in enumerate(sorted(patterns.items(),reverse=True),1):
        left=stock-sum(pieces)-kerf*len(pieces)
        lines=wrap_cells(pieces_text(pieces,False),345,11.4,'   +   ')
        pattern_rows.append((idx,pieces,n,left,lines,28+14*(len(lines)-1)))
    # Keep the pattern ID and the recovery note together on a single sheet.
    for row_height in (28,27,26,25,24):
        fitted=[(*r[:-1],r[-1]-28+row_height) for r in pattern_rows]
        pattern_columns=pages_of(fitted,481)
        if len(pattern_columns)<=2: break
    runs.append((code,keys,bins,cut_pages,pattern_columns))
frame_pages=5+sum(len(cuts)+(len(cols)+1)//2 for _,_,_,cuts,cols in runs)
assert frame_pages==9, 'Check page references after changing the stock patterns'

def section_range(prefix,pages):
    return f'{prefix}01–{pages:02}' if pages>1 else prefix+'01'

sections=[
    ('deck','P01–03','Module layouts and curve stations'),
    ('platform','P04–07','Framing and leg study'),
    ('recovery','P08','2×4 cross-ribs and frame depths'),
    ('layout','G01–04','Centres and flat angles'),
    ('walls','W01–04','Wall positions and dimensions'),
    ('skins','S01–04','Skin cuts and offcuts'),
    ('bends','B01','Full-height edge legs and bent fascia'),
    ('archbacks','B02','Arch backing and bent liners'),
    ('bendstock','B03','Stock for bent surfaces'),
    ('alcoves','W05–13','W8, mantel and pillar connections')]
section_names={name:code+'    '+title for name,code,title in sections}
frame_title=section_range('F',frame_pages)+'    Flat layouts, splices and cuts'
total_pages=3+frame_pages+sum(len(PdfReader(name+'.pdf').pages) for name,_,_ in sections)
tie_note='Each 45⅜″ upper mantel rip offcut on W11 yields one 5⅝″ B rail and nine 2″ arch ties.'
print(tie_note)
def hdr(n,t,sub):
 lab(40,753,'THEATRE NORTHWEST    /    SCENERY SHOP' if n=='F09' else 'LIARS AT A FUNERAL    /    THEATRE NORTHWEST',11,teal,'b')
 lab(1184,753,'SCENIC CARPENTRY      /      PLANNING STUDY      /      '+n,11,teal,'b','r')
 ln(40,742,1184,742,teal,1.6)
 lab(40,703,t,27,ink,'b')
 lab(40,678,sub,12.5,steel)
 box(940,692,244,29,hot);lab(1062,701,'FOR REVIEW   /   HOLD CUTS',11,gold,'b','c')
 ln(40,49,1184,49,rule,.75)
 lab(40,27,'Theatre NorthWest   /   Standard flat reference   /   Shop sketch by Brad   /   Check fastening and bracing separately' if n=='F09' else 'Theatre NorthWest   /   Scenic design by Hans Saefkow   /   Sheets 1–12, 16 Dec 2026   /   Shop information from Brad',10,steel)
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
# W14, the masking support detail, is appended after these sheets.
lab(1184,748,f'SCENIC STUDY 15 DRAFT      /      {total_pages+9} PAGES      /      FOR REVIEW ONLY',12,'#ffc894','b','r')
photo('house',0,392,1224,332)
box(0,392,432,23,ink)
lab(40,400,'SCENIC REFERENCE     /     FURNITURE POSITIONS PROVISIONAL',10,white,'b')
lab(40,337,'Liars at a Funeral',40,ink,'title')
lab(40,309,'Scenic design by Hans Saefkow     /     Directed by Joshua Beaudry     /     Based on the 12 sheets dated 16 December 2026',13,steel)
ln(40,284,1184,284,rule)

recess_boards=len(recess.whole)+(len(recess.rips)+1)//2
for x,n,title,body in [
 (40,'07','¾ in. plywood sheets','Five for tops and one for framing if the P02 offcuts are usable. Allow one more for the B02 arch formers.'),
 (332,str(9+len(seam_boards)),'8 ft lengths of 2×4',f'Eight for the platform. One for the W8 door head and 16 triangular blocks on B03. Add {len(seam_boards)} for the wall seams. F07 uses drops for the 12 pillar seams.'),
 (624,str(skin_count+5+surround.data['sheets']),'⅛ in. skin sheets','1–30 and 37 for flats, masks and pillars. 31 for fascia, 32–35 for W8, liners and closures. Sheet N for the surround. Save offcuts for W13.'),
 (916,str(board_count+recess_boards+contacts.data['boards']+surround.data['boards']+10),'12 ft lengths of 1×4',f'{board_count} for flats and pillars, {recess_boards} for recesses, 8 for surround and 10 for backing. See C04.')]:
 lab(x,231,n,31,teal,'b');lab(x+fm.stringWidth(n,'b',31)+12,234,title,14,ink,'b')
 assert para(x,205,264,body,11.7,steel,15.5)>=141
note(40,67,736,78,'ACTOR PLATFORM   /   STRUCTURAL DESIGN OPEN','The five actors and casket could total 1,900 lb before movement or deck weight. The surface plan gives no load rating. Hold the support design and hidden entrance for venue and engineering review.',True)
lab(40,42,'F09 standards   /   F10 flat sizes   /   C01–04 connections and backing   /   C05–07 alternate studies.',12.4,gold,'b')
lab(805,137,'FIND A DRAWING',11,teal,'b')
for i,t in enumerate(['A01–02    Platform section and actor route','P01–08    Deck, framing and 2×4 cross-ribs',section_names['layout'],section_names['walls'],section_names['skins'],'B01–03    Bent fascia, arch liners and stock',section_names['alcoves'],frame_title]):
    lab(805,121-12*i,t,10.5,ink)
lab(40,20,'PRELIMINARY MATERIAL ALLOWANCES    /    17 × 11 IN.    /    DO NOT SCALE    /    ADDITIONAL BLOCKING, BRACING, HARDWARE, FINISHES AND WASTE ARE EXTRA',10,steel,'b')
c.showPage()
hdr('A01','Option B   /   Two 4 × 8 centre platforms','Place the long sides across the stage. Both centre tops stay whole. Align the rear edge of the first module with the face of W8.')
photo('platform',40,343,658,307)
lab(40,321,'Study 14 reference only. See P04–08 for the revised ends, paired webs and leg positions.',11.8,steel,'b')
lab(728,627,'Section through a perimeter leg',18,ink,'b')
lab(728,605,'9 in. trial rise    /    Confirm finished height and connections',11.5,gold,'b')
# Section through a floor-to-deck post.
sy=389;k=20;edge=947;back=edge-3.5*k
box(734,sy-10,440,10,ink)
box(742,sy+8.25*k,edge-742,.75*k,'#a5dbcc',ink)
box(back,sy,3.5*k,8.25*k,'#f69e5b',ink)
box(edge,sy,.125*k,9*k,'#903e23',ink,.5)
lab(753,sy+8.625*k-4,'¾ in. curved plywood top',11,ink,'b')
lab(742,sy+5.65*k,'Rimless nose',12.6,ink,'b')
lab(742,sy+4.6*k,'Post depth   /   3½ in.',11.3,steel)
ln(back+2,sy+3.75*k,edge-2,sy+3.75*k,steel,.8)
for xx in (back+2,edge-2):ln(xx-2,sy+3.75*k-4,xx+2,sy+3.75*k+4,steel,.8)
lab(742,sy-27,'Stage floor',11,ink,'b')
for yy,t,sub in [(sy+7.55*k,'⅛ in. bent fascia','Wrap over deck edge and legs.'),
                 (sy+4.5*k,'2×4 leg to deck underside','1½ in. face against the skin.'),
                 (sy+1.6*k,'8¼ in. trial height','9 in. rise less ¾ in. top.')]:
 ln(edge+2.5 if yy>sy+7*k else edge-15,yy,974,yy,steel,.85)
 lab(982,yy-4,t,12,ink,'b',maxw=198)
 lab(982,yy-20,sub,11.2,steel,maxw=198)
para(728,337,450,'The curved top sets the profile. Posts reach the underside and attach to the frame where possible. The skin wraps the narrow faces and deck edge. Use short grain on the shoulders and long grain on the nose. See B01.',11.6,ink,15.8)
ln(40,277,1184,277,rule)
lab(40,247,'Can the offcuts supply the two centre rims?',18,ink,'b')
para(40,223,535,'If two 96 in. side rails run full length, each 48 in. end fits between two ¾ in. rails at 46½ in. The two rectangular rims would take four 96 in. strips and four 46½ in. strips, all 5¼ in. wide.',12,steel,17)
para(40,150,535,'The wing offcuts can yield four 96 in. strips. The nose remainder can yield two more, each long enough for two ends. Check the actual widths and veneer direction. The nose rip leaves no trim margin. See P02.',12,steel,17)
note(613,78,571,172,'HOLD THE 2×4 LEG COUNT AND FRAME ORDER','All 36 legs run 8¼″ from floor to deck underside. The 19 teal legs fit inside frame corners. The curved top sets the finished sweep. Confirm grade, spans, concentrated loads, connections, braces, edge support and floor bearing before cutting. Check the casket footprint and concealed route. The four-sheet alternative needs its own layout.',True)
c.showPage()
hdr('A02','The hidden casket entrance','W8 shows an opening in the wall behind the recess. The casket door is a separate opening. Check the entire route between the two.')
photo('secret',40,362,537,287);photo('seat',597,362,587,287)
lab(40,337,'Backstage framing   /   Lined faces toward the audience. See W07.',12,teal,'b')
lab(597,337,'Seat check   /   Orange marks the exposed part of W8.',12,teal,'b')
para(40,313,535,'The W8 opening scales to 36″ square. H01 on W05 shows a proposed 2×4 above it for a top hinge. Check leaf weight, fixings, jambs, swing and threshold. A 9″ deck at this opening would leave only 27″ below the head. Confirm both floor levels and the separate casket door.',12,steel,17)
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
former_col='#569E92'
tie_col='#FFCE68'
grid_col='#CDD9E2'
seam_col='#933D82'
backer_col='#DD731F'
closure_col='#7e4ab0'
def member_color(kind):
    return {'toggle':toggle_col,'rail':rail_col,'seam':seam_col,'backer':backer_col,'closure':closure_col,'corner':'#009bae'}.get(kind,teal)

def extents(key):
    return max(a[5] for a in by_face[key]),max(a[6] for a in by_face[key])

def count_for(key):
    return sum(p[1]=='toggle' for p in by_face[key])

def frame_key(y,backs=True):
    x=40
    items=[(teal,'Stile',78),(rail_col,'Rail',75),(toggle_col,'Toggle',95)]
    if backs:
        items.extend([(seam_col,'2×4 at seam',121),(backer_col,'Splice backer',124),
                      (open_col,'Opening',100),(former_col,'Former',94),(tie_col,'Tie  /  B02',108)])
    else: items.append((closure_col,'Profiled post   /   W13',176))
    for col,label,dx in items:
        box(x,y,20,4,col)
        lab(x+27,y-2,label,11,ink,'b')
        x+=dx
    lab(1184,y-2,'Inches from stage floor   /   Check finished sizes',11,steel,'b','r')

def opening(x,y,w,h,rise,k):
    # The pair of formers projects as one front elevation. Gold marks
    # show the concealed ties at their actual centres and face widths.
    X,Y,W,H,R=x,y,w*k,h*k,rise*k
    top=Y+H+2*k
    arc=[(X+W*(1+math.cos(i*math.pi/80))/2,Y+H-R+R*math.sin(i*math.pi/80)) for i in range(81)]
    polygon([(X,top),(X+W,top)]+arc,former_col,None)
    for f in (.25,.5,.75):
        box(X+W*f-.375*k,top-1.5*k,.75*k,1.5*k,tie_col)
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
        x0=x+min(p[3] for p in by_face[key])*k
        for n in [0]+list(range(24,int(h),24))+[h]:
            yy=y+n*k
            ln(x0-5,yy,x+w*k+3,yy,grid_col,.6,[1.3,2])
            lab(x0-8,yy-3,fmt(n),9.5,steel,'r','r')
    for _,kind,L,a,b,d,e in by_face[key]:
        box(x+a*k,y+b*k,(d-a)*k,(e-b)*k,member_color(kind))
    if key in masks+['W1','W5','W8','W11','W15']:
        for part in by_face[key]:
            if part[1]=='rail' and part[4]==0 and part[2]==48:
                edge=part[5] if part[3]<=0 else part[3]
                ln(x+edge*k,y,x+edge*k,y+h*k,white,.44)
    for _,kind,L,a,b,d,e in by_face[key]:
        if kind=='backer':
            ln(x+(a+d)*k/2,y+b*k,x+(a+d)*k/2,y+e*k,backer_col,max(1.8,.75*k))
    if key in entrance_offsets:
        off=entrance_offsets[key]
        opening(x+off*k,y,32,84.25,8.5,k)
        lab(x+(off+16)*k,y+39*k,'32',10.5,open_col,'b','c')
    if key=='W8':
        for a in niche_offsets:
            opening(x+a*k,y+38.75*k,13,46.25,6.5,k)
        for a in (78.5,174.75):
            ln(x+a*k,y,x+a*k,y+93*k,open_col,1.1)
        ln(x+78.5*k,y+93*k,x+174.75*k,y+93*k,open_col,1.1)
    return w,h

hdr('F01','Skin supports on the side flats','One continuous top rail over each entrance. W3 and W13 use 50¼″. W7 and W9 each use 72 7/16″ in the trial fit. See W12 for pillar contacts.')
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
    lab(tx+64,y+108,'2×4 SEAMS',10,seam_col,'b')
    lab(tx+64,y+90,str(sum(p[0]==key for p in seams)),15,seam_col,'b')
    if name.startswith('Entrance'):
        lab(tx,y+53,'CROWN   /   HEADER',10,steel,'b')
        lab(tx,y+35,'84¼   /   86¼',11.5,ink)
        lab(tx,y+16,'Lined head   /   B02',10,teal,'b')
    else:
        lab(tx,y+53,'FLAT WIDTHS',10,steel,'b')
        lab(tx,y+35,' + '.join(fmt(p[2])+'″' for p in sorted(by_face[key],key=lambda p:p[3])
                               if p[1]=='rail' and p[4]==0),11.5,ink,maxw=125)
        lab(tx,y+16,'Separate frames',10,teal,'b')
note(40,64,552,61,'FOUR STANDARD 48″ × 132″ FRAMES','W1, W5, W11 and W15 each pair a standard flat with a narrower one. See F09.')
note(610,64,574,61,'VERIFY THE MIRRORED PAIRS','Template W5 and W11 at 64⅛″ per W09. Check W7 and W9 against the W8 stiles.',True)
c.showPage()

hdr('F02','W8 alcove and entrance masking','See W05–07 for the recesses, W08 for the upper panels and B02 for curved heads. Keep the casket route clear. The masks stand behind the entrances.')
frame_key(645)
lab(40,617,'W8   /   Five independent frames',15,ink,'b')
for left,right,dim in [(-3.625,44.375,'48'),(44.375,78.5,'34⅛'),(78.5,174.75,'96¼'),(174.75,207.625,'32⅞'),(207.625,255.625,'48')]:
    xa,xb=82+left*1.93,82+right*1.93
    ln(xa,585,xb,585,steel,.7)
    for end in (xa,xb):ln(end,581,end,589,steel,.85)
    lab((xa+xb)/2,591,dim,11.5,teal,'b','c')
k=1.93
x=82
y=277
elevation('W8',x,y,k)
lab(x+126.625*k,y+51*k,'96¼ × 93',14,open_col,'b','c')
lab(x+126.625*k,y+39*k,'KEEP CLEAR',10.5,open_col,'b','c')
lab(x+126.625*k,y+24*k,'Rear access   /   A02',10.7,steel,'r','c')
lab(x+126*k,y-24,f'259¼″ frame   /   252″ face   /   {count_for("W8")} toggles   /   {sum(p[0]=="W8" for p in seams)} seam rails',12,teal,'b','c')
ln(596,242,596,621,rule)
lab(624,604,'M1–M4   /   Masking flats',15,ink,'b')
for i,key in enumerate(masks):
    ax=630+(i%2)*290
    ay=442-(i//2)*172
    w,h=elevation(key,ax+31,ay,1.38)
    lab(ax+151,ay+99,key,14,teal,'b')
    lab(ax+151,ay+77,'Entrance '+key[1:],11.2,ink,'b')
    lab(ax+151,ay+52,fmt(w)+' × '+fmt(h),11.5,steel)
    lab(ax+151,ay+29,' + '.join(fmt(p[2])+'″' for p in sorted(by_face[key],key=lambda p:p[3])
                                  if p[1]=='rail' and p[4]==0),11.3,teal,'b')
    lab(ax+151,ay+9,{'M1':'Butts to W4','M4':'Butts to W12'}.get(key,f'{count_for(key)} toggles'),11.3,toggle_col,'b')
ln(40,222,1184,222,rule)
note(40,76,550,126,'W8 OPENINGS   /   B02','Both 13 in. niches have a 38¾ in. sill, 78½ in. spring and 85 in. crown. Set the cap underside at 87 in. and its centre at 87⅜ in. Use three ties per head and leave the top behind each head open for lighting. Check the rear access separately from the 96¼ × 93 in. front recess.',True)
note(610,76,574,126,'W8 CENTRE HEAD    /    93 TO 153 IN.','Skins W8D, E and F run 60″ high. The 96″ seam stops at both sides of the opening. The vertical joints sit 102⅝″ and 150⅝″ from the left edge of W8. The middle skin spans 48″. Each mask pairs a standard 48″ frame with a narrower frame. The two stiles at the joint belong to separate flats.')
c.showPage()

hdr('F03','Pillar frames and returns','Top rail plans with the audience below. Unfolded elevations show one seam block per face and no intermediate toggles. See W12 for the 96″ horizontal sections.')
for x,t,col in [(40,'Stile',teal),(138,'Shared corner','#009bae'),(295,'Rail',rail_col),(389,'2×4 seam',seam_col),(526,'Splice backer',backer_col),(680,'Profiled post',closure_col)]:
    box(x,645,20,4,col)
    lab(x+27,643,t,11,ink,'b')
lab(1184,643,'Front F and return S   /   Shared upright drawn once on F',11,steel,'b','r')
for i,key in enumerate(pillars):
    ax=40+i*192
    yy=267
    k=1.52
    fk,sk=key+'F',key+'S'
    fw,h=extents(fk)
    sw,sh=extents(sk)
    assert sh==h
    box(ax,592,182,29,mist)
    lab(ax+91,601,key+'   /   '+fmt(h)+' high',12.5,ink,'b','c')
    # Top rail in plan. Match the local origin and handedness of pillarPlan.
    stepped=key in ('W4','W12')
    mirrored=key in ('W4','W10','W14')
    overall=17.125 if stepped else 8
    deep=fk in deep_fronts
    scale=7.5
    base=544-scale*(3.625 if stepped else 8)/2
    def plan_part(x,d,w,t,fill):
        left=overall-x-w if mirrored else x
        box(ax+91+scale*(left-overall/2),base+d*scale,w*scale,t*scale,fill,ink,.55)
    if stepped:
        plan_part(.875,.125,6.25,2,'#62c5b8')
        plan_part(7.125,.125,.75,3.5,'#009bae')
        # Draw the bevel to the intersecting wall plane, not to the blank width.
        def profile(a,b,da,db,col):
            polygon([(ax+91+scale*(u-overall/2)*(-1 if mirrored else 1),base+scale*(v+.125))
                     for u,v in [(a,0),(b,0),(b,db),(a,da)]],col,ink,.55)
        profile(.125,.875,*sightlines.edge[1:],closure_col)
        profile(0,.125,*sightlines.skin_edge,ink)
    else:plan_part(0,.125,fw,3.5 if deep else 1.5,'#62c5b8')
    plan_part(0,0,8,.125,ink)
    plan_part(7.875,.125,.125,2 if stepped else 7.875,ink)
    if stepped:
        x=overall-sw
        plan_part(x,2.125,sw,1.5,'#ffb969')
        plan_part(8,2,5.5,.125,ink)

    else:
        depth=2.25 if deep else 1.5
        plan_part(7.875-depth,3.625 if deep else 1.625,depth,sw,'#ffb969')
    ln(ax+9,508,ax+173,508,rule,.55)
    for n in ([0,36,96,108,h] if deep else [0,96,h]):
        ln(ax+37,yy+n*k,ax+160,yy+n*k,grid_col,.6,[1.3,2])
        lab(ax+31,yy+n*k-3,fmt(n),9.5,steel,'r','r')
    for cx,side,width in [(ax+70,fk,fw),(ax+132,sk,sw)]:
        elevation(side,cx-width*k/2,yy,k,False)
        lab(cx,yy-19,side,10.8,teal,'b','c')
        lab(cx,yy-35,fmt(width-.125 if side in WIDE else width),10.5,ink,'r','c')
    lab(ax+92,209,'Seams   '+ ' + '.join(fmt(p[2])+'″' for face in [fk,sk] for p in by_face[face] if p[1]=='seam'),10.6,toggle_col,'b','c')
ln(40,194,1184,194,rule)
for ax,title,body in [
    (40,'W2 / W14   •   Outer corners','The front corner upright also takes the side skin. Butt the return rails to it. The adjoining flats supply the end stiles at the joints. Omit the previous yellow infills.'),
    (426,'W4 / W12   •   Stepped corners','One full 1×4 backs the reveal. Setback rails start behind the skin corner. Use 5⅝″ below the mask top and 9¼″ above. Keep the 2″ post behind the wedges. Check W09 and W13.'),
    (812,'W6 / W10   •   Staggered splices','Rip the returns to 2¼″ to meet bare W7 and W9. Splice the shared post at 108″ and the other two at 36″. Centre 16″ backers on the joints. Check splices before use.')]:
    note(ax,65,372,113,title,body,ax!=40)
c.showPage()


next_frame=4
def frame_heading(title,sub):
    global next_frame
    hdr('F'+str(next_frame).zfill(2),title,sub)
    next_frame+=1

def note_pair(is_strip):
    if is_strip:
        note(40,66,552,72,'STOCK B    /    PILLARS AND ARCH TIES',f'Cut {len(strips)} strips at 1½″ wide from {rip_boards} boards. {tie_note}')
        note(610,66,574,72,'STOCK D    /    W6S AND W10S','Each return needs a 2¼″ rip. Recover the two 35¼″ lower stiles from the shelf and mantel drops on F07 before ripping the remaining stock.',True)
    else:
        note(40,66,552,72,'WALLS AND MASKS',f'These pieces include {sum(p[0] in flats+deep_fronts for p in backers)} splice backers. Allow {len(boards)} full-width boards, or {board_count} boards including B, C and D for pillars. Add the 2×4 seam rails on F08.')
        note(610,66,574,72,'HOLD FOR REVIEW','Confirm wall stability, bracing and connections. Reserve four C02 offcuts, the W06 shelf drop and both W11 cap drops for F07.',True)

for code,keys,bins,cut_pages,pattern_columns in runs:
    strip=code=='B'
    face_name='pillars' if strip else 'walls, masks and W6F / W10F'
    stock_name='1½ in. strips' if strip else 'full-width 1×4'
    unit='strips' if strip else 'boards'
    unit_count=len(bins)
    part_count=sum(map(len,bins))
    util=float(sum(sum(row) for row in bins)/(len(bins)*stock))
    for page_no,rows in enumerate(cut_pages,1):
        frame_heading('B + C + D   /   Frame pieces for pillars' if strip else f'{code}   /   Frame pieces for {face_name}',
            'B uses 1½″ strips. C uses 2″ rips and full-width posts. D uses 2¼″ rips. Quantities × inches. Take the 2×4 seam blocks separately from F07.' if strip else f'Stock {code} uses {stock_name} on edge. Each entry gives quantity × length in inches. The eight recovered pieces on F07 are included.')
        y=650
        offsets=[10,68,272,544,990,1087]
        box(40,y-29,1144,29,ink)
        for label,dx in zip(['ID','RAILS','STILE CUTS','TOGGLES AND OPENING SUPPORTS','BACKERS','PCS'],offsets):
            lab(40+dx,y-19,label,10.5,white,'b')
        y-=29
        for i,(key,cols,num,h) in enumerate(rows):
            if i%2==0:box(40,y-h,1144,h,mist)
            lab(50,y-18,key,12,teal,'b')
            for j,lines in enumerate(cols,1):
                for n,line in enumerate(lines):
                    lab(40+offsets[j],y-18-15*n,line,11.8,ink,maxw=offsets[j+1]-offsets[j]-5)
            lab(40+offsets[-1],y-18,str(num),11.8,ink,'b')
            y-=h
        assert y>=164
        ln(40,y,1184,y,rule)
        if strip:
            lab(40,433,f'Stock B   /   {part_count+2} pieces. Cut {part_count} from {unit_count} strips and two from W11. W4S and W12S extend 3⅝″ over the masks. See W14.',11.6,teal,'b')
            lab(40,407,'D    /    W6 and W10 returns    •    Rip every piece to 2¼″',15,ink,'b')
            deep_rows=[]
            for key in DEEP:
                groups=['    /    '.join(pieces_text([p[2] for p in by_face[key] if p[1]==kind],True)) for kind in ('rail','stile','backer')]
                deep_rows.append([key,*groups,len(by_face[key])-1])
            tab(40,389,1144,[10,68,272,544,1087],
                ['ID','RAILS','STILE CUTS','BACKERS','PCS'],deep_rows,26,11.8)
            lab(40,286,'C    /    Front frames with continuous closure posts',15,ink,'b')
            fronts=[]
            for key in WIDE:
                row=[]
                for kind in ('rail','stile','corner','closure'):
                    lengths=[length_num(p[2]) for p in by_face[key] if p[1]==kind]
                    row.append('    /    '.join(pieces_text(lengths,True)))
                fronts.append([key,*row,len(by_face[key])-1])
            tab(40,268,1144,[10,68,272,544,838,1087],
                ['ID','RAILS    /    2″ RIPS','STILES    /    2″ RIPS','SHARED 1×4 CORNER','PROFILED POST BLANK','PCS'],fronts,26,11.8)
            lab(40,166,'Stock C   /   12 pieces from six boards.     Stock D   /   10 pieces from two boards and two drops. See F07 for the cutting order.',11.6,teal,'b')
        if not strip:
            lab(40,149,f'Stock {code}   /   {part_count+len(A_RECOVERY)} pieces   •   {part_count} from {unit_count} boards and eight from F07   /   {sum(count_for(k) for k in keys)} toggles',11.6,teal,'b')
        lab(1184,149,f'Frame schedule   {page_no} of {len(cut_pages)}',11,steel,'b','r')
        note_pair(strip)
        c.showPage()
    for j in range(0,len(pattern_columns),2):
        frame_heading('B + C + D   /   Pillar cuts and recovered stock' if strip else f'{code}   /   12 ft cutting patterns for {face_name}',
            'Use four 12′ boards for B, six for C and two for D. Crosscut full-width parts before ripping the remaining stock. Allow ⅛″ per cut.' if strip else f'Each row shows cuts from one 144 in. length of {stock_name}. Repeat it for the quantity shown. Each crosscut uses ⅛ in. No end trim is allowed.')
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
                box(x0,y-h+3,344,3,'#CED9DF')
                for t,L in enumerate(pieces):
                    box(x0,y-h+3,scl*float(L),3,teal if t%2==0 else '#59A798')
                    x0+=scl*float(L+kerf)
                y-=h
            assert y>=142
            ln(x,y,x+562,y,rule)
        ln(611,144,611,649,rule)
        if strip and j+1==len(pattern_columns):
            lab(40,510,'D    /    W6S and W10S',16,ink,'b')
            tab(40,491,562,[10,130,464],['SOURCE','CUTS FROM EACH 2¼″ RIP','BALANCE'],
                [['2 × 144″','116¼″ + 16″ + 4⅜″ + 4⅜″','2½″']],26,11.7)
            lab(40,416,'Add one 35¼″ lower stile to each return from the drops at right.',11.7,teal,'b')
            lab(40,376,'Pillar seams   /   Use the two 2×4 drops',16,ink,'b')
            lab(40,351,'Keep a 1½″ face at 96″. See W12 for each joint and F08 for board 15.',11.7,steel)
            tab(40,332,562,[10,120,468],['BOARD','CUTS FROM REMAINDER','BALANCE'],
                [['08    /    29″','2 × 6⅜″ full depth  +  2 × 6¼″ at 2″ depth','3¼″'],
                 ['15    /    25¾″','2 × 3⅝″ at 2¼″ depth  +  17¼″ for six cuts','⅞″']],26,11.7)
            note(40,149,562,92,'BOARD 15    /    W6S AND W10S FIRST',
                 'Reserve both 3⅝″ blocks before ripping the 17¼″ section. Rip that section into two 1½″ strips. Each yields 6⅜″, 5⅝″ and 4⅞″ with three ⅛″ kerfs. Check the available length first.')
            lab(627,631,'C    /    Stepped corner frames',16,ink,'b')
            tab(627,613,556,[10,80,179,456],['ID','SOURCE','CUTS PER LENGTH','BALANCE'],
                [['C01','2 × 144″','94½″ + 34½″ + 6¼″ + 6¼″','2″'],
                 ['C02a','2 × 144″','132″ + 9¼″ for A','2½″'],
                 ['C02b','2 × 144″','132″ + 9″ for A','2¾″']],26,11.8)
            note(627,397,556,96,'C01    /    RIP TO 2″       •       C02    /    KEEP FULL WIDTH',
                 'C01 supplies the split stiles and four rails. Keep two C02 posts square and profile two on W13. The four short rails go to W3 and W13, one 9″ and one 9¼″ per entrance.')
            lab(627,367,'Recovery   /   Additional cuts from saved ends',15.5,ink,'b')
            tab(627,350,556,[10,148,463],['SOURCE','CROSSCUTS IN ORDER','BALANCE'],
                [['W06   /   47¼″','A  7½″   +   D  35¼″','4¼″'],
                 ['W11 cap   /   45⅜″','A  7½″   +   D  35¼″','2⅜″'],
                 ['W11 cap   /   21⅝″','A  7½″   +   A  6¼″','7⅝″'],
                 ['W11   /   2 × 45⅜″','Each 1½″ strip   •   B  5⅝″   +   9 × 2″ ties','20½″']],25,11.6)
            para(627,203,550,'Keep all A cuts at 3½″ depth. Rip the two D blanks to 2¼″. Take the B cuts and arch ties from the upper mantel bottom and lip offcuts. These quantities are included in the schedules.',11.6,steel,15.5)
        lab(40,118,f'Stock {code}    /    {unit_count} {unit}    /    {part_count} pieces    /    {util:.1%} of length in parts',13,teal,'b')
        lab(1184,118,f'Pattern sheet   {1+j//2} of {(len(pattern_columns)+1)//2}',11,steel,'b','r')
        text=('The four C02 rails and four A pieces in the recovery table complete F04. Keep these eight parts separate from the 101 full boards on F05.'
              if strip else 'Recover the other eight full-width pieces from C02, W06 and the W11 mantel caps on F07. Count the 2×4 seam rails separately on F08.')
        para(40,94,1130,text,11.5,steel,15.4)
        c.showPage()
# Shop details use the same cut records as the elevations above.
def vdim(x,y,v,label):
    ln(x,y,x,v,steel,.7)
    for yy in (y,v):ln(x-3,yy-2.5,x+3,yy+2.5,steel,.9)
    lab(x-5,(y+v)/2,label,11,steel,'b','c',90)
def hdim(x,u,y,label,size):
    ln(x,y,u,y,steel,.7)
    for xx in (x,u):ln(xx-2.6,y-3,xx+2.6,y+3,steel,.9)
    lab((x+u)/2,y+5,label,size,steel,'b','c')
frame_heading('Skin seams and staggered stile joints',
    'Centre the 2×4s on the 96″ skin joints. The 21 wall rails below and 12 pillar pieces on W12 share stock. F03 shows staggered joints on the taller pillars.')
ln(608,66,608,651,rule)
lab(40,630,'2×4 seam rails   /   96″ above stage',17,ink,'b')
lab(40,608,'Lengths in inches, in order from the audience’s left. Skip openings.',11.6,steel)
seam_rows=[]
for key in flats:
    cuts=sorted((p for p in seams if p[0]==key),key=lambda p:p[3])
    assert cuts
    seam_rows.append([key,'    /    '.join(fmt(p[2]) for p in cuts),len(cuts)])
tab(40,593,548,[10,70,502],['WALL','CUT LENGTHS   /   ONE OF EACH IN ORDER','PCS'],seam_rows,23,11.7)
lab(40,342,f'21 wall rails + 12 pillar pieces   /   {len(seam_boards)} more 8 ft lengths of 2×4',13,seam_col,'b')
lab(40,308,'Cutting patterns   /   One 96″ board per row',16,ink,'b')
lab(40,287,'Allow ⅛″ per cut. The first nine boards are assigned on P08 and B03.',11.4,steel)
seam_rows=[]
for n,bar in enumerate(seam_boards,10):
    cut_list='   +   '.join(pieces_text(bar,False))
    seam_rows.append([str(n),cut_list,fmt(96-sum(bar)-len(bar)*kerf)])
tab(40,274,548,[10,77,466],['BOARD','CUT LENGTHS   /   INCHES','LEFTOVER'],seam_rows,min(25,206/(len(seam_rows)+1)),11.7)

lab(40,81,'Save the 25¾″ on board 15 and the 29″ on board 08. See F07 and W12.',11,teal,'b')
lab(630,630,'Stile splice',17,ink,'b')
lab(630,607,'Rear view   /   Proposed',11.6,steel)
lab(899,630,'Two skin edges',17,ink,'b')
lab(899,607,'Vertical section at 96″',11.6,steel)
ln(876,345,876,646,rule)
# Full-depth 1x4 backing piece against the inside edge of a stile.
box(684,368,8,218,'#a5dbcc',teal,.9)
box(692,397,8,160,'#ffdebe',backer_col,.9)
ln(684,477,692,477,ink,1.2)
for yy in (397,477,557):
    ln(649,yy,684,yy,steel,.6,[2,2])
vdim(656,397,477,'8″')
vdim(656,477,557,'8″')
ln(697,530,720,530,backer_col)
lab(727,526,'16″ 1×4 backer',12,ink,'b')
lab(727,509,'Alongside the stile',11,steel)
ln(689,477,720,477,ink)
lab(727,473,'Butt joint',12,ink,'b')
lab(727,456,'At 36″ or 108″',11,steel)
ln(688,387,721,387,teal)
lab(727,383,'1×4 stile',12,ink,'b')
# The two 1/8-inch skins meet at the mid-height of the 2x4's narrow face.
box(943,456,98,42,'#f3daed',seam_col,.9)
box(939.5,373,3.5,104,'#ebb78f',open_col,.7)
box(939.5,477,3.5,104,'#ebb78f',open_col,.7)
ln(930,477,1053,477,seam_col,.9,[3,2])
for yy in (456,498): ln(908,yy,939,yy,steel,.6,[2,2])
vdim(916,456,498,'1½″')
hdim(943,521,1041,'3½″',11)
for xx in (943,1041):ln(xx,498,xx,527,steel,.6,[2,2])
ln(943,554,965,554,open_col)
lab(972,550,'⅛″ upper skin',11.8,ink,'b')
lab(1058,482,'2×4 on edge',11.8,ink,'b')
lab(1058,464,'96″ centreline',11.4,seam_col,'b')
ln(943,409,965,409,open_col)
lab(972,405,'⅛″ lower skin',11.8,ink,'b')
lab(971,382,'¾″ of face per sheet',11.1,steel)
ln(630,343,1184,343,rule)

lab(630,317,'Spliced stiles   /   W7, W8 and W9',15,ink,'b')
lab(630,297,'Measure from the frame’s left edge, facing the audience side. On W8 start 3⅝″ left of the skin.',11.5,steel)
def splice_centres(key,level):
    centres=[]
    for _,_,_,a,b,d,e in (p for p in backers if p[0]==key and (p[4]+p[6])/2==level):
        abutting=[(x+u)/2 for _,k,_,x,y,u,v in by_face[key]
                  if k=='stile' and v==level and (x==d or u==a)]
        assert len(abutting)==1,(key,level,abutting)
        centres.append(abutting[0]-min(p[3] for p in by_face[key]))
    return '  /  '.join(map(fmt,sorted(centres))) or '–'
joint_rows=[[key,splice_centres(key,36),splice_centres(key,108)] for key in ('W7','W8','W9')]
tab(630,281,554,[10,64,309],['WALL','JOINT AT 36″','JOINT AT 108″'],joint_rows,24,11.2)
lab(630,164,'Lower + upper cuts     /     36″ joint   35¼″ + 116¼″     /     108″ joint   107¼″ + 44¼″',11.5,teal,'b')
note(630,65,554,83,'CHECK THE JOINT BEFORE CUTTING',
     'Joint heights and 16″ backers are estimated from the shop sketch. Confirm the stock, backer fit, fastening, bracing and anchorage with the shop and structural reviewer.',True)
c.showPage()

frame_heading('Standard 48″ flats   /   Back views',
    'Each flat has its own end rails and two outside stiles. Set toggle centres from the bottom. At the joint between two flats, the two edge stiles meet side by side.')
for x,col,title in [(40,teal,'1×4 stile'),(161,rail_col,'1×4 rail'),(278,toggle_col,'1×4 toggle'),
                    (412,seam_col,'2×4 skin seam'),(578,backer_col,'16″ splice backer')]:
    box(x,644,20,4,col)
    lab(x+27,642,title,11.5,ink,'b')
lab(1184,642,'1×4 framing on edge   /   ⅛″ skin   /   Dimensions in inches',11.5,steel,'b','r')
for i,(height,title) in enumerate([(96,'8′'),(132,'11′'),(144,'12′'),(153,'12′ 9″')]):
    template=standard['heights'][str(height)]
    assert sum(template['skinHeights'])==height
    joints=template['skinHeights'][:-1]
    assert joints==([96] if height>96 else [])
    ax=40+289*i
    s=2.35
    y=197
    x=ax+82
    right=x+48*s
    top=y+height*s
    box(ax,591,277,30,mist)
    lab(ax+12,600,title,14,teal,'b')
    lab(ax+265,600,f'48″ × {height}″',12.4,steel,'b','r')
    for end in (x,right):ln(end,top,end,top+20,steel,.65,[2,2])
    hdim(x,right,top+14,'48″',11)
    for bottom in (y,top-.75*s):box(x,bottom,48*s,.75*s,rail_col)
    for end in (x,right-.75*s):box(end,y+.75*s,.75*s,(height-1.5)*s,teal)
    for level in sorted(template['toggleCentres']+joints):
        sy=y+level*s
        width=1.5 if level==96 else .75
        col=seam_col if level==96 else toggle_col
        box(x+.75*s,sy-width*s/2,46.5*s,width*s,col)
        ln(right,sy,right+20,sy,steel,.65,[1.5,2])
        lab(right+25,sy-3.5,f'{level}″',10.8,col,'b')
        if level==96:lab((x+right)/2,sy+8,'2×4',10.6,col,'b','c')
    if height==153:
        for start,level,align in zip([x,right-.75*s],template['jointCentresBackView'],['l','r']):
            sy=y+level*s
            direction=1 if align=='l' else -1
            box(start+direction*.75*s,sy-8*s,.75*s,16*s,backer_col)
            ln(start-1,sy,start+.75*s+1,sy,ink,1.1)
            lab(start+direction*9,sy-3.5,f'{level}″',10.6,gold,'b',align)
    for level in (y,top):ln(x-28,level,x,level,steel,.65,[2,2])
    vdim(x-24,y,top,f'{height}″')
    ln(ax+14,y-4,ax+263,y-4,rule,.8)
    centre=ax+138.5
    stiles=f'Two {fmt(height-1.5)}″ stiles' if height<153 else 'Two spliced 151½″ stiles'
    lab(centre,171,stiles,12.4,ink,'b','c')
    toggles=len(template['toggleCentres'])
    lab(centre,153,f'{toggles} toggles' + (' and one 2×4 at 96″' if height>96 else ' and one full sheet'),11.4,steel,'r','c')
    if height>96:
        lab(x+24*s,y+(132 if height==153 else 108)*s-3.5,f'48″ × {template["skinHeights"][-1]}″ skin',10.5,steel,'r','c')
    lab(x+24*s,y+59*s,'48″ × 96″ skin',10.5,steel,'r','c')
note(40,66,552,70,'TWO 48″ END RAILS   /   46½″ CROSSPIECES',
     'Cut each toggle to 46½″ between the ¾″ stiles. Where two skins meet at 96″, centre a 46½″ long 2×4 on the seam for a wider stapling face.')
note(610,66,574,70,'12′ 9″ FLAT   /   PROPOSED STILE CUTS FROM BOTTOM TO TOP',
     'Left 107¼″ + 44¼″. Right 35¼″ + 116¼″. Centre a 16″ 1×4 alongside each joint. Check the proposed splices, fastenings and bracing before cutting.',True)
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
add('maskplan',[0],'W14    Page 4 mask and wall joints')
add('flat-schedule',[0],'F10    Standard and custom flat schedule')
add('connections',range(4),'C01–04    Connection review and backing')
add('alternate15',range(2),'C05–06    Alternate Q framework concept')
add('nest15',[0],'C07    Optional 36-sheet trial')
standalone=PdfWriter()
standalone.add_page(PdfReader('intro.pdf').pages[3+frame_pages-1])
standalone.add_metadata({'/Title':'Standard 48″ flats • Back views','/Author':'Theatre NorthWest scenic carpentry study'})
standalone.write('../outputs/Standard-Flats.pdf')
assert len(PdfReader('../outputs/Standard-Flats.pdf').pages)==1
w.add_metadata({'/Title':'Liars at a Funeral • Study 15 draft • Option B • Structural review required','/Author':'Scenic study based on the design by Hans Saefkow for Theatre NorthWest'})
out='../outputs/Liars-Carpentry-Study.pdf'
w.write(out)
doc=PdfReader(out)
assert len(doc.pages)==total_pages+9
print(len(doc.pages),'pages,',frame_pages,'framing sheets,',Path(out).stat().st_size,'bytes')


