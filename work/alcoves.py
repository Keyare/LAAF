"""W05–07. W8 recess frames, stock and finished faces, independent of the face flat.

Coordinates are inches from the stage-right end of W8, above the stage
and upstage from the face of W8. Use the rectangular envelopes in recess.py.
"""
from collections import Counter
from fractions import Fraction
from pathlib import Path
import recess as r
import math
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

here = Path(__file__).resolve().parent
for name, file in [('r', 'segoeui'), ('b', 'segoeuib'), ('m', 'consola'), ('t', 'georgia')]:
    pdfmetrics.registerFont(TTFont(name, 'C:/Windows/Fonts/' + file + '.ttf'))

c = canvas.Canvas(str(here / 'alcoves.pdf'), pagesize=(1224, 792))
c.setTitle('Liars at a Funeral | W8 alcove and niche frames')
c.setAuthor('Theatre NorthWest | Scenic design by Hans Saefkow')

ink, teal, gold = '#192f3a', '#096e6b', '#a44821'
pale, mist, steel = '#eef5f4', '#f2f5f7', '#466173'
rule, hot, white = '#b5c7cf', '#fff2dc', '#ffffff'
brick, blue, orange = '#983c2b', '#376b9a', '#a44821'


def measure(text, size, face):
    return pdfmetrics.stringWidth(text, face, size)


def label(x, y, text, size=11.5, col=ink, face='r', align='l', angle=0, width=None):
    text = str(text)
    w = measure(text, size, face)
    if width and w > width + .2:
        raise ValueError(f'Label too wide by {w - width:.1f} pt: {text!r}')
    c.saveState()
    c.translate(x, y)
    c.rotate(angle)
    c.setFont(face, size)
    c.setFillColor(HexColor(col))
    c.drawString({'l': 0, 'c': -.5 * w, 'r': -w}[align], 0, text)
    c.restoreState()


def line(x1, y1, x2, y2, col=ink, weight=1, dash=None):
    c.saveState()
    c.setStrokeColor(HexColor(col))
    c.setLineWidth(weight)
    if dash:
        c.setDash(dash)
    c.line(x1, y1, x2, y2)
    c.restoreState()


def poly(points, fill=None, stroke=ink, weight=1):
    c.saveState()
    if stroke:
        c.setStrokeColor(HexColor(stroke))
        c.setLineWidth(weight)
    if fill:
        c.setFillColor(HexColor(fill))
    p = c.beginPath()
    p.moveTo(*points[0])
    for pt in points[1:]:
        p.lineTo(*pt)
    p.close()
    c.drawPath(p, stroke=bool(stroke), fill=bool(fill))
    c.restoreState()


def rect(x, y, w, h, fill, stroke=None, weight=1):
    poly([(x, y), (x+w, y), (x+w, y+h), (x, y+h)], fill, stroke, weight)


def paragraph(x, y, w, text, size=11.5, color=ink, lead=16, face='r'):
    buf = ''
    for word in text.split():
        phrase = (buf + ' ' + word).strip()
        if measure(phrase, size, face) > w:
            label(x, y, buf, size, color, face)
            y -= lead
            buf = word
        else:
            buf = phrase
    label(x, y, buf, size, color, face)
    return y


def callout(x, y, w, h, title, text, caution=False, size=11.5):
    color = gold if caution else teal
    rect(x, y, w, h, hot if caution else pale)
    rect(x, y, 3, h, color)
    label(x+14, y+h-21, title, 11.2, color, 'b', width=w-26)
    low = paragraph(x+14, y+h-41, w-28, text, size)
    if low < y+9:
        raise ValueError(f'Enlarge {title} by {y + 9 - low} pt')


