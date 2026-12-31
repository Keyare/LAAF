"""B03. Sheet layouts for the B01 fascia and B02 arch heads.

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
c.setTitle('Liars at a Funeral | B03 | Bent skin stock and edge legs')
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
fascia = (65, 38, 73, 73, 38, 65)
import platformlayout as p
import recess
assert [f['blank'] for f in p.strips]==list(fascia)
assert width-4*(p.rise+kerf)==11.5
assert 6*(2+kerf)==12.75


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


def grain(x, y, w):
    line(x,y,x+w,y,teal,1.35)
    for a,sgn in [(x,1),(x+w,-1)]:
        poly([(a,y),(a+sgn*9,y+3.2),(a+sgn*9,y-3.2)],teal,None)
    rect(x+w/2-73,y-7,146,14,white)
    label(x+w/2,y-3.5,'FACE GRAIN   /   96 IN.',10.5,teal,'b','c')

header(3, 'Bent skin stock and edge legs',
       'Check that the face grain follows the 96 in. edge. Cut the two shoulder wraps and six tight liners across the grain. Allow ⅛ in. per saw pass.')
k = 3.75
Y = 572
for x,title,sub in [
    (40,'31    /    Platform fascia','⅛ in. skin    /    Four long-grain and two short-grain runs'),
    (432,'35    /    Arch and niche liners','⅛ in. skin    /    Short grain    /    Shared with W06'),
    (824,'¾ in. plywood    /    Arch formers','B02    /    One extra sheet if suitable drops are unavailable')
]:
    label(x,635,title,16.1,ink,'b',width=360)
    label(x,615,sub,11.3,steel,width=360)
    grain(x,593,96*k)

skin = Sheet(40,Y,k)
for row,i in enumerate([0,2,3,5]):
    skin.blank(0,row*(9+kerf),fascia[i],9,ply,f'F{i+1}    /    {fascia[i]} × 9',12)
for row,i in enumerate([1,4]):
    x=73+kerf+row*(9+kerf)
    skin.blank(x,0,9,fascia[i],oak)
    label(40+(x+4.5)*k+3.6,Y-19*k,f'F{i+1}   /   38 × 9',11.5,ink,'b','c',90)
skin.border()
assert len(skin.parts)==6
label(40+36.5*k,409,'Keep    /    73 × 11½',11.6,steel,'b','c')

# W06 sheet 35 is shown here with the long axis horizontal.
liners=Sheet(432,Y,k)
niche_returns=[q for q in recess.skins if q['sheet']==35]
assert len(niche_returns)==4
for q in niche_returns:
    x,y=q['sy'],q['sx']
    w,h=q['blank'][1],q['blank'][0]
    assert (w,h)==(12,47.75)
    liners.blank(x,y,w,h,'#dfe9ea')
    label(432+(x+w/2)*k+3.8,Y-(y+h/2)*k,q['id']+'    /    W06',11.3,steel,'b','c',90)
at=max(q['sy']+q['blank'][1]+kerf for q in niche_returns)
assert at==48.5
for i,tag in enumerate(['W3','W7','W9','W13','W8']):
    x=at+i*(3.5+kerf)
    h=42 if i<4 else 23
    for j in range(1 if i<4 else 2):
        y=j*(h+kerf)
        liners.blank(x,y,3.5,h,sky if i<4 else oak)
        label(432+(x+1.75)*k+3.3,Y-(y+h/2)*k,f'{tag}   /   {h} × 3½',10.1,ink,'b','c',90)
liners.border()
assert len(liners.parts)==10 and length-at-5*(3.5+kerf)==29.375
label(432+81.3125*k,489,'Keep',11.6,steel,'b','c')
label(432+81.3125*k,470,'48 × 29⅜',11.6,steel,'b','c')

formers=Sheet(824,Y,k)
for row,door in enumerate(('W3','W7','W9','W13')):
    y=row*(10.5+kerf)
    for j,face in enumerate(('front','rear')):
        formers.blank(j*(32+kerf),y,32,10.5,sky,f'{door} {face}  /  32 × 10½',10.2)
    a=2*(32+kerf)
    formers.blank(a,y,13,8.5,oak,'13 × 8½',10.4)
    label(824+86.69*k,Y-(y+5.25)*k-3.4,'18⅝ left',10.9,steel,'r','c')
formers.border()
assert len(formers.parts)==12
label(1004,399,'Keep    /    96 × 5½',10.7,steel,'b','c')
for x,title,note in [
    (40,'Two sides, two shoulders and two nose halves','Separate the 73 in. block first. Save the full-width end for F2 and F5 across the grain. Check rise and test bends before ripping the 9 in. widths.'),
    (432,'Tight bends    /    Six lengths','Start 48½ in. along sheet 35 after the four W8 returns. The fifth 3½ in. band makes both 23 in. niche liners. Test both profiles and trim in place.'),
    (824,'Four entrance pairs and two niche pairs','Blue marks the front and rear formers for the four doorways. The four amber blanks form the two W8 niche heads. Check the curves on B02.')
]:
    label(x,366,title,13.4,teal,'b',width=360)
    assert paragraph(x,346,358,note,11.55,steel,16)>=294
line(40,282,1184,282,rule,.85)

# Only a comparison of available stock lengths at the trial height.
edge=[f for f in p.legs if f['role'] in ('edge','post')]
leg_height=p.rise-p.top
leg_pitch=leg_height+kerf
per_board=int(length//leg_pitch)
assert leg_height==8.25 and per_board==11 and len(edge)==17
assert all(abs(f['height']-leg_height)<.001 for f in edge)
# Check the recovered quantities against the two reusable tails on P08.
tails=(26.75,26.75)
tail_legs=sum(int(q//leg_pitch) for q in tails)
assert tail_legs==6 and (len(edge)-tail_legs)==11
label(40,256,'B01    /    13 edge legs and four interior posts',16.3,ink,'b')
label(40,234,'Trial 9 in. rise less ¾ in. deck gives 8¼ in. per leg. One 8 ft 2×4 yields 11 at this height.',11.6,steel)
# One full board pattern. The allowance can be reused on two boards.
rect(40,193,672,27,mist,steel,.7)
for j in range(per_board):
    rect(40+7*j*leg_pitch,193,7*leg_height,27,oak,gold,.6)
    label(40+7*(j*leg_pitch+leg_height/2),202,'8¼',11.3,ink,'b','c')
assert length-leg_pitch*per_board==3.875
label(698,202,'3⅞',10.5,steel,'b','c')
assert paragraph(40,169,672,'Recover three 8¼ in. posts from each P08 tail on boards 04 and 05. Add one 8 ft length for the other 11. Allow another board for 19 short J supports. If both tails are unusable, add one more.',11.65,ink,16.3)>=132
line(730,132,730,270,rule,.8)
label(752,256,'B02    /    18 ties for six heads',16.3,ink,'b')
paragraph(752,232,426,'Each head uses three ¾ × 1½ × 2 in. ties. Reserve two 1½ in. pillar offcuts at least 19⅛ in. long. Each yields nine ties with kerfs. See stock B on the F sheets.',11.6,steel,16)
paragraph(752,172,426,'Check the face grain and test the tightest part of each bend with a sample from the actual stock before cutting the liners.',11.6,ink,16)
callout(40,61,673,60,'P06    /    HOLD LEG CUTS AND ATTACHMENTS',
        'Confirm rise, floor, leg positions and structural details before ordering. These quantities are for review.',True,11.1)
callout(748,61,436,60,'W06    /    SHARED STOCK',
        'Count sheet 35 once. Its liners use the return offcut.',True,11.1)
c.showPage()
c.save()
print('B03 checked 4 long runs, 2 cross-grain shoulders, 6 cross-grain liners, 12 formers and',len(edge),'trial full-height posts.')
