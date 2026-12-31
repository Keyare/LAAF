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
brick, blue, orange = '#983c2b', '#225e9b', '#cb6f24'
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
plywood = [p for p in parts if p['material'] == 'plywood']
ribs = [p for p in parts if p['material'] == '2x4']
assert len(parts) == len(ribs)+len(plywood)
assert all((p['material'] == '2x4') == (p['kind'] == 'rib') for p in parts)
rise, frame, top, thickness = (data[k] for k in ('rise', 'frame', 'top', 'thickness'))
gap = rise - frame - top
assert all((m['width'],m['height']) == (thickness,frame) for m in plywood)
assert all((m['width'],m['height']) == (1.5,3.5) for m in ribs)
assert all(abs(m['bottom'] + m['height'] - (rise-top)) < .001 for m in parts)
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
    x, d = leg['x'], leg['d']
    w, l = leg['w']/2, leg['l']/2
    return [(x-w, d-l), (x+w, d-l), (x+w, d+l), (x-w, d+l)]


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
    if leg_markers:
        for j in legs:
            pts = [project(*v) for v in foot(j)]
            poly(pts, '#fabc7b', brick, .9)


def bullet(x, y, text, col):
    rect(x, y+1, 22, 5, col)
    label(x+30, y, text, 11.2, ink, 'b')


# P04. Individual drawing tags are the last two digits of each member ID.
header(4, 'Platform framing plan',
       'Five-sheet top option from P01–02, viewed with the deck removed. The 16 in. spacing is for review. Bent nose fascia backing is additional. See B01.')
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
        scale = 4.4/math.hypot(vx, vd)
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
for index, (caption, color) in enumerate([('¾ × 5¼ plywood rims and rails', teal), ('2×4 ribs on edge   /   actual 1½ × 3½', blue), ('¾ × 5¼ plywood chords under the curve', orange)]):
    bullet(839, 546-index*22, caption, color)
line(839, 486, 1184, 486, rule, .75)
label(839, 461, 'Centre units   /   M1 and M2', 14, ink, 'b')
paragraph(839, 440, 340, 'Each full 96 × 48 top has two continuous rails, two ends and five ribs between the rails. Rib centres are at X = −32, −16, 0, 16 and 32 from centreline.')
label(839, 367, 'Wings   /   L1 and R1', 14, ink, 'b')
paragraph(839, 346, 340, 'Ribs run across each wing at D = 16, 32, 48, 64 and 80 from W8. The outer rail turns into four chords. Resolve the angled ends against the P01 template.')
label(839, 273, 'Nose   /   N1 and N2', 14, ink, 'b')
paragraph(839, 252, 340, 'The two halves meet at centreline. Each has ribs 16, 32 and 48 from centre and a rail at the D = 96 joint. Check bearing where the edge tapers to a point.')
callout(839, 66, 345, 122, 'PIVOTS   /   LAYOUT ESTIMATE ONLY',
        'C01 and C03 are at X ±47, D 62.924, radius 37. C02 is at X 0, D −6.467, radius 120.810. See G01–02 for the three arcs. The original trace controls the top edge. Confirm the template and joint support.', True)
c.showPage()


# P05. The vertical separations in the exploded view are illustrative.
header(5, 'Deck, frame and support layers',
       'Each layer below uses the same coordinates as the plan. The section at right shows the assembled height at a joint between the centre units.')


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
    prism(foot(j), lower, gap, '#fabc7b', '#d58143', brick, .6)
flush_layer()
shades = {teal:'#408e88', blue:'#6395c0', orange:'#eba264'}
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
    (247, '03', 'Leg markers', f'{len(legs)} positions   /   P06'),
]:
    rect(40, y-5, 26, 22, pale)
    label(53, y+1, n, 11.5, teal, 'b', 'c')
    label(75, y, title, 14.5, ink, 'b')
    label(40, y-22, caption, 11.5, steel)
label(40, 72, 'Exploded view   /   Stage floor shown in grey', 11, steel, 'b')
label(734, 72, 'Fascia omitted for clarity', 11, steel, 'b', 'r')
line(752, 65, 752, 655, rule, .8)

label(776, 632, 'Section at the D = 48 seam', 17, ink, 'b')
paragraph(776, 609, 401, 'Two centre frames meet over a possible shared support. This diagram shows only the space occupied by each layer.', 11.5, steel)
sx, sy, z = 908, 339, 21
f = lambda h: sy+z*h
for i, tag in [(-1, 'M1'), (1, 'M2')]:
    width = (4.8 if i < 0 else 6)*z
    px = sx + min(i,0)*width
    rect(px, f(rise-top), width, top*z, tints['M'], ink)
    rect(sx+min(i, 0)*thickness*z, f(gap), thickness*z, frame*z, '#f2d09c', ink)
    label(sx+i*3*z, f(rise)+11, tag, 11.8, teal, 'b', 'c')
rect(sx-.75*z, sy, 1.5*z, gap*z, hot, gold, 1.1)
line(sx, sy-2, sx, f(rise)+26, steel, .7, [5,3,1,3])
rect(sx-6*z-5, sy-10, 6*z+5+260, 10, ink)
for p in (0, rise):
    line(sx-5.45*z, f(p), sx-4.8*z, f(p), rule)