def header(n, title, subtitle, source):
    label(36,759,'LIARS AT A FUNERAL    /    THEATRE NORTHWEST                                          SCENIC CARPENTRY    •    WALLS',10.25,teal,'b')
    label(1188,759,f'REVIEW ONLY     /     W{n:02}',10.5,orange,'b','r')
    label(36,719,title,29,ink,'t')
    label(1188,720,source,11,steel,'b','r')
    label(36,695,subtitle,12,steel,width=1152)
    line(36,680,1188,680,ink,1.4)
    line(36,46,1188,46,ink)
    label(36,26,'Design by Hans Saefkow    •    Theatre NorthWest    /    16 Dec 2026    /    Liars at a Funeral',10,steel)
    label(1188,26,f'17 × 11 in     /     Dimensions in inches     /     Do not scale     /     W{n:02}',10,steel,'b','r')


def dimension(a, b, at, text, vertical=False, size=10.8):
    if vertical:
        line(at, a, at, b, steel, .7)
        for y in (a, b):
            line(at-3, y-2.5, at+3, y+2.5, steel)
        label(at-5, (a+b)/2, text, size, steel, 'b', 'c', 90)
    else:
        line(a, at, b, at, steel, .7)
        for x in (a, b):
            line(x-2.5, at-3, x+2.5, at+3, steel)
        label((a+b)/2, at+5, text, size, steel, 'b', 'c')


def table(x, y, w, columns, headings, rows, height=25, size=11.4):
    """Table starts at its upper left. Column positions include left padding."""
    for index, row in enumerate([headings] + rows):
        y -= height
        if not index or index % 2 == 1:
            rect(x, y, w, height, ink if not index else mist)
        assert len(row) == len(columns)
        for j, (value, left) in enumerate(zip(row, columns)):
            right = (columns + [w])[j+1]
            label(x+left, y+.5*height-.35*size, value, 10.2 if not index else size,
                  white if not index else (ink if j else teal), 'r' if index and j else 'b',
                  width=right-left-5)
    line(x, y, x+w, y, rule, .7)
    return y


def number(value, denominator=16):
    f = Fraction(round(value * denominator), denominator)
    if f < 0:
        return '−' + number(-value, denominator)
    whole = int(f)
    if f == whole:
        return str(whole)
    return (f'{whole} ' if whole else '') + str(f-whole)


bays = ('N1','F','N2')
openings = {'N1':(50,63), 'F':(78.5,174.75), 'N2':(190.25,203.25)}
colors = {'stile':teal, 'rail':'#ae671d', 'toggle':'#225ea2','sill':'#995518'}
frame_tint, skin_tint, glass = '#abdad1', '#8f4332', '#e0ebf4'
assert set(p['bay'] for p in r.frames) == set(bays)


def pieces(bay, face, records=None):
    if records is None:
        records = r.frames
    return [p for p in records if p['bay']==bay and p['face']==face]


def bounds(bay, face):
    boxes = [p['box'] for p in pieces(bay, face)]
    low = [min(b[i] for b in boxes) for i in range(3)]
    high = [max(b[i]+b[i+3] for b in boxes) for i in range(3)]
    return (*low, *high)


def swatch(x,y,col,caption):
    rect(x,y+1,17,5,col)
    label(x+23,y,caption,10.5,ink,'b')


header(5,'W8   /   Alcove and niche framing',
       'The plan shows the inner skins. Elevations show the framing only, with skins removed. See W07 for the finished audience view.',
       'Source sheets 3, 5 and 6    /    Face frame on F02')
k = 3.96
floor = 146
X = lambda x: 408+(x-126.625)*k
Y = lambda y: floor+y*k
D = lambda d: 569+d*k
label(36,654,'Plan   /   Looking down',14,ink,'b')
label(762,654,'UPSTAGE   ↑',11,teal,'b','r')
line(776,63,776,660,rule,.85)
for a,b in [(39,50),(63,78.5),(174.75,190.25),(203.25,214.25)]:
    rect(X(a),D(0),k*(b-a),k*3.625, '#d2dce0',steel,.65)
