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


edge_height = data['rise']-data['top']
edge_pitch = edge_height + kerf
from_tails = [math.floor((stock-used(row))/edge_pitch) for row in runs]
n_edge = sum(j['role'] in {'edge','post'} for j in data['legs'])
reused = sum(from_tails)
need = n_edge-reused
assert all(used(row)+n*edge_pitch<=stock for row,n in zip(runs,from_tails))
assert 0<reused<=n_edge, 'Check the edge-leg layout on B03.'
assert n_edge==17 and from_tails==[0,0,0,3,3], 'Update the recovery plan on B03.'
shorts=[j for j in data['legs'] if j['role']=='interior']
used_short=sum(j['height']+kerf for j in shorts)
assert len(shorts)==19 and all(j['height']==3 for j in shorts) and used_short==59.375
assert need==11 and need*edge_pitch<=stock

header(8, '2×4 rib layout and frame depths',
       'Five boards for ribs, one more for full-height posts after recovery and one for short supports. Confirm the trial heights, grade and actual kerf.')
label(40, 633, f'{len(runs)} boards   /   8 ft each   /   {len(ribs)} ribs', 17, ink, 'b')
label(40, 611, 'Blue tags match P04. Orange blocks are trial post lengths. Grey shows the remaining offcut.', 11.5, steel)
rect(40, 572, 690, 25, ink)
for x, caption in [(50,'BOARD'), (122,'MEMBER AND LENGTH   /   ⅛ IN. PER CROSSCUT'), (661,'TAIL¹')]:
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
        label(x+span/2, y+.5*row_height-10, number(size)+(' *' if p['fit'] else ''),
              10.7, white, 'r', 'c', width=span-2)
        x += span
        rect(x,y+3,kerf*scale,row_height-6,white)
        x += kerf*scale
    for j in range(from_tails[i]):
        rect(x,y+3,edge_height*scale,row_height-6,'#f29855')
        label(x+edge_height*scale/2, y+.5*row_height+2,'Post',10,ink,'b','c')
        label(x+edge_height*scale/2, y+.5*row_height-10,number(edge_height),10.7,ink,'r','c')
        x += edge_height*scale
        rect(x,y+3,kerf*scale,row_height-6,white)
        x += kerf*scale
    label(665, y+.5*row_height-4, number(stock-used(row)), 11.6, gold, 'b')
line(40, y, 730, y, rule, .75)
label(40, 267, f'{number(gross)} in. ribs   +   {number(kerf*len(ribs))} in. rib kerfs   +   {number(total_tail)} in. tails   =   {len(runs)*stock} in. of stock', 12.1, teal, 'b')
label(40, 247, '¹ Tails before post recovery. Boards 04 and 05 each yield three trial posts with 1⅝ in. remaining.', 11.4, steel)
callout(40, 157, 690, 68, '06   /   FULL-HEIGHT POSTS   E01–13 AND D01–04',
        f'Recover {reused} posts from the rib tails. One 8 ft 2×4 supplies the remaining {need} posts. See B03 for the cut pattern. Allow a second post board if the tails cannot be used. All post and support quantities are provisional.',size=11.2)

label(40, 127, '07   /   Trial short supports   J01–19', 14.2, support_ink, 'b')
rect(40,83,stock*scale,29,mist,steel,.5)
for j in range(len(shorts)):
    rect(40+j*3.125*scale,83,3*scale,29,support_fill,support_ink,.5)
    label(40+(j*3.125+1.5)*scale,93,str(j+1),9.5,ink,'b','c')
label(40+(stock+used_short)*scale/2,92,'36⅝ left',11.5,steel,'b','c')
label(40, 64, 'One additional 8 ft 2×4 yields nineteen 3 in. pieces plus ⅛ in. per crosscut, using 59⅜ in.',11.4,steel)
line(750, 65, 750, 651, rule, .8)
label(774, 633, 'Where a rib meets a rail', 17, ink, 'b')
paragraph(774, 611, 406, 'Section along a centre rib. Both pieces meet the underside of the ¾ in. deck. The plywood rail hangs lower.', 11.5, steel)
base, scale = 348, 34
edge = 859
frame, top = data['frame'], data['top']
rib_height = next(iter(ribs.values()))['height']
step = frame-rib_height
joint = edge + data['thickness']*scale
deck = base + frame*scale
rib = base + step*scale
right = 1139
rect(edge, deck, right-edge, top*scale, '#abddd6', ink, 1)
rect(edge, base, joint-edge, frame*scale, '#68a9a2', teal, 1)
rect(joint, rib, right-joint, rib_height*scale, '#d5e6f7', blue, 1)
label((edge+right)/2, deck+8, '¾ in. plywood deck', 11.4, ink, 'b', 'c')
label((edge+joint)/2+4, (deck+base)/2, '¾ in. plywood rail', 11.6, ink, 'b', 'c', 90)
label((joint+right)/2, rib+66, '2×4 interior rib', 14.2, blue, 'b', 'c')
label((joint+right)/2, rib+43, '1½ wide × 3½ deep', 12, blue, 'b', 'c')
for v in (base, deck):
    line(814, v, edge, v, steel, .65)
dimension(base, deck, 821, '5¼', True, 12)
for v in (deck, rib):
    line(right, v, right+36, v, steel, .65)
dimension(rib, deck, right+30, '3½', True, 12)
line(joint, base, right, base, rule, .8, [4,3])
dimension(base, rib, joint+42, '1¾', True, 11.4)
label(joint+58, base+26, 'Difference below rib', 11.5, steel, 'b')
label(774, 313, 'Check the connection at both ends', 14.5, ink, 'b')
paragraph(774, 289, 403, 'The plywood hangs 1¾ in. below the rib. Each J support sits under the straight frame. The E and D posts reach from the floor to the underside of the deck. See P05–06.', 11.7, steel, 16.8)
callout(774, 65, 410, 130, 'HOLD THE LEG ORDER',
        'All post lengths assume the 9 in. trial rise. Confirm height, grade, blocking, attachments and bracing with the structural reviewer before cutting. Check the occupied casket, actors and movement.', True)
c.showPage()
c.save()
print(f'P08: {len(ribs)} ribs from {len(runs)} boards, {gross} in. gross. Tails allow {reused} trial E or D posts.')
