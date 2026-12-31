"""P08, the 2x4 rib schedule for the platform. Executed as recovery.py.

X is positive to house right, D positive downstage from W8. Z starts at
the theatre floor. All dimensions and input data are in inches.
"""
from fractions import Fraction
from pathlib import Path
import json
import math
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

here = Path(__file__).resolve().parent
with (here / 'platform.json').open(encoding='utf-8-sig') as src:
    data = json.load(src)

for name, file in [('r', 'segoeui'), ('b', 'segoeuib'), ('m', 'consola')]:
    pdfmetrics.registerFont(TTFont(name, 'C:/Windows/Fonts/' + file + '.ttf'))

c = canvas.Canvas(str(here / 'recovery.pdf'), pagesize=(1224, 792))
c.setTitle('Liars at a Funeral | Platform rib schedule')
c.setAuthor('Theatre NorthWest | Scenic design by Hans Saefkow')

ink, teal, gold = '#172d41', '#006d6a', '#9d5413'
pale, mist, steel = '#eef5f4', '#f2f5f7', '#466173'
rule, hot, white = '#b5c7cf', '#fff2dc', '#ffffff'
brick, blue, orange = '#983c2b', '#225e9b', '#cb6f24'
support_fill, support_ink = '#ccb9ed', '#5d418a'
tints = {'M': '#abddd6', 'L': '#c6dae9', 'R': '#c6dae9', 'N': '#ffda96'}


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


def header(number, title, subtitle):
    label(40, 753, 'LIARS AT A FUNERAL    /    THEATRE NORTHWEST', 11, teal, 'b')
    label(1184, 753, f'SCENIC CARPENTRY     /     CASKET PLATFORM     /     P{number:02}', 11, teal, 'b', 'r')
    line(40, 742, 1184, 742, teal, 1.6)
    label(40, 704, title, 28, ink, 'b', width=820)
    label(40, 679, subtitle, 12.6, steel, width=1144)
    rect(894, 692, 290, 29, hot)
    label(1039, 701, 'STRUCTURAL REVIEW REQUIRED   /   HOLD CUTS', 11, gold, 'b', 'c')
    line(40, 49, 1184, 49, rule, .75)
    label(40, 27, 'Design by Hans Saefkow   /   Theatre NorthWest   /   16 Dec 2026   /   Shop information from Brad', 10, steel)
    label(1184, 27, 'Concept only    /    No load rating    /    Dimensions in inches    /    Do not scale', 10, steel, 'b', 'r')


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



def number(value, denominator=8):
    f = Fraction(round(value * denominator), denominator)
    if f < 0:
        return '−' + number(-value, denominator)
    whole = int(f)
    if f == whole:
        return str(whole)
    return (f'{whole} ' if whole else '') + str(f-whole)


# The drawing keeps mirrored pairs together. Repack if the frame grid changes.
stock, kerf = 96, .125
ribs = {m['id']: m for m in data['members'] if m['material'] == '2x4'}
assert all(m['kind'] == 'rib' and (m['width'],m['height']) == (1.5,3.5) for m in ribs.values())
assert all(m['bottom'] + m['height'] == data['rise'] - data['top'] for m in ribs.values())
runs = [[f'M1-{i:02}', f'M2-{i:02}'] for i in range(5,8)]
runs += [[f'{wing}-04',f'{wing}-05'] for wing in ('L1','R1')]


def used(board):
    return sum(ribs[key]['blank'] + kerf for key in board)


gross = sum(r['blank'] for r in ribs.values())
minimum = math.ceil((gross+len(ribs)*kerf)/stock)
if sorted(k for row in runs for k in row) != sorted(ribs) or any(used(row)>stock for row in runs):
    runs = []
    for name in sorted(ribs, key=lambda k:-ribs[k]['blank']):
        for row in runs:
            if used(row + [name]) <= stock:
                row.append(name)
                break
        else:
            runs.append([name])

