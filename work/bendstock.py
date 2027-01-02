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
c.setTitle('Liars at a Funeral | B03 | Bent skin stock and 2×4 offcuts')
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

header(3, 'Bent skin stock and 2×4 offcuts',
       'Check that the face grain follows the 96 in. edge. Cut the two shoulder wraps and six tight liners across the grain. Allow ⅛ in. per saw pass.')
k = 3.75
Y = 572
for x,title,sub in [
    (40,'31    /    Platform fascia','⅛ in. skin    /    Four long-grain and two short-grain runs'),
    (432,'35    /    Arch and niche liners','⅛ in. skin    /    Short grain    /    W06 + W13'),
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
# W13 closure tops use the next two crossgrain bands from the
# SAME sheet. W06/W13 show the long edge vertically.
closures=[q for q in p.sightlines.skins if q['sheet']==35]
assert [q['id'] for q in closures]==['W4RT','W12RT']
reserved=at+5*(3.5+kerf)
for q in closures:
    x,y,w,h=q['sy'],q['sx'],q['w'],q['h']
    assert q['rotated'] and (x,y,w,h)==(reserved,0,3.25,36)
    liners.blank(x,y,w,h,ply)
    label(432+(x+w/2)*k+3.3,Y-(y+h/2)*k,q['id']+'   /   36 × 3¼',10.1,ink,'b','c',90)
    reserved+=w+kerf
liners.border()
assert len(liners.parts)==12 and length-reserved==22.625
end_mid=432+(reserved+length)*k/2
label(end_mid,489,'Keep',11.6,steel,'b','c')
label(end_mid,470,'48 × 22⅝',11.6,steel,'b','c')

formers=Sheet(824,Y,k)
for row,door in enumerate(('W3','W7','W9','W13')):
    y=row*(10.5+kerf)
    for j,face in enumerate(('front','rear')):
        formers.blank(j*(32+kerf),y,32,10.5,sky,f'{door} {face}  /  32 × 10½',10.2)
    a=2*(32+kerf)
    formers.blank(a,y,13,8.5,oak,'13 × 8½',10.4)
formers.border()
# Take the full-width end off first. Its kerf is the last cut in each row.
run=2*(32+kerf)+13
drop=length-run-kerf
height_used=4*(10.5+kerf)
assert len(formers.parts)==12 and (run,drop,width-height_used)==(77.25,18.625,5.5)
line(824+(run+kerf)*k,Y,824+(run+kerf)*k,Y-width*k,rule,.7)
label(824+(length-drop/2)*k,488,'Keep',11.5,steel,'b','c')
label(824+(length-drop/2)*k,470,'18⅝″ × 48″',10.8,steel,'b','c')
label(824+run*k/2,399,'Keep   /   77¼″ × 5½″',10.6,steel,'b','c')
for x,title,note in [
    (40,'Two sides, two shoulders and two nose halves','Separate the 73 in. block first. Save the full-width end for F2 and F5 across the grain. Check rise and test bends before ripping the 9 in. widths.'),
    (432,'Tight bends    /    Six lengths','Start 48½ in. along sheet 35 after the four W8 returns. The fifth 3½ in. band makes both 23 in. niche liners. Test both profiles and trim in place.'),
    (824,'Twelve formers for six arch heads','Cut the sheet at 77¼″ to save the full-width end. The eight blue blanks make the four entrance pairs. Use the four amber blanks for the two W8 niches. See B02.')
]:
    label(x,366,title,13.4,teal,'b',width=360)
    assert paragraph(x,346,358,note,11.55,steel,16)>=294
line(40,282,1184,282,rule,.85)

# Only a comparison of available stock lengths at the trial height.
legs=p.legs
leg_height=p.rise-p.top
leg_pitch=leg_height+kerf
per_board=int(length//leg_pitch)
assert leg_height==8.25 and per_board==11 and len(legs)==36
assert all(abs(f['height']-leg_height)<.001 for f in legs)
# Check the recovered quantities against the two reusable tails on P08.
tails=(26.75,26.75)
tail_legs=sum(int(q//leg_pitch) for q in tails)
assert tail_legs==6 and (len(legs)-tail_legs)==2*per_board+8
# P08 accounts for boards 01–08. Board 09 supplies H01 and all four
# sets of corner blocks. Allow one ⅛″ kerf for every rough crosscut.
head,=recess.headers
head_length=head['length']
blocks=2*2*4
blank=2
block_run=blocks*(blank+kerf)
left09=length-head_length-kerf-block_run
left08=length-8*leg_pitch
assert head['id']=='H01' and head_length==36 and block_run==34
assert (left08,left09)==(29,25.875)
assert int(left08//leg_pitch)==int(left09//leg_pitch)==tail_legs//2==3
label(40,256,'Board 09    /    W8 door head and 16 triangular corner blocks',16.3,ink,'b')
label(40,234,'One 8 ft 2×4. Allow ⅛″ per crosscut. The sixteen 2″ × 3½″ blanks use 34″ including kerfs.',11.6,steel)
rect(40,193,672,27,mist,steel,.7)
rect(40,193,7*head_length,27,oak,gold,.6)
label(40+7*head_length/2,202,'H01   /   36″ × 3½″ × 1½″',11.3,ink,'b','c')
for j in range(blocks):
    x=40+7*(head_length+kerf+j*(blank+kerf))
    rect(x,193,7*blank,27,ply if j//4%2==0 else sky,teal,.5)
    label(x+7*blank/2,203,str(j+1),9,ink,'b','c')
label(712-7*left09/2,202,'25⅞″ left',11.3,steel,'b','c')
assert paragraph(40,171,672,'Allow four blocks at each end of W5 and W11. Each 1½″ thick triangle has a 1 13/16″ short leg and a 3⅝″ hypotenuse. The other leg runs about 3⅛″ across the board.',11.5,ink,15.5)>=151
label(40,134,'Reserve the 29″ on board 08 for pillar seams on F07. The 25⅞″ on board 09 remains available.',11.2,teal,'b',width=672)
line(730,132,730,270,rule,.8)
label(752,256,'B02    /    18 ties for six heads',16.3,ink,'b')
paragraph(752,232,426,'Each head takes three ¾ × 1½ × 2″ ties. From each 45⅜″ upper mantel strip left on W11 cut a 5⅝″ rail and nine ties. See F07.',11.6,steel,16)
paragraph(752,172,426,'Check the face grain and test the tightest part of each bend with a sample from the actual stock before cutting the liners.',11.6,ink,16)
callout(40,61,673,60,'P06 AND P08    /    HOLD LEG CUTS AND ATTACHMENTS',
        'Confirm rise and bearing for 36 legs at 8¼″. Boards 04 and 05 give three each, then 06–08 give 11, 11 and 8.',True,11.1)
callout(748,61,436,60,'W06 AND W13    /    SHARED STOCK',
        'Reserve W4RT and W12RT on sheet 35 after the liners.',True,11.1)
c.showPage()
c.save()
print('B03 checked 4 long runs, 2 cross-grain shoulders, 6 cross-grain liners, 12 formers, H01,',blocks,'corner blocks and',len(legs),'trial full-height legs.')
