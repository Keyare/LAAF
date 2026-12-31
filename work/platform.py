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


def number(value, denominator=8):
    f = Fraction(round(value * denominator), denominator)
    if f < 0:
        return '−' + number(-value, denominator)
    whole = int(f)
    if f == whole:
        return str(whole)
    return (f'{whole} ' if whole else '') + str(f-whole)


parts, legs = data['members'], data['legs']
edges = [j for j in legs if j['role']=='edge']
inside = [j for j in legs if j['role']=='interior']
edge_fill, support_fill = '#f29855', '#ccb9ed'
support_ink = '#5d418a'
plywood = [p for p in parts if p['material'] == 'plywood']
ribs = [p for p in parts if p['material'] == '2x4']
assert len(parts) == len(ribs)+len(plywood)
assert all((p['material'] == '2x4') == (p['kind'] == 'rib') for p in parts)
rise, frame, top, thickness = (data[k] for k in ('rise', 'frame', 'top', 'thickness'))
gap = rise - frame - top
assert all((m['width'],m['height']) == (thickness,frame) for m in plywood)
assert all((m['width'],m['height']) == (1.5,3.5) for m in ribs)
assert all(abs(m['bottom'] + m['height'] - (rise-top)) < .001 for m in parts)
assert len(edges)+len(inside)==len(legs)
assert all(j['height']==rise-top for j in edges)
assert all(j['height']==gap for j in inside)
outline = data['outline']
units = {
    'M1': (-48, 48, 0, 48), 'M2': (-48, 48, 48, 96),
    'L1': (-84, -48, 0, 96), 'R1': (48, 84, 0, 96),
    'N1': (-84, 0, 96, 120), 'N2': (0, 84, 96, 120),
}
colors = {'rim': teal, 'rib': blue, 'chord': orange, 'rail': teal}
assert set(units) == {p['unit'] for p in parts}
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
            if leg_markers:
                fill = '#b1cdea' if p['material'] == '2x4' else '#617d80'
            poly([project(*v) for v in p['poly']], fill, white, .25)
    poly([project(*v) for v in outline], None, ink, 1)
    for j in legs if leg_markers else edges:
        pts = [project(*v) for v in foot(j)]
        edge = j['role']=='edge'
        poly(pts, edge_fill if edge else support_fill, brick if edge else support_ink, .8)


def bullet(x, y, text, col):
    rect(x, y+1, 22, 5, col)
    label(x+30, y, text, 11.2, ink, 'b')


# P04. Individual drawing tags are the last two digits of each member ID.
header(4, 'Platform framing plan',
       'Five-sheet top option from P01–02. The inset frame leaves room for full-height perimeter legs. See P06 for leg IDs and B01 for the continuous wrap.')
cx, rear, k = 426, 591, 4.12
plan = projection(cx, rear, k)
draw_frame(plan)
X = lambda x: plan(x, 0)[0]
D = lambda d: plan(0, d)[1]
for x in (-84, -48, -32, -16, 0, 16, 32, 48, 84):
    line(X(x), rear+1, X(x), rear+(45 if abs(x) in (48,84) else 26), rule, .7)
    label(X(x), rear+6, number(x), 9.5, teal, 'b', 'c')
for a, b in [(-84, -48), (-48, 48), (48, 84)]:
    dimension(X(a), X(b), rear+43, str(b-a))
for x in range(-48, 48, 16):
    dimension(X(x), X(x+16), rear+23, '16', size=9.6)
label(X(-66), rear+24, 'STAGE RIGHT', 10, teal, 'b', 'c')
label(X(66), rear+24, 'STAGE LEFT', 10, teal, 'b', 'c')
label(cx, 655, '168 OVERALL    /    W8 FACE    /    D = 0', 11.5, ink, 'b', 'c')
for d in range(0, 97, 16):
    start = X(-84) if d <= 63 else X(min(v[0] for v in outline if v[1] <= d+2 and v[1] >= d-2))
    line(X(-84)-14, D(d), start-1, D(d), rule, .8, [2, 2])
    label(X(-84)-18, D(d)-3.5, str(d), 10.8, steel, 'b', 'r')
label(X(-84)-18, D(0)+17, 'D', 11, teal, 'b', 'r')
for d in (0, 48, 96):
    line(X(84)+2, D(d), X(84)+23, D(d), rule, .8)
for d in (0, 48):
    dimension(D(d), D(d+48), X(84)+20, '48', True)