assert sorted(k for row in runs for k in row) == sorted(ribs)
assert all(used(row) <= stock for row in runs)
assert len(runs) >= minimum
total_tail = sum(stock-used(row) for row in runs)
assert total_tail + gross + kerf*len(ribs) == len(runs)*stock


leg_height = data['rise']-data['top']
leg_pitch = leg_height + kerf
from_tails = [math.floor((stock-used(row))/leg_pitch) for row in runs]
legs = sorted(data['legs'],key=lambda j:j['id'])
reused = sum(from_tails)
assert len(legs)==36 and all(j['height']==leg_height==8.25 for j in legs)
assert all(used(row)+n*leg_pitch<=stock for row,n in zip(runs,from_tails))
assert from_tails==[0,0,0,3,3], 'Update the recovery plan on B03.'
per_board=math.floor(stock/leg_pitch)
extra=[legs[i:i+per_board] for i in range(reused,len(legs),per_board)]
assert [len(row) for row in extra]==[11,11,8] and len(runs)+len(extra)==8
assert math.ceil((gross+len(ribs)*kerf+len(legs)*leg_pitch)/stock)==8

def inches(value):
    return number(value,16)+'″'

header(8, 'Platform 2×4s   /   10 ribs and 36 legs',
       'Eight 8 ft boards for the platform. Recover six legs from boards 04 and 05. Allow ⅛″ per crosscut. See B03 for the separate W8 door head.')
label(40, 633, f'Boards 01–05   /   {len(ribs)} ribs and {reused} legs', 17, ink, 'b')
label(40, 611, 'Blue tags match P04. Amber and purple tags match P06. Grey shows the offcut after all cuts.', 11.5, steel)
cut = 0
rect(40, 572, 690, 25, ink)
for x, caption in [(50,'BOARD'), (122,'PIECE AND LENGTH   /   ⅛″ PER CROSSCUT'), (661,'LEFT')]:
    label(x, 580, caption, 10.5, white, 'b')
row_height = 285/len(runs)
scale = 536/stock
for i,row in enumerate(runs):
    y = 572-(i+1)*row_height
    if i%2 == 0:
        rect(40, y, 690, row_height, mist)
    label(50, y+.5*row_height-4, f'{i+1:02}', 11.8, teal, 'b')
    x = 116
    rect(x, y+3, stock*scale, row_height-6, '#cbd8de')
    for k, tag in enumerate(row):
        p = ribs[tag]
        size = p['blank']
        span = size*scale
        rect(x,y+3,span,row_height-6, blue if k%2==0 else '#3974a3')
        label(x+span/2, y+.5*row_height+2, tag, 10, white, 'b', 'c', width=span-2)
        label(x+span/2, y+.5*row_height-10, inches(size)+(' *' if p['fit'] else ''),
              10.7, white, 'r', 'c', width=span-2)
        x += span
        rect(x,y+3,kerf*scale,row_height-6,white)
        x += kerf*scale
    for j in range(from_tails[i]):
        rect(x,y+3,leg_height*scale,row_height-6,'#f29855')
        label(x+leg_height*scale/2, y+.5*row_height+2,legs[cut]['id'],10,ink,'b','c')
        label(x+leg_height*scale/2, y+.5*row_height-10,inches(leg_height),10.7,ink,'r','c')
        cut += 1
        x += leg_height*scale
        rect(x,y+3,kerf*scale,row_height-6,white)
        x += kerf*scale
    label(665, y+.5*row_height-4, inches(stock-used(row)-from_tails[i]*leg_pitch), 11.6, gold, 'b')
