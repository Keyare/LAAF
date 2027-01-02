"""P04–P07, vector review sheets for the five-sheet theatre platform option.

X is positive to house right, D positive downstage from W8. Z starts at
the theatre floor. All dimensions and input data are in inches.
"""
from collections import Counter
from fractions import Fraction
from pathlib import Path
import json
import math
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
import curve3

here = Path(__file__).resolve().parent
with (here / 'platform.json').open(encoding='utf-8-sig') as src:
    data = json.load(src)

for name, file in [('r', 'segoeui'), ('b', 'segoeuib'), ('m', 'consola')]:
    pdfmetrics.registerFont(TTFont(name, 'C:/Windows/Fonts/' + file + '.ttf'))

c = canvas.Canvas(str(here / 'platform.pdf'), pagesize=(1224, 792))
c.setTitle('Liars at a Funeral | Platform framing study')
c.setAuthor('Theatre NorthWest | Scenic design by Hans Saefkow')

ink, teal, gold = '#172d41', '#006d6a', '#9d5413'
pale, mist, steel = '#eef5f4', '#f2f5f7', '#466173'
rule, hot, white = '#b5c7cf', '#fff2dc', '#ffffff'
brick, blue, orange = '#983c2b', '#225e9b', '#8b5940'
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
                  white if not index else (blue if str(value).startswith('2×4') else ink if j else teal), 'r' if index and j else 'b',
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


def inches(value):
    return number(value)+'″'


parts, legs = data['members'], data['legs']
edges = [j for j in legs if j['role']=='edge']
inside = [j for j in legs if j['role']=='interior']
posts = [j for j in legs if j['role']=='post']
webs = [m for m in parts if m['kind']=='joint']
assert [m['id'] for m in webs]==['CL-01','CL-02']
web = webs[0]  # Longitudinal section through one of two matching parts
assert all(web[k]==webs[1][k] for k in ('length','width','height','bottom','blank'))
assert [m['a'][0] for m in webs]==[-.375,.375]
curve_posts = edges + posts
red, violet = '#b62e53', '#764b97'
post_fill, post_ink = '#ffcc83', '#995413'
edge_fill, support_fill = '#f29855', '#ccb9ed'
support_ink = '#5d418a'
plywood = [p for p in parts if p['material'] == 'plywood' and p not in webs]
ribs = [p for p in parts if p['material'] == '2x4']
assert len(parts) == len(ribs)+len(plywood)+len(webs)
assert all((p['material'] == '2x4') == (p['kind'] == 'rib') for p in parts)
rise, frame, top, thickness = (data[k] for k in ('rise', 'frame', 'top', 'thickness'))
gap = rise - frame - top
assert all((m['width'],m['height']) == (thickness,frame) for m in plywood)
assert all((m['width'],m['height']) == (1.5,3.5) for m in ribs)
assert all(abs(m['bottom'] + m['height'] - (rise-top)) < .001 for m in parts)
assert len(curve_posts)+len(inside)==len(legs)==36
assert (web['width'],web['height'],web['bottom'])==(thickness,rise-top,0)
assert all(j['height']==rise-top==8.25 for j in legs)
assert all(len(j['corner'])==2 for j in inside)
outline = data['outline']
units = {
    'M1': (-48, 48, 0, 48), 'M2': (-48, 48, 48, 96),
    'L1': (-84, -48, 0, 96), 'R1': (48, 84, 0, 96),
    'N1': (-84, 0, 96, 120), 'N2': (0, 84, 96, 120),
}
colors = {'rim': teal, 'rib': blue, 'diagonal': violet, 'joint': red, 'rail': teal}
assert set(units)|{'CL'} == {p['unit'] for p in parts}
assert len(legs) == len({p['id'] for p in legs})
assert len(parts) == len({p['id'] for p in parts})


def clip(points, axis, boundary, sign):
    result = []
    for a, b in zip(points[-1:] + points[:-1], points):
        keep = lambda v: sign * (v[axis] - boundary) >= 0
        if keep(a) != keep(b):
            t = (boundary - a[axis]) / (b[axis] - a[axis])
            result.append(tuple(i + (j-i)*t for i, j in zip(a, b)))
        if keep(b):
            result.append(b)
    return result