for key, x, d in [('M1', -8, 24), ('M2', -8, 72), ('L1', -68, 39), ('R1', 68, 39),
                  ('N1', -40, 102), ('N2', 40, 102)]:
    w = 23 if key[0] == 'N' else 41
    h = 14 if key[0] == 'N' else 22
    rect(X(x)-w/2, D(d)-h/2, w, h, tints[key[0]])
    label(X(x), D(d)-h*.24, key, 11 if h == 15 else 14, ink, 'b', 'c')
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
    elif part['kind'] == 'chord':
        vx, vd = abs(u-a), abs(v-b)
        scale = 6/math.hypot(vx, vd)
        tx, td = x+sign*vd*scale, d+vx*scale
        line(X(x), D(d), X(tx), D(td), gold, .6)
    elif key.startswith('N'):
        if part['kind'] == 'rail':
            tx, td = 24*sign, d+2.6
        else:
            tx = x + sign*2.65
            if abs(x) >= 47:
                tx = x-sign*2.65
    elif abs(b-v) > abs(a-u):
        tx = x + sign*(3 if abs(x) < 65 else -3)
        td = 22
    else:
        td += 2.6 if d < 1 else -2.6
    rect(X(tx)-8, D(td)-6.2, 16, 12.4, white)
    label(X(tx), D(td)-3.5, suffix, 10, col, 'b', 'c')
label(cx, 72, 'CENTRELINE    /    DOWNSTAGE', 10.5, teal, 'b', 'c')
label(40, 72, 'D ≈ 114 3/8 at centre', 11, steel, 'b')
label(796, 72, 'Curve stations on P01', 11, steel, 'b', 'r')

line(817, 66, 817, 653, rule, .85)
label(839, 630, 'Find a member', 17, ink, 'b')
paragraph(839, 608, 342, 'Combine the unit and two-digit tag. For example, 05 on M1 identifies M1-05. The same numbers repeat on its companion unit.', 11.5, steel)
for index, (caption, color) in enumerate([('¾ × 5¼ plywood rims and rails', teal), ('2×4 ribs on edge   /   actual 1½ × 3½', blue), ('¾ × 5¼ inset chords behind the legs', orange), ('2×4 edge legs up to the deck', edge_fill)]):
    bullet(839, 554-index*19, caption, color)
line(839, 486, 1184, 486, rule, .75)
label(839, 461, 'Centre units   /   M1 and M2', 14, ink, 'b')
paragraph(839, 440, 340, 'Each full 96 × 48 top has two continuous rails, two ends and five ribs between the rails. Rib centres are at X = −32, −16, 0, 16 and 32 from centreline.')
label(839, 367, 'Wings   /   L1 and R1', 14, ink, 'b')
paragraph(839, 346, 340, 'Ribs run across each wing at D = 16, 32, 48, 64 and 80 from W8. Fit the inset rim to the inner faces of the perimeter legs. Check contact against the template.')
label(839, 273, 'Nose   /   N1 and N2', 14, ink, 'b')
paragraph(839, 252, 340, 'The two halves meet at centreline. The deck projects past the inset chords to cover the legs. The bent skin follows the plywood edge and outer leg faces.')
callout(839, 66, 345, 122, 'PIVOTS   /   LAYOUT ESTIMATE ONLY',
        'C01 and C03 are at X ±47, D 62.924, radius 37. C02 is at X 0, D −6.467, radius 120.810. See G01–02 for the three arcs. The original trace controls the top edge. Confirm the template and joint support.', True)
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
    if j['role']=='edge':
        prism(foot(j), lower, j['height'], edge_fill, '#d58143', brick, .6)
    else:
        prism(foot(j), lower, j['height'], support_fill, '#9b86c5', support_ink, .6)
flush_layer()
shades = {teal:'#408e88', blue:'#6395c0', orange:'#bc8a64'}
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
    (442, '02', 'Frame', f'{len(plywood)} edges   /   {len(ribs)} ribs   /   P04'),
    (247, '03', 'Legs   /   P06', f'{len(edges)} edge   +   {len(inside)} interior'),
]:
    rect(40, y-5, 26, 22, pale)
    label(53, y+1, n, 11.5, teal, 'b', 'c')
    label(75, y, title, 14.5, ink, 'b')
    label(40, y-22, caption, 11.5, steel)
label(40, 72, 'Exploded view   /   Stage floor shown in grey', 11, steel, 'b')
label(734, 72, 'Fascia omitted for clarity', 11, steel, 'b', 'r')
line(752, 65, 752, 655, rule, .8)

