"""B03. Sheet layouts for the B01 fascia backing and B02 arch heads.

Coordinates use the top left corner of the usable blank. All rips and
crosscuts charge 1/8 in. beyond the piece, including the final cut.
"""
from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

here = Path(__file__).resolve().parent
for name, file in [('r', 'segoeui'), ('b', 'segoeuib'), ('m', 'consola')]:
    pdfmetrics.registerFont(TTFont(name, 'C:/Windows/Fonts/' + file + '.ttf'))

c = canvas.Canvas(str(here / 'bendstock.pdf'), pagesize=(1224, 792))
c.setTitle('Liars at a Funeral | B03 | Bent trim and backing stock')
c.setAuthor('Theatre NorthWest | Scenic design by Hans Saefkow')

ink, teal, gold = '#172d41', '#006d6a', '#9d5413'
pale, mist, steel = '#eef5f4', '#f2f5f7', '#466173'
rule, hot, white = '#b5c7cf', '#fff2dc', '#ffffff'
ply, oak, sky = '#b6e0d9', '#ffda96', '#cddfec'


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
    label(1184, 753, f'SCENIC CARPENTRY     /     BENT TRIM     /     B{number:02}', 11, teal, 'b', 'r')
    line(40, 742, 1184, 742, teal, 1.6)
    label(40, 704, title, 28, ink, 'b', width=820)
    label(40, 679, subtitle, 12.6, steel, width=1144)
    rect(894, 692, 290, 29, hot)
    label(1039, 701, 'FOR REVIEW   /   HOLD CUTS', 11, gold, 'b', 'c')
    line(40, 49, 1184, 49, rule, .75)
    label(40, 27, 'Design by Hans Saefkow   /   Theatre NorthWest   /   16 Dec 2026   /   Shop information from Brad', 10, steel)
    label(1184, 27, 'Rough blanks    /    Dimensions in inches    /    Do not scale', 10, steel, 'b', 'r')


kerf = .125
length, width = 96, 48
fascia = (93, 82, 82, 93)
shoes = (18, 18, 27, 28)
riser_count, tie_count = 24, 18
riser_len, tie_len = 2.25, 2
skin_remainder = width - 4*(9+kerf) - 3*(3.5+kerf)
sheet_remainder = width - 7*(5.25+kerf)
shoe_row_tail = length - sum(shoes) - len(shoes)*kerf
riser_row_tail = length - riser_count*(riser_len+kerf)
tie_need = tie_count*(tie_len+kerf)
assert skin_remainder == .625
assert sheet_remainder == 10.375 and 2*(4+kerf)+1.5+kerf <= sheet_remainder
assert shoe_row_tail == 4.5 and riser_row_tail == 39 and tie_need <= riser_row_tail


class Sheet:
    def __init__(self, x, y, k, height=48):
        self.x, self.y, self.k, self.height = x, y, k, height
        self.parts = []
        rect(x, y-height*k, length*k, height*k, mist)

    def blank(self, x, y, w, h, color, name='', size=11.5):
        # Check the kerf beyond each rough blank and between adjacent blanks.
        assert min(x,y) >= 0 and w>0 and h>0
        assert x+w+kerf <= length and y+h+kerf <= self.height, (name,x,y,w,h)
        for a,b,c,d in self.parts:
            assert x+w+kerf <= a or a+c+kerf <= x or y+h+kerf <= b or b+d+kerf <= y
        self.parts.append((x,y,w,h))
        u, v = self.x + x*self.k, self.y - (y+h)*self.k
        rect(u,v,w*self.k,h*self.k,color,steel,.55)
        if name:
            label(u+w*self.k/2, v+h*self.k/2-.34*size, name, size, ink, 'b', 'c', width=w*self.k-5)

    def border(self):
        rect(self.x,self.y-self.height*self.k,length*self.k,self.height*self.k,None,ink,.95)


header(3, 'Stock for bent skins and backing',
       'Use a ⅛ in. saw kerf for each pass. The 96 in. direction runs across the page. Check the actual grain and test each bend before laying out the sheets.')