dimension(sy, f(rise), sx-5.4*z, f'{number(rise)} assumed', True)
for q, x, text in [(rise-top*.5, sx+6*z, f'{number(top)} top'),
                   (gap+.55*frame, sx+thickness*z, f'{number(frame)} frame'),
                   (gap*.5, sx+.75*z, f'{number(gap)} gap')]:
    line(x+1, f(q), 1048, f(q), steel, .8)
    label(1057, f(q)-4, text, 12, ink, 'b')
label(1057, sy+7, 'Stage floor', 11, steel)
label(786, 307, 'Two ¾ in. plywood rails on edge at the joint', 12.5, ink, 'b')
paragraph(786, 285, 389, 'The orange leg marker spans the paired plywood rails. The blue 2×4 ribs finish flush under the deck. Their bottoms sit 1¾ in. above the rail bottoms. See P08 for the stepped section.', 11.5, steel)
callout(776, 66, 408, 142, 'HOLD THE LEG LENGTH',
        f'{number(rise)} − {number(frame)} − {number(top)} = {number(gap)} in. from the stage floor to the frame underside. This gap is not a leg cut length. A leg attached alongside a rail could extend higher. Check the actual floor, finished rise and approved connection before sizing the 2×4s.', True)
c.showPage()


def footprint_overlap(leg, part):
    """Plan overlap only. This is not an engineering bearing check."""
    x,d = leg['x'], leg['d']
    w,l = leg['w']/2, leg['l']/2
    points = part['poly']
    for i, q in enumerate([x-w, x+w, d-l, d+l]):
        points = clip(points, i//2, q, -1 if i%2 else 1)
    return abs(sum(x*v-d*u for (x,d),(u,v) in zip(points, points[1:]+points[:1])))/2



ply_areas = {j['id']:sum(footprint_overlap(j,p) for p in plywood) for j in legs}
# Flag the smallest overlaps for discussion. There is no design threshold here.
flagged = [key for key, area in ply_areas.items() if area < 1]
missing = [key for key, area in ply_areas.items() if area < 1e-5]
if missing:
    raise ValueError('Leg markers with no plywood under them in plan: '+', '.join(missing))
# P06. Position markers are intentionally separate from the stock takeoff.
header(6, 'Proposed 2×4 leg locations',
       'Orange marks show proposed legs under the dark plywood edges. The pale blue ribs stop 1¾ in. above those edges. See P08 for the two levels.')
cx, rear, k = 379, 592, 3.65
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
    tx, ty = u, v+17
    if abs(x) > 80:
        tx = u-math.copysign(30, x)
        ty = v-(18 if d < 8 else 16)
    elif abs(x) > 55:
        tx = u+math.copysign(31, x)
        ty = v-8
    elif d < 10 or d == 48:
        ty = v-19
    elif d > 102:
        ty = v-20
    line(u, v, tx, ty, brick, .7)
    flag = j['id'] in flagged
    rect(tx-13.5, ty-7.4, 27, 14.8, hot if flag else white, gold if flag else None, .75)
    label(tx, ty-3.7, j['id'], 10.8, brick, 'b', 'c')
label(40, 170, 'STAGE RIGHT   /   −X', 10.4, teal, 'b')
label(721, 170, '+X   /   STAGE LEFT', 10.4, teal, 'b', 'r')
callout(40, 65, 697, 76, 'CHECK THE TAPERED EDGES AND SHARED JOINTS',
        f"{', '.join(flagged)} each overlap less than 1 sq in. of plywood in plan. Review the bearing, blocking and connections at every location. Keep the casket route clear. See A02.", True)
line(758, 66, 758, 653, rule, .8)
label(780, 635, f'{len(legs)} review positions', 17, ink, 'b')
label(780, 615, 'Centre of footprint in inches. X = 0 at centreline.', 11.4, steel)
rows = [[p['id'], f"{p['x']:g}", f"{p['d']:g}", f"{p['w']:g} × {p['l']:g}"] for p in legs]
bottom = table(780, 599, 404, [10, 88, 175, 270],
               ['ID', 'X', 'D', 'FOOTPRINT  X × D'], rows, min(20, 457/(len(rows)+1)), 11.2)
paragraph(780, bottom-22, 402, 'Legs are separate from the 2×4 rib order. Hold their number, length and connections for review of the occupied casket, clustered actors and movement.', 11.3, steel)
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
paragraph(865, 246, 319, f'Allow one more 48 × 96 sheet for the frame. A sheet can yield {per_sheet} rips. The uncut remainder could supply one extra if needed. Keep the long grain along the 96 in. edge.', 11.6)
callout(610, 66, 574, 100, 'PLATFORM MATERIALS   /   CHECK THE SHEET COUNT',
        f'The five top sheets and the new frame sheet total {5+additional} sheets of ¾ in. plywood if all stated offcuts are usable. Allow separately for the blue 2×4 ribs, legs, blocking, bracing and bent fascia backing. See P08 and B01.')
c.showPage()
c.save()
print(f'P04-07: {len(parts)} frame profiles, {len(legs)} sample positions, {new} new 96 in. rips.')