for bay in bays:
    for face in ('back','L','R'):
        a,y,d,b,h,t = bounds(bay, face)
        rect(X(a),D(d),(b-a)*k,(t-d)*k,frame_tint if face=='back' else '#f5cd96',ink,.7)
    # Show panel thicknesses, including the narrow return skins.
    for p in [p for p in r.skins if p['bay']==bay]:
        x,y,d,w,h,t = p['box']
        if p['face'] != 'sill' and min(w,t) <= .13:
            rect(X(x),D(d),w*k,t*k,skin_tint,skin_tint,.35)
    left,right = openings[bay]
    tx = X((left+right)/2)
    label(tx,D(6.5),bay if bay!='F' else 'F    /    FUNERARY ALCOVE',11,teal,'b','c')
    for x,hand in ((left,'L'),(right,'R')):
        label(X(x+(-1 if hand=='L' else 1)),554,hand,10,gold,'b','c')
for x in (108.625,144.625):
    line(X(x),D(12.125),X(x),D(15.75),gold,.9,[2,1])
rect(X(108.625),D(12.25),36*k,3.5*k,hot,orange,.75)
label(X(126.625),D(13.1),'Rear opening below',9.8,gold,'b','c')
dimension(D(0),D(15.75),47,'15¾',True)
for d_mark in (0,15.75):
    line(47,D(d_mark),X(47),D(d_mark),rule,.6,[2,2])
dimension(D(3.625),D(12.125),X(87),'8½',True,10.2)
for d_mark in (3.625,12.125):
    line(X(78.625),D(d_mark),X(87.75),D(d_mark),steel,.6)
label(X(126.625),554,'FRONT FACE OF W8   /   AUDIENCE',10.5,steel,'b','c')
label(36,531,'Rear frames   /   Skins removed',14,ink,'b')
for x,col,t in [(436,teal,'Stile'),(508,colors['rail'],'Rail'),(571,colors['toggle'],'Skin support')]:
    swatch(x,531,col,t)
line(36,522,761,522,rule,.75)

# Rear frame projection. The arch defines the rough cut in the separate face.
for y in (0,*r.support_levels,93):
    line(X(41),Y(y),X(213),Y(y),rule,.66,[2,3])
    label(X(40)-2,Y(y)-3,str(y),10,steel,'b','r')
for bay in bays:
    a,b = openings[bay]
    x,y,d,u,v,t = bounds(bay,'back')
    rect(X(x),Y(y),k*(u-x),k*(v-y),pale)
    if bay=='F':
        rect(X(108.625),Y(0),k*36,k*36,hot,orange,.95)
    for part in pieces(bay,'back'):
        x,y,d,w,h,t = part['box']
        rect(X(x),Y(y),k*w,k*h,colors[part['kind']],white,.2)
    if bay != 'F':
        mid = X((a+b)/2)
        path = c.beginPath()
        path.moveTo(X(a),Y(38.75))
        path.lineTo(X(a),Y(78.5))
        path.curveTo(X(a),Y(82.09),mid-k*3.59,Y(85),mid,Y(85))
        path.curveTo(mid+k*3.59,Y(85),X(b),Y(82.09),X(b),Y(78.5))
        path.lineTo(X(b),Y(38.75))
        path.close()
        c.saveState()
        c.setLineWidth(1.15)
        c.setStrokeColor(HexColor(ink))
        c.drawPath(path,stroke=1,fill=0)
        c.restoreState()
        rect(X(a-2),Y(38.75)-3,k*17,3,steel)
        label(mid,Y(56),bay,11.5,ink,'b','c')
        label(mid,Y(38.75)-19,'Sill 38¾',10.5,teal,'b','c')
        dimension(X(a),X(b),Y(88.7),'13',size=10.1)
        label(mid,Y(19),'X '+number(a),10.2,steel,'b','c')
    else:
        label(X(126.625),Y(26),'REAR ACCESS',11.2,orange,'b','c')
        label(X(126.625),Y(20),'≈ 36 × 36',15,ink,'b','c')
        label(X(126.625),Y(14),'Hold for review',10.5,steel,'b','c')
        line(X(a)-5,Y(9),X(b)+5,Y(9),gold,.95,[5,2])
        label(X(126.625),Y(9)-16,'9 in. deck at face',10.4,gold,'b','c')
        dimension(X(a),X(b),Y(0)-16,'96¼    /    Front opening',size=10.6)
        for u in (a,b):
            line(X(u),Y(0)-1,X(u),Y(0)-18,rule,.6)
        for t,name in [(a,'X 78½'),(b,'X 174¾')]:
            label(X(t)+(-31 if t==a else 31),Y(0)-16,name,10,steel,'b','c')
        dimension(X(a),X(108.625),Y(0)-31,'30⅛',size=10.4)
        dimension(X(144.625),X(b),Y(0)-31,'30⅛',size=10.4)
