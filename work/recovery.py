"""P08, recover three framing blanks from waste outside the deck profile.

X is positive to house right, D positive downstage from W8. Z starts at
the theatre floor. All dimensions and input data are in inches.
"""
from pathlib import Path
import json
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
c.setTitle('Liars at a Funeral | Platform offcut recovery')
c.setAuthor('Theatre NorthWest | Scenic design by Hans Saefkow')

ink, teal, gold = '#172d41', '#006d6a', '#9d5413'
pale, mist, steel = '#eef5f4', '#f2f5f7', '#466173'
rule, hot, white = '#b5c7cf', '#fff2dc', '#ffffff'
brick, blue, orange = '#983c2b', '#225e9b', '#cb6f24'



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


def crop(points, bounds):
    """Clip against a rectangle, retaining vertices and boundary crossings."""
    for i, edge in enumerate(bounds):
        points = clip(points, i//2, edge, -1 if i%2 else 1)
    return points


# In P02 sheet coordinates the horizontal axis is always the long grain.
# Limits are left, right, top, bottom. The curved waste is below the panel.
kerf = .125
width = data['frame']
sizes = {m['id']: m['blank'] for m in data['members']}
assert width == 5.25 and data['thickness'] == .75
jobs = [
    ('N1', 'R1-06', 14, lambda x,d: (65+x, d-96), (65, 18.5),
     (.75, 15, 13, 18.25), (0, 20, 8, 18.5), 'Outer tip at left   /   Centreline at right'),
    ('N2', 'N2-09', 14.25, lambda x,d: (x, d-96), (65, 18.5),
     (50, 64.25, 13, 18.25), (45, 65, 8, 18.5), 'Centreline at left   /   Outer tip at right'),
    ('L1', 'L1-06', 14, lambda x,d: (d, -x-48), (96, 36),
     (81.75, 95.75, 30.5, 35.75), (76, 96, 25.5, 36), 'W8 at left   /   Outer edge at bottom'),
]
assert len({j[1] for j in jobs}) == len(jobs)
spare = sum(j[2] + kerf for j in jobs)
assert spare == 42.625
details = []
for source, tag, length, transform, sheet, target, window, caption in jobs:
    w, h = sheet
    a, b, u, v = target
    assert length == sizes[tag]
    assert v-u == width and b-a >= length
    if b-a > length:
        assert b-a-length >= kerf
    # Check all four margins, including the short edge of the curved tip.
    assert a >= kerf and u >= kerf and b+kerf <= w and v+kerf <= h
    xa, xb, ya, yb = window
    assert 0 <= xa <= a < b <= xb <= w and 0 <= ya <= u < v <= yb <= h
    board = crop([transform(*pt) for pt in data['outline']], (0,w,0,h))
    assert board
    # A full extra kerf around each blank must clear the *entire* traced deck,
    # including oblique segments that have no vertex inside the kerf envelope.
    expanded = a-kerf, b+kerf, u-kerf, v+kerf
    if crop(board, expanded):
        raise ValueError(f'{source} offcut encroaches on deck. Recheck P07 and P08.')
    band = crop(board, (a,b,0,h))
    clearance = u-max(y for x,y in band)
    assert clearance > kerf
    details.append((source, tag, length, sheet, target, window, caption, board, clearance))


def diagram(origin, top, span, viewport, panel, target, window, tag=None):
    xa, xb, ya, yb = viewport
    k = span/(xb-xa)
    X = lambda x: origin+k*(x-xa)
    Y = lambda y: top-k*(y-ya)
    rect(origin, Y(yb), span, k*(yb-ya), mist)
    poly([(X(x), Y(y)) for x,y in crop(panel, viewport)], '#b9dcd7', teal, .9)
    a, b, u, v = target
    if tag:
        rect(X(a-kerf), Y(v+kerf), (b-a+2*kerf)*k, (v-u+2*kerf)*k, white)
    rect(X(a), Y(v), (b-a)*k, (v-u)*k, '#ffda96', gold, .95)
    rect(origin, Y(yb), span, k*(yb-ya), None, ink, .85)
    if tag:
        x0, y0 = X((a+b)/2), Y((u+v)/2)
        dim = '14¼' if b-a == 14.25 else '14'
        label(x0, y0+9, tag, 16, ink, 'b', 'c')
        label(x0, y0-10, f'{dim} × 5¼', 12, gold, 'b', 'c')
        line(X(a)+24, y0-24, X(b)-24, y0-24, gold)
        for end, sign in [(X(a)+24, 1), (X(b)-24, -1)]:
            poly([(end,y0-24),(end+sign*7,y0-21),(end+sign*7,y0-27)], gold, None)
        for x in (a, b):
            line(X(x), Y(v)-2, X(x), Y(yb)-17, steel, .65)
        dimension(X(a), X(b), Y(yb)-18, dim)
        at = X(b)+17 if a-xa < xb-b else X(a)-17
        for y in (u, v):
            line(X(b)+2 if at > X(b) else X(a)-2, Y(y), at, Y(y), steel, .65)
        dimension(Y(v), Y(u), at, '5¼', True)
    else:
        x1, x2, y1, y2 = window
        points = [(X(x1),Y(y1)), (X(x2),Y(y1)), (X(x2),Y(y2)), (X(x1),Y(y2))]
        for p, q in zip(points, points[1:] + points[:1]):
            line(*p, *q, brick, 1.4, [3, 2])


header(8, 'Three frame blanks from the curved offcuts',
       'The P02 blanks are shown in sheet orientation. The amber pieces sit outside the finished deck. Grain runs left to right in every view.')
for x, caption, color in [(40, 'Deck to retain', '#b9dcd7'), (213, 'Trim waste', mist), (367, 'Frame blank', '#ffda96')]:
    rect(x, 644, 20, 10, color, rule, .6)
    label(x+28, 645, caption, 11, ink, 'b')
line(535, 649, 560, 649, brick, 1.3, [3, 2])
label(568, 645, 'Enlarged corner', 11, ink, 'b')
label(1184, 645, '|X| = distance from centreline     /     D = depth from W8', 11, steel, 'b', 'r')
for i, (source, tag, length, sheet, target, window, caption, board, clearance) in enumerate(details):
    left = 40+390*i
    w, h = sheet
    if i:
        line(left-13, 151, left-13, 625, rule, .8)
    label(left, 607, f'{source}    /    {tag}', 17, ink, 'b')
    title = '96 × 36' if source == 'L1' else '65 × 18½'
    label(left+364, 607, f'{title} top blank', 11.8, teal, 'b', 'r')
    label(left, 588, caption, 11.3, steel)
    diagram(left+12, 574, 340, (0,w,0,h), board, target, window)
    label(left, 423, 'CORNER DETAIL', 10.8, teal, 'b')
    label(left+364, 423, f'{clearance:.2f} in. gap across grain', 10.7, steel, 'r', 'r')
    diagram(left+12, 411, 340, window, board, target, window, tag)
    limits = '|X|   78½–83¾      /      D   81¾–95¾' if source == 'L1' else '|X|   50–64¼      /      D   109–114¼'
    label(left+182, 191, limits, 12.3, teal, 'b', 'c')
    text = {'N1': 'Trim the 14¼ in. reserve to a 14 in. blank for R1-06.',
            'N2': 'Keep the full 14¼ in. reserve for N2-09.',
            'L1': 'The long edge follows D. Keep 14 in. for L1-06.'}[source]
    label(left+182, 171, text, 11.4, ink, 'r', 'c', width=360)
callout(40, 65, 624, 85, 'CHECK THE FULL-SIZE CURVE AND BLADE PATH',
        'Each reserve clears the traced deck by a ⅛ in. kerf on all sides. The gaps above are measured across the grain before kerf. Check the full-size template, sheet edges, grain and grade before counting these blanks.', True)
callout(681, 65, 503, 85, 'FALLBACK    /    P07',
        'If these offcuts are unsuitable, one spare 5¼ × 43 in. strip covers all three blanks. The 14¼ + 14 + 14 in. lengths and three ⅛ in. crosscuts total 42⅝ in. Allow another sheet if no suitable spare is available.')
c.showPage()
c.save()
print('P08: three checked deck offcuts.', ', '.join(f'{d[0]} gap {d[-1]:.3f} in.' for d in details))