label(40, 636, '⅛ in. skin    /    one new 48 × 96 sheet', 16.8, ink, 'b')
label(40, 615, 'B01 fascia and B02 liners     /     All seven strips run the length of the sheet.', 11.4, steel)
label(632, 636, '¾ in. plywood    /    12 arch formers', 16.8, ink, 'b')
label(632, 615, 'B02    /    Allow one extra 48 × 96 sheet if suitable offcuts are unavailable.', 11.4, steel)
line(611, 299, 611, 649, rule, .8)

k = 5.75
skin = Sheet(40, 599, k)
for i, size in enumerate(fascia):
    y = i*(9+kerf)
    skin.blank(0, y, size, 9, ply, f'Fascia {i+1}    /    {size} × 9', 12)
    if size == 82:
        label(40+k*89,599-k*(y+4.5)-3.6,'13⅞ left',10.7,steel,'r','c')
for i, tags in enumerate([('W3', 'W7'), ('W9', 'W13'), ('W8', 'W8')]):
    y = 4*(9+kerf) + i*(3.5+kerf)
    size = 42 if i < 2 else 23
    for j, tag in enumerate(tags):
        skin.blank(j*(size+kerf),y,size,3.5,sky if i<2 else oak,f'{tag}   /   {size} × 3½',10.7)
skin.border()
assert len(skin.parts) == 10
label(40, 305, 'Four 9 in. rips and three 3½ in. rips leave ⅝ in. across the sheet.',11.6,teal,'b')

formers = Sheet(632,599,k)
for row, door in enumerate(('W3','W7','W9','W13')):
    y = row*(10.5+kerf)
    for j, face in enumerate(('Front','Rear')):
        formers.blank(j*(32+kerf),y,32,10.5,sky,f'{door}  {face}    /    32 × 10½',11.3)
    a = 2*(32+kerf)
    formers.blank(a,y,13,8.5,oak,'13 × 8½',11.2)
    label(632+86.69*k,599-(y+5.25)*k-3.4,'18⅝ left',11.1,steel,'r','c')
formers.border()
assert len(formers.parts) == 12
label(908,339,'Keep    /    96 × 5½',11.6,steel,'b','c')
label(632, 305, 'Blue marks the four entrance pairs. Amber marks two pairs for the W8 niches.',11.6,teal,'b')

line(40, 286, 1184, 286, rule, .85)
label(40, 260, 'B01    /    ¾ in. plywood from the P07 frame sheet', 16.3, ink, 'b')
label(40, 240, 'The 96 × 10⅜ remainder supplies two rows of shoe blanks and one row of riser blocks.', 11.4, steel)
spare = Sheet(40, 226, 7, sheet_remainder)
for row in range(2):
    a = 0
    for size in shoes:
        spare.blank(a,row*(4+kerf),size,4,ply, f'{size} × 4')
        a += size+kerf
for j in range(riser_count):
    spare.blank(j*(riser_len+kerf),2*(4+kerf),riser_len,1.5,oak)
spare.border()
assert len(spare.parts) == 8 + riser_count
label(40, 136, '8 shoes    /    24 risers at ¾ × 1½ × 2¼    /    39 in. left on the 1½ in. strip',11.5,teal,'b')

line(730,132,730,270,rule,.8)
label(752,260,'B02    /    18 ties for six heads',16.3,ink,'b')
paragraph(752,238,426,'Each head uses three ¾ × 1½ × 2 in. ties. From the 1×4 pillar rips, reserve three sound 1½ in. offcuts. Each 12¾ in. length yields six ties including kerfs.',11.6,steel,16)
paragraph(752,177,426,'If the pillar offcuts are unavailable, check the 39 in. strip beside the risers as an alternative. The ties use 38¼ in. including kerfs.',11.6,ink,16)
callout(40, 61, 673, 60, 'B01    /    CONFIRM HEIGHT AND DRY-FIT THE FASCIA',
        'Hold the 9 in. rip width until the rise is confirmed. Dry-fit all four lengths and trim the joints in place.',True,11.1)
callout(748, 61, 436, 60, 'B02    /    TEST THE LINERS',
        'Test the skin on both templates. Leave each end long for fitting.',True,11.1)
c.showPage()
c.save()
print('B03: checked 10 skin blanks, 12 formers, 8 shoes and 24 risers.')