line(X(40),floor,X(213),floor,ink,1)
label(36,128,'Stage floor',10.4,steel,'b')
dimension(Y(0),Y(93),X(181),'93 above stage',True)
label(36,88,'W8 spans 252 × 153 overall. The two 13 in. rough openings are 46¼ high. Leave both niche tops open for lighting.',11.55,ink)
label(36,67,'Keep the rail over the rear opening at 36 in. The next row on that panel is 72 in. Check the N2 offset and shelf details.',11.25,steel)


# Side projections with the return skins omitted. Depth is positive upstage.
label(796,654,'Return frames   /   Skins removed',14,ink,'b')
label(796,632,'Front at left. L and R are as seen from the audience.',11.6,steel)
paragraph(796,611,386,'The source plan gives an 8½ in. gap behind the face flat. With two 3½ in. frames and two ⅛ in. skins, the proposed assembly is 15¾ in. deep. Check the finished reveal.',11.4,steel,15.6)
line(796,560,1188,560,rule,.75)
for bay, x0, title in [('F',837,'F   /   Both returns'),('N1',1037,'N1 and N2')]:
    z = 3.40
    proj = lambda d:x0+z*d
    hgt = lambda y:186+z*y
    x,y,d,u,v,t = bounds(bay,'L')
    label(x0+29,538,title,12.1,ink,'b','c')
    dimension(proj(d),proj(t),hgt(v)+15,number(t-d),size=10.2)
    for j in (d,t):
        line(proj(j),hgt(v)+2,proj(j),hgt(v)+15,steel,.65)
    rect(proj(0),hgt(y),d*z,(v-y)*z,'#d2dce0',steel,.75)
    rect(proj(d),hgt(y),(t-d)*z,(v-y)*z,mist)
    for p in pieces(bay,'L'):
        xx,yy,dd,w,h,s = p['box']
        rect(proj(dd),hgt(yy),s*z,h*z,colors[p['kind']],white,.2)
    levels = [p['box'][1]+.375 for p in pieces(bay,'L') if p['kind']=='toggle']
    for elevation in levels:
        line(proj(t)+1,hgt(elevation),proj(t)+16,hgt(elevation),rule,.75)
        label(proj(t)+20,hgt(elevation)-3,number(elevation),10.6,steel,'b')
    dimension(hgt(y),hgt(v),x0-11,number(v-y),True)
    line(x0-11,hgt(y),proj(0),hgt(y),steel,.7)
    line(x0-11,hgt(v),proj(0),hgt(v),steel,.7)
    if bay=='N1':
        rect(proj(3.625),hgt(38),8.5*z,.75*z,gold)
        rect(proj(12.125),hgt(38),3.5*z,.75*z,teal)
        label(x0+32,hgt(y)-17,'Sill 38¾',10.6,steel,'b','c')
        label(x0+31,520,'Open above',10.7,teal,'b','c')
        bottom = paragraph(977,279,210,'Each sill has three 8½ in. bearers and a 13 in. sub-sill rail. Use 1½ in. rips for returns and 1×4 for backs. In N1 and N2 omit the 48 in. row near the sill. The 72 in. row is 33¼ in. above the sill.',11.45,steel,15.4)
        assert bottom>170
    else:
        label(x0+30,170,'Stage floor',10.5,steel,'b','c')
callout(792,63,396,97,'HOLD THE REAR OPENING   /   SEE A02',
        'The scaled 36 in. head leaves about 27 in. above a 9 in. deck. Check the separate casket door, threshold and balcony view. No deck extension or door is assumed.',True,11.2)
c.showPage()