line(40, y, 730, y, rule, .75)
assert cut==reused
label(40, 264, 'Each 26¾″ rib offcut yields three 8¼″ legs with 1⅝″ left after kerfs.', 11.5, steel)
label(40, 226, 'Boards 06–08   /   Remaining 30 legs at 8¼″', 17, ink, 'b')
for i,row in enumerate(extra):
    y=177-42*i
    label(50, y+12, f'{len(runs)+i+1:02}', 11.8, teal, 'b')
    rect(116,y,stock*scale,34,'#cbd8de')
    for k,j in enumerate(row):
        x=116+k*leg_pitch*scale
        fill=support_fill if j['role']=='interior' else '#f29855'
        rect(x,y,leg_height*scale,34,fill)
        label(x+leg_height*scale/2,y+13,j['id'],10.8,ink,'b','c')
        rect(x+leg_height*scale,y,kerf*scale,34,white)
        cut+=1
    label(665,y+12,inches(stock-len(row)*leg_pitch),11.6,gold,'b')
assert cut==len(legs)
label(40, 67, 'Keep 29″ from board 08 for F07.   /   D inner posts   /   E edge posts   /   J corner legs',11.5,steel,'b')
line(750, 65, 750, 651, rule, .8)
label(774, 633, 'Inside a frame corner   /   J03', 17, ink, 'b')
paragraph(774, 611, 406, 'Side view along the centre rib. The purple leg sits beside the rib and against the inside face of the plywood rail.', 11.5, steel)
floor, scale = 326, 26
edge, right = 829, 1128
frame, top = data['frame'], data['top']
rib_height = next(iter(ribs.values()))['height']
joint = edge + data['thickness']*scale
deck = floor + leg_height*scale
base, rib = deck - frame*scale, deck - rib_height*scale
leg_end = joint + 1.5*scale
rect(edge-12,floor-5,right-edge+24,5,ink)
rect(edge,deck,right-edge,top*scale,'#abddd6',ink,1)
rect(edge,base,joint-edge,frame*scale,'#68a9a2',teal,1)
rect(joint,rib,right-joint,rib_height*scale,'#d5e6f7',blue,1)
rect(joint,floor,leg_end-joint,leg_height*scale,support_fill,support_ink,1)
label((edge+right)/2, deck+6, '¾″ plywood deck', 11.4, ink, 'b', 'c')
label((edge+joint)/2+4, (deck+base)/2, '¾″ plywood rail', 11.6, ink, 'b', 'c', 90)
label((joint+leg_end)/2+4, (deck+floor)/2, 'J03    /    2×4 corner leg', 12.4, support_ink, 'b', 'c', 90)
label((leg_end+right)/2, rib+48, '2×4 interior rib', 14.2, blue, 'b', 'c')
label((leg_end+right)/2, rib+26, '1½″ wide × 3½″ deep', 12, blue, 'b', 'c')
for v in (floor,base,deck):
    line(786,v,edge,v,steel,.65,[2,2])
dimension(base,deck,792,'5¼″ rail',True,12)
dimension(floor,base,792,'3″ clear',True,11)
for v in (deck,rib,floor):
    line(right,v,right+(48 if v!=rib else 21),v,steel,.65,[2,2])
dimension(rib,deck,right+18,'3½″',True,11.4)
dimension(floor,deck,right+45,'8¼″ leg',True,12.5)
line(leg_end+1,base,right,base,rule,.8,[4,3])
dimension(base,rib,leg_end+36,'1¾″',True,11.4)
label(leg_end+51,base+19,'Below rib',11.5,steel,'b')
label((leg_end+right)/2, floor+8,'Stage floor',11.5,steel,'b','c')
label(774, 286, 'All 19 J legs   /   floor to underside of deck', 14.5, ink, 'b')
paragraph(774, 264, 403, 'Seat each leg inside its frame corner. The 3½″ side meets the cross member and the 1½″ side meets the rib or rim running downstage. See P06 for all locations.', 11.7, steel, 16.8)
callout(774, 65, 410, 130, 'HOLD THE LEG ORDER',
        'All post lengths assume the 9 in. trial rise. Confirm height, grade, blocking, attachments and bracing with the structural reviewer before cutting. Check the occupied casket, actors and movement.', True)
c.showPage()
c.save()
print(f'P08: {len(ribs)} ribs, {len(legs)} legs, {len(runs)+len(extra)} boards total. Tails allow {reused} trial E or D posts.')