def section_guide(base, scale, edge):
    # View across the rim. The plywood rail is on the inside of the E leg.
    x = 852
    def h(q): return base+scale*q
    width = 10*scale
    rect(x, h(rise-top), width, top*scale, tints['M'], ink)
    rect(x-15, base-6, width+28, 6, ink)
    for y in (base,h(rise)):
        line(x-38, y, x-1, y, steel, .75)
    dimension(base,h(rise),x-33, number(rise)+' in. trial', True)
    if edge:
        a = x+width-1.5*scale
        rect(a, base, 1.5*scale, (rise-top)*scale, edge_fill, brick, 1)
        rect(a-thickness*scale,h(gap),thickness*scale,frame*scale,'#68a9a2',teal)
        rect(x+width,base,.125*scale,rise*scale,brick)
        for q, title, start in [(rise-top/2,'¾ in. deck',x+width+.125*scale),
                                (6.5,'⅛ in. bent skin',x+width+.125*scale),
                                (3.7,'2×4 edge leg',a+.75*scale)]:
            line(start,h(q),1041,h(q),ink,.75)
            label(1049,h(q)-4,title,11.3,ink,'b')
        label(1049,base+13,'Stage floor',11.2,steel)
        line(x+49,h(gap+frame/2),a-thickness*scale,h(gap+frame/2),steel,.75)
        label(x+6,h(gap+frame/2)+8,'5¼ in. inset rim',11,teal,'b')
        label(x+6,h(gap+frame/2)-14,'¾ in. plywood',11,steel)
    else:
        a = x+width/2
        for i in (-1,0):
            rect(a+i*thickness*scale,h(gap),thickness*scale,frame*scale,'#68a9a2',teal)
        rect(a-.75*scale, base, 1.5*scale, gap*scale, support_fill, support_ink,1)
        line(a,base,a,h(rise)+6,steel,.6,[4,2])
        for q, title, start in [(rise-top/2,'D = 48 seam',x+width),
                                (gap+frame/2,'Paired rails',a+thickness*scale),
                                (gap/2,'Trial support',a+.75*scale)]:
            line(start,h(q),1041,h(q),ink,.75)
            label(1049,h(q)-4,title,11.3,ink,'b')
        label(x+25,h(rise-top)-21,'M1',12,teal,'b')
        label(x+width-40,h(rise-top)-21,'M2',12,teal,'b')

label(776,637,'E   /   Floor to underside of deck',16.5,ink,'b')
paragraph(776,615,404,'The 3½ in. face follows the skin. Attach the back of each leg to the inset frame wherever possible.',11.5,steel)
section_guide(418,17.5,True)
label(776,386,'9 − ¾ = 8¼ in.    /    Full-height perimeter leg',12.5,brick,'b')
line(776,369,1184,369,rule,.75)
label(776,344,'J   /   Interior support under the rails',16.5,ink,'b')
section_guide(166,17.5,False)
label(776,135,'9 − ¾ − 5¼ = 3 in.    /    Space below the frame',12.5,support_ink,'b')
callout(776,65,408,56,'HOLD CUTS   /   TRIAL HEIGHTS ONLY',
        'Confirm rise, bearing, attachments and bracing before use.',True)
c.showPage()


# P06. Edge columns run beside the frame. The interior markers sit below it.
header(6, '2×4 perimeter legs and interior supports',
       'Plan view. E legs extend to the underside of the deck. J markers sit under the interior rails. The positions and connections are subject to review.')
cx, rear, k = 382, 594, 3.49
plan = projection(cx, rear, k)
draw_frame(plan, leg_markers=True)
label(cx, 649, 'W8    /    MEASURE D DOWNSTAGE FROM THIS FACE', 11.5, teal, 'b', 'c')
for x in (-48, -16, 0, 16, 48):
    line(X(x), rear+3, X(x), rear+16, rule, .75)
    label(X(x), rear+21, 'X '+number(x), 10.8, steel, 'b', 'c')
for d in (0, 48, 96):
    line(X(84)+6, D(d), X(84)+16, D(d), rule, .85)
    label(X(84)+20, D(d)-3.8, 'D '+str(d), 10.6, steel, 'b')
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
    else:
        tx, ty = u, v+(-21 if d<=48 else 21)
    color = brick if edge else support_ink
    line(u, v, tx, ty, color, .7)
    seam = j['id'] in data['bends']['jointLegs']
    rect(tx-13.5, ty-7.4, 27, 14.8, hot if seam else white, gold if seam else None, .8)
    label(tx, ty-3.7, j['id'], 10.8, color, 'b', 'c')
label(40, 164, 'STAGE RIGHT   /   −X', 10.4, teal, 'b')
label(721, 164, '+X   /   STAGE LEFT', 10.4, teal, 'b', 'r')
callout(40, 65, 697, 78, 'CHECK THE FRAME AND THE OCCUPIED LOAD',
        'The bent ⅛ in. skin wraps the E legs and plywood deck edge. Centre its three joints over the boxed IDs E07, E13 and E19. Check all bearings and attachments for the occupied casket, clustered actors and movement.', True)