# W06. Additional stock. One run is a complete 12 ft board or narrow strip.
kerf = .125
full, narrow = len(r.whole), len(r.rips)
boards = full + math.ceil(narrow/2)
sheets = sorted({s['sheet'] for s in r.skins})
assert len(sheets)==4
assert Counter(p['id'] for p in r.frames) == Counter(p['id'] for row in r.whole+r.rips for p in row)
assert 2*(1.5+kerf)<=3.5
header(6,'W8   /   Stock for the three recesses',
       f'Add {boards} lengths of 12 ft 1×4 and {len(sheets)} sheets of ⅛ in. skin for the recesses. The W8 face and the B02 arch parts are counted separately.',
       'Backing units on W05    /    Hold for review')
line(598,62,598,660,rule,.85)
label(36,651,'Frame schedule   /   Quantities per unit',14.5,ink,'b')
label(36,630,'Read each entry as quantity × length in inches. Fit the edges before cutting.',11.25,steel)
groups = [
    ('F cheeks', ['FB1','FB2']),
    ('F cap', ['FH']),
    ('Niche backs', ['N1B','N2B']),
    ('F returns', ['FL','FR']),
    ('Niche returns', ['N1L','N1R','N2L','N2R']),
    ('Sill bearers', ['N1S','N2S'])
]
skin_by_id = {s['id']:s for s in r.skins}
assert sorted(skin_by_id) == sorted(key for name, keys in groups for key in keys)


def frame_for(key):
    s = skin_by_id[key]
    x,y,d,w,h,t = s['box']
    # The three middle back panels share an ID for their face. Select by extents.
    return [p for p in pieces(s['bay'], s['face']) if s['face']!='back' or
            x <= p['box'][0] and p['box'][0]+p['box'][3] <= x+w]


def lengths(values):
    counts = Counter(values)
    return '  +  '.join((str(n)+' × ' if n>1 else '') + number(value)
                        for value,n in counts.items()) or '—'


frame_rows, skin_rows = [], []
for name, keys in groups:
    group = frame_for(keys[0])
    kinds = Counter((m['kind'],m['length']) for m in group)
    assert all(Counter((m['kind'],m['length']) for m in frame_for(i)) == kinds for i in keys)
    stock = '1½ rip' if group[0]['rip'] else '1×4'
    row = [name, len(keys), stock]
    for kind in ('rail','stile','toggle'):
        row.append(lengths(m['length'] for m in group if m['kind']==kind or
                           (kind=='toggle' and m['kind']=='bearer')))
    frame_rows.append(row)
    s = skin_by_id[keys[0]]
    w,h = s['blank']
    assert all(skin_by_id[i]['blank']==s['blank'] for i in keys)
    skin_rows.append(['   '.join(keys), f'{number(w)} × {number(h)}', len(keys)])
sill_rails = [m for m in r.frames if m['kind']=='sill']
assert len(sill_rails) == 2 and all(m['length']==13 for m in sill_rails)
frame_rows.append(['Sub-sill rail',len(sill_rails),'1×4','13','—','—'])
assert Counter(p['id'] for key in skin_by_id for p in frame_for(key)) == Counter(p['id'] for p in r.frames)
table(36,614,546,[8,112,157,222,321,422],
      ['ASSEMBLY','QTY','STOCK','RAILS','STILES','SUPPORTS'],frame_rows,21.5,11.35)
label(36,425,f'{len(r.frames)} pieces    /    {full} full boards + {narrow} strips from {boards-full} boards',12,teal,'b')
label(36,393,'12 ft stock patterns',14.5,ink,'b')
label(36,373,'Repeat each pattern by quantity. Allow ⅛ in. per cut. End trim is extra.',11.35,steel)
runs = []
for stock,bins in [('1×4',r.whole), ('1½ rip',r.rips)]:
    patterns = Counter(tuple(p['length'] for p in row) for row in bins)
    for pattern,qty in patterns.items():
        left = 144-sum(pattern)-len(pattern)*kerf
        assert left>=0
        runs.append([stock,qty,lengths(pattern),number(left)])
table(36,358,546,[8,79,128,472],['STOCK','QTY','CUT LENGTHS IN ORDER','LEFT'],runs,
      min(22.6,246/(len(runs)+1)),11.3)