def panel(key):
    pts = outline
    for i, edge in enumerate(units[key]):
        pts = clip(pts, i//2, edge, -1 if i%2 else 1)
    return pts


def foot(leg):
    return leg['poly']


def projection(cx, rear, k):
    return lambda x, d: (cx+k*x, rear-k*d)


def draw_frame(project, show_panels=True, show_members=True, leg_markers=False):
    if show_panels:
        for key in units:
            pts = [project(*p) for p in panel(key)]
            fill = {'M': '#eff9f7', 'L': '#eff4fa', 'R': '#eff4fa', 'N': '#fff6e5'}[key[0]]
            poly(pts, fill, rule, .75)
    if show_members:
        for p in parts:
            fill = colors[p['kind']]
            if leg_markers and p not in webs:
                fill = '#b1cdea' if p['material'] == '2x4' else '#617d80'
            poly([project(*v) for v in p['poly']], fill, white, .25)
    poly([project(*v) for v in outline], None, ink, 1)
    for j in legs:
        pts = [project(*v) for v in foot(j)]
        fill, stroke = {'edge':(edge_fill,brick), 'post':(post_fill,post_ink),
                        'interior':(support_fill,support_ink)}[j['role']]
        poly(pts, fill, stroke, .8)


def bullet(x, y, text, col):
    rect(x, y+1, 22, 5, col)
    label(x+30, y, text, 11.2, ink, 'b')


# P04. Individual drawing tags are the last two digits of each member ID.
header(4, 'Platform framing plan   /   Option B',
       'Five-sheet top from P01–02. The curved deck sets the sweep. See P06 for post locations, P07–08 for stock and B01 for the bent skin.')
cx, rear, k = 426, 591, 4.12
plan = projection(cx, rear, k)
draw_frame(plan)
X = lambda x: plan(x, 0)[0]
D = lambda d: plan(0, d)[1]
for x in (-84, -48, -24, 0, 24, 48, 84):
    line(X(x), rear+1, X(x), rear+(45 if abs(x) in (48,84) else 26), rule, .7)
    label(X(x), rear+6, inches(x), 9.5, teal, 'b', 'c')
for a, b in [(-84, -48), (-48, 48), (48, 84)]:
    dimension(X(a), X(b), rear+43, inches(b-a))
for x in range(-48, 48, 24):
    dimension(X(x), X(x+24), rear+23, '24″', size=9.6)
label(X(-66), rear+24, 'STAGE RIGHT', 10, teal, 'b', 'c')
label(X(66), rear+24, 'STAGE LEFT', 10, teal, 'b', 'c')
label(cx, 655, '168″ OVERALL    /    W8 FACE    /    MEASURE DOWNSTAGE FROM HERE', 11.5, ink, 'b', 'c')
for d in range(0, 97, 24):
    start = X(-84) if d <= 63 else X(min(v[0] for v in outline if v[1] <= d+2 and v[1] >= d-2))
    line(X(-84)-14, D(d), start-1, D(d), rule, .8, [2, 2])
    label(X(-84)-18, D(d)-3.5, inches(d), 10.8, steel, 'b', 'r')
for d in (0, 48, 96):
    line(X(84)+2, D(d), X(84)+23, D(d), rule, .8)
for d in (0, 48):
    dimension(D(d), D(d+48), X(84)+20, '48″', True)

for key, x, d in [('M1', -12, 24), ('M2', -12, 72), ('L1', -68, 39), ('R1', 68, 39),
                  ('N1', -39, 101.2), ('N2', 39, 101.2)]:
    w = 23 if key[0] == 'N' else 41
    h = 14 if key[0] == 'N' else 22
    rect(X(x)-w/2, D(d)-h/2, w, h, tints[key[0]])
    label(X(x), D(d)-h*.24, key, 11 if h == 14 else 14, ink, 'b', 'c')
for part in parts:
    key = part['unit']
    suffix = part['id'].split('-')[-1]
    (a, b), (u, v) = part['a'], part['b']
    x, d = (a+u)/2, (b+v)/2
    sign = 1 if x > 0 else -1
    col = colors[part['kind']]
    tx, td = x, d
    if key.startswith('M'):
        if part['kind'] == 'rail':
            tx, td = 8, d+(2.7 if d % 48 < 24 else -2.7)
        else:
            tx = x+(-3 if x == 47.625 else 3)
            td -= 8
    elif part['kind'] == 'diagonal':
        tx, td = x-6*sign, d-4
        line(X(x), D(d), X(tx), D(td), violet, .8)
    elif part in webs:
        tx, td = sign*8, 104
        line(X(x), D(d), X(tx), D(td), red, .8)
        label(X(tx), D(td)-3.5, part['id'], 10, red, 'b', 'l' if sign>0 else 'r')
        continue
    elif key.startswith('N'):
        tx, td = 21*sign, d+2.6
    elif abs(b-v) > abs(a-u):
        tx = x + sign*(3 if abs(x) < 65 else -3)
        td = 15
    else:
        td += 2.6 if d < 1 else -2.6
    rect(X(tx)-8, D(td)-6.2, 16, 12.4, white)
    label(X(tx), D(td)-3.5, suffix, 10, col, 'b', 'c')
label(cx, 72, 'CENTRELINE    /    DOWNSTAGE', 10.5, teal, 'b', 'c')
label(40, 72, f'Depth at centre ≈ {inches(curve3.h)}', 11, steel, 'b')
label(796, 72, 'Curve stations on P01', 11, steel, 'b', 'r')

line(817, 66, 817, 653, rule, .85)
label(839, 630, 'Find a member', 17, ink, 'b')
paragraph(839, 608, 342, 'Match each unit to its two-digit tag. For example, 05 on M1 is M1-05. Both centre units use the same pattern.', 11.5, steel)
for index, (caption, color) in enumerate([('¾″ × 5¼″ straight plywood frame', teal), ('2×4 ribs on edge   /   actual 1½″ × 3½″', blue), ('¾″ × 5¼″ plywood diagonals', violet), ('Two ¾″ × 8¼″ webs at the centre joint', red), ('17 edge and inner posts   /   8¼″', edge_fill), ('19 inside corner legs   /   8¼″', support_fill)]):
    bullet(839, 560-index*16, caption, color)
line(839, 471, 1184, 471, rule, .75)
label(839, 447, 'Centre units   /   M1 and M2', 14, ink, 'b')
paragraph(839, 427, 340, 'Each 96″ × 48″ top has two long rails, two ends and three ribs. Centre one rib on the centreline and one 24″ to either side.')
label(839, 360, 'Wings   /   L1 and R1', 14, ink, 'b')
paragraph(839, 340, 340, 'Ribs at 24″ and 48″ from W8. Fit the diagonal to the rails. Scribe both rails at each wing and nose junction to the actual trace. See P07 for tip details.')
label(839, 273, 'Nose   /   N1 and N2', 14, ink, 'b')
paragraph(839, 253, 340, 'No curved rim or ribs. Run CL-01 under N1 and CL-02 under N2, side by side to E07. The ⅛″ skin wraps the plywood edge and narrow post faces.')
callout(839, 66, 345, 122, 'PIVOTS   /   LAYOUT ESTIMATE ONLY',
        f'Side arcs have a {inches(curve3.r)} radius. Place their centres {inches(curve3.a)} either side of centreline, {inches(curve3.s)} downstage of W8. The nose radius is {inches(curve3.R)}. Its centre is on centreline {inches(-curve3.c)} upstage of W8. See G01–02. The original trace controls the cut.', True)
c.showPage()


# P05. The vertical separations in the exploded view are illustrative.
header(5, 'Deck, frame and support layers',
       'The exploded view separates the parts. The sections at right show where they meet with the 9 in. trial rise. Confirm actual height and floor levels.')


def axon(x, d, z):
    return 488 + 3.22*(.866*x - .5*d), 3.22*(-.16*x - .277*d + .946*z)


def prism(pts, baseline, h, lid, side, edge=ink, pen=.45):
    base, cap = [], []
    for x, d in pts:
        for target, z in [(base, 0), (cap, h)]:
            u, v = axon(x, d, z)
            target.append((u, baseline+v))
    # Store the visible sides separately so the long rails don’t hide nearer ribs.
    area = sum(a*v-b*u for (a,b),(u,v) in zip(pts, pts[1:]+pts[:1]))
    for i, (x, d) in enumerate(pts):
        u, v = pts[i-1]
        if ((d-v)*.5-(x-u)*.866) * area > 0:
            face = [base[i-1], base[i], cap[i], cap[i-1]]
            if abs(base[i-1][0]-base[i][0]) > .001:
                sides.append((face, side, edge, pen))
    lids.append((cap, lid, edge, pen))


def flush_layer():
    """Draw overlapping vertical faces from back to front, then all top faces.

    The profiles in each layer share a top elevation. Sort on the upper
    edges so the shallower ribs stay aligned with the plywood rails.
    """
    from graphlib import TopologicalSorter

    def height(face, x):
        (l, a), (r, b) = face[2:]
        return a + (b-a)*(x-l)/(r-l)

    order = TopologicalSorter()
    for i, (a, *_) in enumerate(sides):
        order.add(i)
        x1, x2 = sorted(point[0] for point in a[:2])
        for j in range(i):
            b = sides[j][0]
            u1, u2 = sorted(point[0] for point in b[:2])
            start, end = max(x1, u1), min(x2, u2)
            if end-start < .001:
                continue
            x = (start + end)/2
            if height(a, x) < height(b, x):
                order.add(i, j)
            else:
                order.add(j, i)
    for i in order.static_order():
        poly(*sides[i])
    for lid in lids:
        poly(*lid)
    sides.clear()
    lids.clear()


sides, lids = [], []
lower, middle, upper = 204, 392, 599
floor = [axon(x, d, 0) for x, d in outline]
poly([(x, lower+y) for x,y in floor], mist, rule, .9)
for a, b in [((-48,0),(-48,96)), ((48,0),(48,96)), ((-84,48),(84,48)),
             ((-64,96),(64,96)), ((0,96),(0,114.3))]:
    x, y = axon(*a, 0)
    u, v = axon(*b, 0)
    line(x, lower+y, u, lower+v, rule, .8, [4, 3])
for x, d in ((-84,0), (84,0), (84,62.9), (0,114.34)):
    u, v = axon(x, d, 0)
    line(u, lower+v, u, upper+v, '#b0c3c7', .65, [4, 4])
for j in legs:
    if j['role']=='post':
        prism(foot(j), lower, j['height'], post_fill, '#df993f', post_ink, .6)
    elif j['role']=='edge':
        prism(foot(j), lower, j['height'], edge_fill, '#d58143', brick, .6)
    else:
        prism(foot(j), lower, j['height'], support_fill, '#9b86c5', support_ink, .6)
flush_layer()
shades = {teal:'#408e88', blue:'#6395c0', violet:'#9778b5', red:'#e57c97'}
for p in parts:
    color = colors[p['kind']]
    up = axon(0, 0, p['bottom'] - gap)[1]
    prism(p['poly'], middle+up, p['height'], white, shades[color], color, .65)
flush_layer()
for key in units:
    prism(panel(key), upper, top, tints[key[0]], steel, ink, .85)
flush_layer()
for key, x, d in [('M1',0,24), ('M2',0,72), ('L1',-66,40), ('R1',66,40),
                  ('N1',-24,103), ('N2',24,103)]:
    u, v = axon(x, d, top)
    label(u, upper+v-4, key, 13 if key[0] != 'N' else 11, ink, 'b', 'c', -10)
for y, n, title, caption in [
    (641, '01', 'Top panels', 'Six pieces   /   P01–02'),
    (442, '02', 'Frame', f'{len(plywood)+len(webs)} ply   /   {len(ribs)} ribs   /   P04'),
    (247, '03', 'Legs   /   P06', f'{len(legs)} legs at 8¼″'),
]:
    rect(40, y-5, 26, 22, pale)
    label(53, y+1, n, 11.5, teal, 'b', 'c')
    label(75, y, title, 14.5, ink, 'b')
    label(40, y-22, caption, 11.5, steel)
label(40, 72, 'Exploded view   /   Stage floor shown in grey', 11, steel, 'b')
label(734, 72, 'Fascia omitted for clarity', 11, steel, 'b', 'r')
line(752, 65, 752, 655, rule, .8)

# Sections share a datum at the stage and a common top at the 9 in. trial rise.
def section_guide(base, scale, along):
    x = 838
    def h(q): return base+scale*q
    width = (thickness + web['length'] + 3.5 if along else 13)*scale
    rect(x, h(rise-top), width, top*scale, tints['M'], ink)
    rect(x-15, base-5, width+30, 5, ink)
    for y in (base,h(rise)):
        line(x-33, y, x-1, y, steel, .75)
    dimension(base,h(rise),x-28, inches(rise)+' trial', True)
    if along:
        a = x+width-3.5*scale
        rect(a, base, 3.5*scale, (rise-top)*scale, edge_fill, brick, 1)
        rect(x,h(gap),thickness*scale,frame*scale,'#68a9a2',teal)
        rect(x+thickness*scale,base,web['length']*scale,(rise-top)*scale,'#f6d8df',red)
        label(x+26,h(4.8),'CL-01   /   CL-02 behind',12,red,'b')
        label(x+26,h(3.2),f'{inches(web["length"])} between faces',11,ink)
        label(a+1.75*scale,h(3.8),'E07',12,ink,'b','c')
        line(x+.375*scale,h(5.5),x+.375*scale,h(rise)+15,teal,.9)
        label(x-3,h(rise)+20,'Straight rail',11,teal,'b')
        rect(x+width,base,.125*scale,rise*scale,teal)
        line(x+width,h(6),x+width+10,h(6),teal,1)
        label(x+width+15,h(6)-4,'⅛″ skin',11,teal,'b')
        label(x+width,h(rise)+20,'¾″ top',11,ink,'b','r')
    else:
        a = x+width/2
        for i,fill in enumerate(('#f6d8df','#edbdc9')):
            rect(a+(i-1)*thickness*scale,base,thickness*scale,(rise-top)*scale,fill,red)
            label(a+(i-.5)*thickness*scale+3.6,base+1.15*scale,webs[i]['id'],10,red,'b','l',90)
        line(a,h(rise-top),a,h(rise)+4,ink,1.6)
        for q, title, start in [(rise-top/2,'Deck seam',a),
                                (4.5,'2 × ¾″ webs',a+thickness*scale),
                                (0,'Stage floor',x+width+15)]:
            line(start,h(q),1092,h(q),ink,.75)
            label(1099,h(q)-4,title,11.3,ink,'b')
        label(x+35,h(rise-top)-21,'N1',12,teal,'b')
        label(x+width-50,h(rise-top)-21,'N2',12,teal,'b')

label(776,637,'Across the centre joint   /   N1 and N2',16.5,ink,'b')
paragraph(776,615,404,'Each panel has ¾″ nominal bearing. The webs meet under the seam. Confirm screw access, edge distances and load transfer.',11.5,steel)
section_guide(418,17.5,False)
label(776,386,'9″ − ¾″ = 8¼″    /    Floor to deck underside',12.5,red,'b')
line(776,369,1184,369,rule,.75)
label(776,344,'Along the centre joint   /   Rail to E07',16.5,ink,'b')
section_guide(164,15,True)
label(776,134,'3″ clear below the rail    /    All legs reach the deck',12.5,teal,'b')
callout(776,65,408,56,'HOLD CUTS   /   TRIAL HEIGHTS ONLY',
        'Confirm rise, bearing, attachments and bracing before use.',True)
c.showPage()


# P06. The two tables show the same floor-to-deck height.
header(6, 'Platform legs   /   Option B',
       'All 36 legs reach the ¾″ deck underside. Boxes mark the five fascia seams. Check screw access before fitting tops and wraps. See P08.')
cx, rear, k = 382, 594, 3.49
plan = projection(cx, rear, k)
draw_frame(plan, leg_markers=True)
label(cx, 649, 'W8    /    MEASURE DOWNSTAGE FROM THIS FACE', 11.5, teal, 'b', 'c')
for x in (-48, -24, 0, 24, 48):
    line(X(x), rear+3, X(x), rear+16, rule, .75)
    label(X(x), rear+21, inches(x) if x else 'Centreline', 10.8, steel, 'b', 'c')
for d in (0, 48, 96):
    line(X(84)+6, D(d), X(84)+16, D(d), rule, .85)
    label(X(84)+20, D(d)-3.8, inches(d), 10.6, steel, 'b')
for j in legs:
    x, d = j['x'], j['d']
    u, v = plan(x, d)
    edge = j['role']=='edge'
    if edge:
        # Splay the leaders radially to keep neighbouring tags separated.
        a = math.atan2(d-48,x)
        if d < 59:
            tx, ty = u-math.copysign(34,x), v-17
        else:
            tx, ty = u+31*math.cos(a), v-28*math.sin(a)
    elif j['role']=='post':
        tx, ty = (u-math.copysign(28,x), v+18) if d < 90 else (u+math.copysign(30,x),v)
    else:
        tx, ty = u, v+(-21 if d in (1.5,49.5) else 21)
    color = {'edge':brick,'post':post_ink,'interior':support_ink}[j['role']]
    line(u, v, tx, ty, color, .7)
    seam = j['id'] in data['bends']['jointLegs']
    rect(tx-13.5, ty-7.4, 27, 14.8, hot if seam else white, gold if seam else None, .8)
    label(tx, ty-3.7, j['id'], 10.8, color, 'b', 'c')
    if not j['sideSeats']:
        # A ring marks a floor-restraint review position, not a screw or hole.
        c.saveState()
        c.setLineWidth(1.1)
        c.setStrokeColor(HexColor(red))
        c.circle(u, v, 9, stroke=1, fill=0)
        c.restoreState()
label(40, 164, 'STAGE RIGHT   /   NEGATIVE', 10.4, teal, 'b')
label(721, 164, 'POSITIVE   /   STAGE LEFT', 10.4, teal, 'b', 'r')
assert {j['id'] for j in legs if not j['sideSeats']}=={
    'D02','D03','E02','E03','E04','E05','E06','E08','E09','E10','E11','E12'}
callout(40, 65, 697, 78, 'FLOOR SCREW REVIEW   /   12 RINGS MARK POSTS WITHOUT SIDE CONTACT',
        'D02–03, E02–06 and E08–12 have no side contact. Review floor screws and deck connections for these first. Confirm permitted floor zones, depth, driver access and removal for all 36. No load credit for fascia.', True, 11)
line(758, 66, 758, 653, rule, .8)
label(780, 635, f'{len(edges)} edge posts and {len(posts)} inner posts   /   8¼″', 16.5, brick, 'b')
paragraph(780, 614,404,'Centres to 1/16″. Measure clockwise from the right on this plan to the 1½″ skin face of E or the 3½″ face of D. Fit to the original trace.',11.4,steel)
rows = []
for j in curve_posts:
    zone = ' + '.join(j['sideSeats']) or 'None'
    if j['id']=='E07':
        assert j['sideSeats']==['CL-01','CL-02']
        zone='CL-01 + 02'
    rows.append([j['id'],inches(j['x']),inches(j['d']),f"{j['angle']:.1f}°",zone])
bottom = table(780, 575, 404, [8, 60, 144, 228, 308],
               ['POST','ACROSS','FROM W8','ANGLE','SIDE SEAT'],rows,17.8,10.8)
label(780,230,f'{len(inside)} inside corner legs   /   8¼″',16.5,support_ink,'b')
xs = sorted({j['x'] for j in inside})
rows = []
for d in sorted({j['d'] for j in inside}):
    row = {j['x']:j['id'] for j in inside if j['d']==d}
    rows.append([inches(d)]+[row.get(x,'–') for x in xs])
bottom = table(780,214,404,[5,62,114,166,218,260,308,356],
              ['FROM W8'] + [inches(x) for x in xs],rows,19.5,10.8)
paragraph(780,bottom-18,404,'Positions are leg centres. J legs meet two members. J06 and J10 sit inside M1, J07–09 inside M2. A side seat shows timber contact only. Verify screws and restraint separately.',11.3,steel,15)
c.showPage()


# P07. Geometry-only nesting. Use complete 96 in. rips as-is, otherwise
# charge one kerf per crosscut. Only P02's rectangular offcuts are credited.
remaining = plywood
kerf = .125
full = 96
strip = 30.875
sources = [('Wing', 2, full, 11.875), ('Nose', 1, full, 10.75),
           ('Ends', 1, strip, 18.5)]
yield_count = lambda width: math.floor(width / (frame+kerf))
# Two adjacent height rips in the first nose end. The other end
# remains available to yield short rails. Count each saw pass.
assert sum(m['height']+kerf for m in webs)<=18.5
assert all(m['blank']+kerf<=strip for m in webs)
supply = Counter()
for source, qty, length, width in sources:
    supply[length] += qty * yield_count(width)
bins = [[length, length, []] for length in sorted(supply) for _ in range(supply[length])]
for part in sorted(remaining, key=lambda p: -p['blank']):
    length = part['blank']
    assert 0 < length <= full
    for item in bins:
        if item[1] >= length+kerf or (not item[2] and item[1] == length):
            break
    else:
        item = [full, full, []]
        bins.append(item)
    item[1] -= length if not item[2] and item[1] == length else length+kerf
    item[2].append(length)
    assert item[1] >= 0

used = [b for b in bins if b[2]]
assert Counter(m['blank'] for m in remaining) == Counter(p for b in used for p in b[2])
patterns = Counter((length, tuple(row), tail) for length, tail, row in used)
longs = sum(b[0] == full for b in used)
shorts = len(used)-longs
new = max(0, longs - supply[full])
per_sheet = yield_count(48)
additional = math.ceil(new/per_sheet)
total_blanks = sum(m['blank'] for m in plywood)

assert (longs,shorts,new,additional)==(14,2,8,1)
header(7, 'Frame blanks and plywood yield',
       f'{len(plywood)} plywood frame pieces use ¾ × 5¼ in. strips. Both centre webs use one nose drop. See P08 for the {len(ribs)} nominal 2×4 ribs.')
label(40, 631, 'Member lengths by unit', 17, ink, 'b')
label(40, 608, 'Read each column once for each unit in its heading. All lengths are inches.', 11.5, steel)
groups = [('M1','M2'), ('L1','R1'), ('N1','N2')]
by_unit = {u: [p for p in parts if p['unit'] == u] for u in units}
for a,b in groups:
    assert [(p['kind'], p['blank'], p['fit']) for p in by_unit[a]] == [
        (p['kind'], p['blank'], p['fit']) for p in by_unit[b]], 'Update the paired unit schedule'


def blank_name(p):
    mark = ' *' if p['fit'] else ''
    name = '2×4 rib' if p['material'] == '2x4' else p['kind'].capitalize()
    return name+'   '+inches(p['blank'])+mark


headers = ['TAG'] + [a+'  /  '+b for a,b in groups]
rows = []
for idx in range(max(len(val) for val in by_unit.values())):
    row = [f'{idx+1:02}']
    for a,b in groups:
        seq = by_unit[a]
        if idx < len(seq):
            assert seq[idx]['id'] == f'{a}-{idx+1:02}'
        row.append(blank_name(seq[idx]) if idx < len(seq) else '—')
    rows.append(row)
rows.append(['EACH'] + [('1 piece' if len(by_unit[a]) == 1 else f'{len(by_unit[a])} pieces') for a,b in groups])
yp = table(40, 588, 528, [10, 82, 242, 395], headers, rows, 22.5)
paragraph(40, yp-22, 526, '* Fitting blank. Allow 1 in. beyond the full projected length and round up to the next ¼ in. Fit angled cuts on the template before assembly.', 11.6, steel)
diag = next(p for p in parts if p['kind']=='diagonal')
a,b = diag['a'],diag['b']
ang = math.degrees(math.atan2(abs(b[1]-a[1]),abs(b[0]-a[0])))
label(40, 292, '07   /   Mirrored wing diagonals', 13.8, violet, 'b')
paragraph(40, 272, 526, f'From centreline, mark {inches(abs(a[0]))} across at {inches(a[1])} downstage of W8 and {inches(abs(b[0]))} across at {inches(b[1])} downstage. Join the marks on each wing. Plan angles are {90-ang:.2f}° at the side and {ang:.2f}° at the front rail.', 11.4)
label(40, 216, f'CL-01 and CL-02   /   Two ¾ × 8¼ × {number(web["blank"])} in. blanks *', 13.8, red, 'b')
paragraph(40, 196, 526, 'On one 30⅞″ × 18½″ nose end, allow 16¾″ across two rips including kerfs. Fit each to the rail and E07. See P05.', 11.4)
callout(40, 66, 528, 100, 'REVIEW THE RECOVERED STOCK',
        'Allow ⅛ in. per rip. The wing drops on P02 yield four full strips and the nose rip two more with no margin for trimming. The second nose end supplies the two short rails. Check grade, grain, edges and actual sizes.', True)

line(588, 66, 588, 654, rule, .8)
label(610, 631, 'Plywood only   /   5¼ in. rips', 17, ink, 'b')
label(610, 608, 'Repeat each row by quantity. Full 96 in. rips stay whole. Other crosscuts use ⅛ in.', 11.5, steel)
rows = [[inches(stock), qty, '   +   '.join(map(inches, row)), inches(tail)]
        for (stock, row, tail), qty in patterns.items()]
yp = table(610, 588, 574, [10, 95, 154, 500],
           ['STOCK', 'QTY', 'BLANKS FROM EACH STRIP', 'LEFT'], rows, min(26, 278/(len(rows)+1)))
label(610, yp-21, f'{longs} full strips   +   {shorts} short strips    /    {number(total_blanks)} linear in. of blanks', 12.5, teal, 'b')
# Enlarged tip of the right pair. Use the measured rail polygons,
# including the intermediate point near the shoulder transition.
assert yp-21 > 375
right_rails=[next(p for p in parts if p['id']==key) for key in ('R1-06','N2-01')]
tip_x=lambda x:610+40*(x-61)
tip_y=lambda d:328-40*(d-96)
for i,q in enumerate(right_rails):
    cut=[(max(61,x),d) for x,d in q['poly']]
    poly([(tip_x(x),tip_y(d)) for x,d in cut], [pale,'#fff6e5'][i], teal,.95)
    label(619,tip_y(q['a'][1])-4,q['id'],11.3,teal,'b')
for p in (right_rails[0]['poly'][1],right_rails[1]['poly'][1],right_rails[1]['poly'][-2]):
    x,d=p
    line(tip_x(x),tip_y(d),799,tip_y(d),steel,.75,[2,2])
    label(805,tip_y(d)-3.6,f'{inches(x)} at {inches(d)}',10.7,ink,'b')
label(931,352,'Tip scribe   /   Both sides',13.5,teal,'b')
paragraph(931,333,252,'Read across from centreline, then downstage from W8. Mirror for L1 / N1. Fit all four ends to the original trace.',11.2,steel,15)
label(610, 270, f'{new} new 96 in. strips after P02 recovery', 15, ink, 'b')
scale = 237/48
take = min(new,per_sheet)
for i in range(take):
    rect(610+i*(frame+kerf)*scale, 214, frame*scale, 39, '#80bbae', teal, .5)
left = (frame+kerf)*take
rect(610+left*scale, 214, (48-left)*scale, 39, mist, steel, .5)
label(610, 191, f'48 in. wide   /   {take} rips + {number(48-left)} in. left', 11.4, steel)
paragraph(865, 246, 319, f'Allow one more 48 × 96 sheet for the frame. A sheet can yield {per_sheet} rips. Keep the long grain along the 96 in. edge. Save the uncut remainder for later use.', 11.6)
callout(610, 66, 574, 100, 'PLATFORM MATERIALS   /   CHECK THE SHEET COUNT',
        f'The five top sheets plus the frame need {5+additional} sheets of ¾ in. plywood if the P02 drops are usable. P08 and B03 cover the rib and support estimates. Allow separately for blocking and bracing.')
c.showPage()
c.save()
print(f'P04-07: {len(parts)} frame profiles, {len(legs)} sample positions, {new} new 96 in. rips.')