line(758, 66, 758, 653, rule, .8)
label(780, 635, f'{len(edges)} perimeter legs   /   E', 17, brick, 'b')
paragraph(780, 614,404,'Footprint centres in inches. First ID is left in plan (−X), second is right (+X). The 3½ in. face turns with the edge.',11.4,steel)
rows = []
for a,b in zip(edges,edges[::-1]):
    if a['x']>.001:
        break
    assert abs(a['x']+b['x'])<.001 and abs(a['d']-b['d'])<.001
    v = abs(a['angle'])%180
    if v>90:v=180-v
    joint = a['contact'] if a==b else a['contact']+' / '+b['contact']
    rows.append([a['id'],b['id'] if b!=a else 'CL',f"{abs(a['x']):.3f}",f"{a['d']:.3f}",f"{v:.1f}°",joint])
bottom = table(780, 577, 404, [8, 54, 101, 170, 233, 292],
               ['−X','+X','FROM CL','D','ANGLE','RIM   /   P04'],rows,min(20,282/(len(rows)+1)),11)
paragraph(780,bottom-18,404,'Angle from the W8 line toward the nose. Mirror across CL. At E13, check the attachment across the N1 and N2 joint.',11.3,steel)
label(780,231,f'{len(inside)} interior positions   /   J',16.5,support_ink,'b')
rows = []
for d in sorted(set(j['d'] for j in inside)):
    row = sorted((j for j in inside if j['d']==d),key=lambda j:j['x'])
    assert [j['x'] for j in row]==[-48,-16,0,16,48]
    rows.append([number(d)]+[j['id'] for j in row])
bottom = table(780,217,404,[10,78,145,212,279,346],
              ['D','X −48','X −16','X 0','X +16','X +48'],rows,21,11.3)
paragraph(780,bottom-20,404,'J footprints are 3½ in. along X and 1½ in. along D. The 3 in. space under the rails is provisional. Keep this stock separate from the edge legs on B03.',11.3,steel)
c.showPage()


# P07. Geometry-only nesting. Use complete 96 in. rips as-is, otherwise
# charge one kerf per crosscut. Only P02's rectangular offcuts are credited.
remaining = plywood
kerf = .125
full = 96
strip = 30.875
sources = [('Wing', 2, full, 11.875), ('Nose', 1, full, 10.75),
           ('Ends', 2, strip, 18.5)]
yield_count = lambda width: math.floor(width / (frame+kerf))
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

header(7, 'Frame blanks and plywood yield',
       f'{len(plywood)} plywood rims, rails and chords use ¾ × 5¼ in. strips. The blue entries cover {len(ribs)} nominal 2×4 ribs. See P08 for their separate stock layout.')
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
    return name+'   '+number(p['blank'])+mark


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
rows.append(['EACH'] + [f'{len(by_unit[a])} pieces' for a,b in groups])
yp = table(40, 588, 528, [10, 82, 242, 395], headers, rows, 22.5)
paragraph(40, yp-22, 526, '* Fitting blank. The length includes the angled ends plus 1 in. total, rounded up to the next ¼ in. Match each chord and bevel to the full-size template. Resolve the blocks and edge support at the tapered ends.', 11.6, steel)
callout(40, 66, 528, 100, 'REVIEW THE RECOVERED STOCK',
        'Allow a ⅛ in. kerf for each rip. The wing offcuts on P02 can supply four 96 in. strips, the nose rip two more and the two nose ends six short strips. The nose rip has no trim margin. Check grade, grain, edge condition and actual sizes.', True)

line(588, 66, 588, 654, rule, .8)
label(610, 631, 'Plywood only   /   5¼ in. rips', 17, ink, 'b')
label(610, 608, 'Repeat each row by quantity. Full 96 in. rips stay whole. Other crosscuts use ⅛ in.', 11.5, steel)
rows = [[number(stock), qty, '   +   '.join(map(number, row)), number(tail)]
        for (stock, row, tail), qty in patterns.items()]
yp = table(610, 588, 574, [10, 95, 154, 500],
           ['STOCK', 'QTY', 'BLANKS FROM EACH STRIP', 'LEFT'], rows, min(26, 278/(len(rows)+1)))
label(610, yp-21, f'{longs} full strips   +   {shorts} short strips    /    {number(total_blanks)} in. of plywood blanks', 12.5, teal, 'b')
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
        f'The five top sheets plus the frame need {5+additional} sheets of ¾ in. plywood if the P02 drops are usable. See P08 for the ribs and B03 for the edge legs. Allow for interior supports, blocking and bracing.')
c.showPage()
c.save()
print(f'P04-07: {len(parts)} frame profiles, {len(legs)} sample positions, {new} new 96 in. rips.')