paragraph(36,93,546,'Each 3½ in. board yields two 1½ in. rips. Check actual width and blade kerf. This allowance excludes bracing, hardware, shelf reinforcement and finish trim.',11.3,steel,15.4)

# Skin diagrams follow sheet coordinates, including the turned niche backs.
label(619,651,'Skin layout   /   Four 48 × 96 sheets',14.5,ink,'b')
label(619,630,'Grain follows 96 in. Reserve the purple rows on sheet 35 for all six liners on B03.',11.25,steel)
k = 2.58
for index, sheet in enumerate(sheets):
    sx = 620 + index*147
    sy = 591
    label(sx+24*k,602,f'SHEET {sheet}',11.4,teal,'b','c')
    rect(sx,sy-96*k,k*48,k*96,mist)
    for s in r.skins:
        if s['sheet']!=sheet:
            continue
        x,y = s['sx'],s['sy']
        w,h = s['blank']
        color = {'L':'#f8d399','R':'#f8d399','back':'#b5ded5','sill':'#b8d6ee'}[s['face']]
        rect(sx+x*k,sy-(y+h)*k,w*k,h*k,color,ink,.7)
        turn = w<h*.6
        label(sx+(x+w/2)*k+(3.8 if turn else 0),sy-(y+h/2)*k-(0 if turn else 3.5),
              s['id'],10.6 if min(w,h)<14 else 12,ink,'b','c',90 if turn else 0)
    rect(sx,sy-96*k,k*48,k*96,None,ink,.9)
    if sheet == 35:
        for j in r.liners:
            w,h=j['blank']
            rect(sx+j['sx']*k,sy-(j['sy']+h)*k,w*k,h*k,'#cbb2e9',ink,.55)
        for ii,caption in enumerate(['B03 liners','Short grain','across 48 in.']):
            label(sx+24*k,sy-74*k-ii*12,caption,10,steel,'b','c')
table(619,325,311,[8,162,268],['SKIN ID','BLANK','QTY'],skin_rows,22.5,10.8)
label(950,310,'Under each niche sill',12.6,ink,'b')
sx,sy,z = 956,271,15
rect(sx,sy-8.5*8,13*z,8.5*8,glass,ink,.8)
for p in pieces('N1','sill'):
    x,y,d,w,h,t = p['box']
    rect(sx+(x-50)*z,sy-t*8,w*z,t*8,'#efbf7a',gold,.75)
rect(sx,sy,13*z,8,frame_tint,teal,.75)
label(sx+6.5*z,sy+14,'13 in. sub-sill rail',10.5,steel,'b','c')
label(sx+6.5*z,sy-86,'Face flat    /    8½ in. gap behind',10.6,steel,'b','c')
callout(619,63,568,90,'CHECK LINERS, SILL SUPPORT AND TOP LIGHT',
        'Turn the niche backs and returns upright. Notch the front 3½ in. of each niche return skin above the 78½ in. spring to meet the B02 liner. Leave the tops open. Check the sill supports, finish height and prop weight before use.',True,11.2)
c.showPage()

# W07. Finished audience elevation and enlarged construction sections.
header(7,'W8   /   Finished alcove faces',
       'The ⅛ in. skin covers the audience side of each rear frame. Line the inside of both returns and the top of each niche sill.',
       'Bare frames on W05    /    Skin IDs on W06')
line(700,63,700,660,rule,.85)
label(36,653,'Audience elevation   /   All three openings',15,ink,'b')
label(36,631,'Looking upstage at the lined recesses. Trim, flowers, casket and platform omitted.',11.6,steel)
green, amber, sky = '#b5ded5', '#f8d399', '#b8d6ee'
wood, woodedge = '#e6dec8', '#736751'
for x,col,caption in [(36,green,'Back skin'),(161,amber,'Return skin'),(302,sky,'Sill skin'),(414,wood,'Timber in section'),(575,hot,'Rear access')]:
    swatch(x,605,col,caption)
# Check all skin IDs against their actual relationship to the frame.
for bay in bays:
    back=pieces(bay,'back',r.skins)
    assert all(p['box'][2]==12.125 and p['box'][5]==.125 for p in back)
    assert all(p['box'][2]==12.25 and p['box'][5]==3.5 for p in pieces(bay,'back') if p['kind']!='sill')
    for face in ('L','R'):
        side,=pieces(bay,face,r.skins)
        sx,sy,sd,sw,sh,st=side['box']
        assert (sd,sw,st)==(.125,.125,12)
        left,_,_,right,_,_=bounds(bay,face)
        assert (sx==right if face=='L' else sx+sw==left)
    if bay!='F':
        shelf,=pieces(bay,'sill',r.skins)
        assert shelf['box'][1]==38.75 and shelf['box'][4]==.125

scale=3.68
X=lambda x:358+(x-126.625)*scale
Y=lambda y:211+y*scale
rect(36,Y(0),644,374,mist)
# Back panels meet edge to edge. The access opening is open through the frame.
for p in pieces('F','back',r.skins):
    x,y,d,w,h,t=p['box']
    rect(X(x),Y(y),w*scale,h*scale,green)
    label(X(x+w/2),Y(65),p['id'],14,teal,'b','c')
for x in (108.625,144.625):
    line(X(x),Y(36),X(x),Y(93),teal,.7,[3,3])
line(X(78.5),Y(0),X(78.5),Y(93),ink,1.1)
line(X(174.75),Y(0),X(174.75),Y(93),ink,1.1)
line(X(78.5),Y(93),X(174.75),Y(93),ink,1.1)
rect(X(108.625),Y(0),36*scale,36*scale,hot,orange,1.1)
label(358,Y(23),'REAR ACCESS',10.6,orange,'b','c')
label(358,Y(17),'≈ 36 × 36',15,ink,'b','c')
label(358,Y(11),'Hold for review',10.8,orange,'b','c')
label(358,Y(47),'Skin joints',11.5,ink,'r','c')
for sign in (-1,1):
    line(358+sign*32,Y(48),358+sign*18*scale,Y(48),teal,.7)
label(358,Y(80),'FUNERARY ALCOVE',12.2,ink,'b','c')
dimension(X(78.5),X(174.75),Y(93)+13,'96¼')
dimension(Y(0),Y(93),X(78.5)-15,'93',True)
for bay in ('N1','N2'):
    a,b=openings[bay]
    left,right=X(a+.125),X(b-.125)
    mid=(left+right)/2
    spring=Y(78.5)
    crown=Y(84.875)
    side=(right-left)/2
    foot=Y(38.875)
    shape=c.beginPath()
    shape.moveTo(left,foot)
    shape.lineTo(left,spring)
    shape.curveTo(left,spring+side*.5523,mid-side*.5523,crown,mid,crown)
    shape.curveTo(mid+side*.5523,crown,right,spring+side*.5523,right,spring)
    shape.lineTo(right,foot)
    shape.close()
    c.saveState()
    c.setFillColor(HexColor(green))
    c.setStrokeColor(HexColor(ink))
    c.drawPath(shape,fill=1,stroke=1)
    c.restoreState()
    rect(left,Y(38.75),right-left,.125*scale,blue,blue,.5)
    label(mid,Y(58),bay+'B',11.6,teal,'b','c')
    label(mid,Y(38.75)-20,bay+'S   /   Sill',10.8,blue,'b','c')
    label(mid,foot-42,'38¾ above stage',10.7,steel,'r','c')
    label(mid,crown+23,'Top light',11.2,ink,'b','c')
    line(mid,crown+18,mid,crown+4,teal,.9)
    poly([(mid,crown+4),(mid-3,crown+10),(mid+3,crown+10)],teal,None)
line(36,Y(0),680,Y(0),ink,1.3)
label(36,190,'STAGE RIGHT',10.6,steel,'b')
label(358,190,'STAGE FLOOR',10.6,steel,'b','c')
label(680,190,'STAGE LEFT',10.6,steel,'b','r')
callout(36,63,644,101,'REAR ACCESS   /   CHECK THE VIEW FROM THE SEATS',
        'Keep the opening clear through the backing and skin. Check the visible jambs, header and masking from the side seats and balcony with the casket in place. The cut list allows no separate liners for these edges. Confirm the concealed route before fitting trim.',True,11.6)

label(720,653,'Plan detail   /   Left corner of each recess',15,ink,'b')
label(720,631,'Mirror at the right edge. D increases from the W8 face toward backstage.',11.6,steel)
k=13.2
X=lambda x:811+x*k
D=lambda d:390+d*k
def planbox(x,d,w,t,fill,stroke=woodedge):
    rect(X(x),D(d),w*k,t*k,fill,stroke,.75)
planbox(-4.5,.125,4.5,3.5,wood)
planbox(-1.5,3.625,1.5,12.125,wood)
planbox(0,12.25,12.5,3.5,wood)
planbox(-4.5,0,4.5,.125,'#93a4ac',steel)
planbox(0,.125,.125,12,amber,gold)
planbox(0,12.125,12.5,.125,green,teal)
label(X(6.25),D(14.0)-4,'3½ in. rear frame',11.5,ink,'b','c')
label(X(6.25),D(15.75)+9,'BACKSTAGE',10.6,steel,'b','c')
label(X(6.25),D(0)-6,'AUDIENCE',10.6,teal,'b','c')
line(X(6.25),D(.15),X(6.25),D(1.65),teal,1.4)
poly([(X(6.25),D(1.85)),(X(6.25)-3.5,D(1.14)),(X(6.25)+3.5,D(1.14))],teal,None)
dimension(D(3.625),D(12.125),766,'8½ clear',True)
for d in (3.625,12.125):
    line(766,D(d),X(-1.5),D(d),steel,.6,[3,2])
def leader(x,y,u,v,t,sub,color):
    line(x,y,u-20,y,color,.85)
    line(u-20,y,u-9,v+3,color,.85)
    label(u,v,t,11.8,color,'b',width=1188-u)
    label(u,v-17,sub,11,steel,width=1188-u)
leader(X(12.5),D(14),1007,573,'Back frame','D 12¼ to 15¾',woodedge)
leader(X(12.5),D(12.1875),1007,532,'⅛ in. rear skin','D 12⅛ to 12¼',teal)
leader(X(.125),D(7.2),1007,481,'⅛ in. return skin','Line the inside face.',gold)
leader(X(0),D(2.3),1007,418,'W8 front frame','3½ in. behind the face skin',steel)
line(720,359,1188,359,rule,.85)
label(720,333,'Vertical section   /   Both niche sills',15,ink,'b')
label(720,311,'Audience at left. Keep the light well open above the niche.',11.6,steel)
k=13.2
D=lambda d:745+d*k
Y=lambda y:219+(y-38.75)*k
def sidebox(d,y,w,h,fill,stroke=woodedge):
    rect(D(d),Y(y),w*k,h*k,fill,stroke,.75)
sidebox(.125,35,3.5,3.75,wood)
sidebox(0,35,.125,3.75,'#93a4ac',steel)
sidebox(3.625,38,8.5,.75,wood)
sidebox(12.125,38,3.5,.75,wood)
sidebox(12.25,38.75,3.5,5,wood)
sidebox(.125,38.75,12,.125,sky,blue)
sidebox(12.125,38.75,.125,5,green,teal)
dimension(D(.125),D(12.125),Y(41.4),'12 in. sill skin')
label((D(3.625)+D(12.125))/2,Y(38)-18,'8½ in. bearer',10.9,steel,'b','c')
leader(D(12.125),Y(42.95),1007,271,'Rear skin','In front of the frame',teal)
leader(D(12.125),Y(38.8125),1007,217,'Sill skin','Over the three bearers',blue)
callout(720,63,468,89,'FIT THE INSIDE FACES',
        'Check that the rear skin meets both return skins. Fit the sill skin between the returns. For the arched tops, match the return notches to the bent liners on B02.',False,11.45)
c.showPage()
c.save()
print(f'W05-07: {len(r.frames)} pieces, {boards} boards, {len(r.skins)} skins, {len(sheets)} sheets.')
