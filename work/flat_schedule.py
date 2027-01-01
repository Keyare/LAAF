"""F10. Derive the wall and masking flat schedule from the rendered stick list.

A top rail identifies one assembly. Entrance jambs share a rail and count as
one frame. W8's centre head has its own rail and starts above the floor.
"""
from fractions import Fraction
from pathlib import Path
import json
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

HERE = Path(__file__).resolve().parent
WALLS = ('W1','W3','W5','W7','W8','W9','W11','W13','W15','M1','M2','M3','M4')
PILLARS = ('W2','W4','W6','W10','W12','W14')
DOORS = ('W3','W7','W9','W13')
HOLD = ('W5','W7','W9','W11')


def load(name):
    return json.loads((HERE / (name + '.json')).read_text(encoding='utf8'))


def inches(value):
    sixteenths = round(value * 16)
    assert abs(sixteenths / 16 - value) < 1e-6
    whole, part = divmod(sixteenths, 16)
    rem = {0:'', 2:'⅛', 4:'¼', 6:'⅜', 8:'½', 10:'⅝', 12:'¾', 14:'⅞'}
    return str(whole) + rem.get(part, ' ' + str(Fraction(part, 16))) + '″'


def audit():
    spec, data, sticks = load('standards'), load('platform'), load('sticks')
    assert data['standards'] == spec and spec['width'] == 48
    stock = {(wall,a,b) for wall,ranges in data['modules'].items() for a,b in ranges}
    frames = []
    for wall in WALLS:
        parts = [p for p in sticks if p[0] == wall]
        top = max(p[6] for p in parts)
        spans = sorted((p[3],p[5]) for p in parts if p[1]=='rail' and p[6]==top)
        assert spans and all(b == c for (_,b),(c,_) in zip(spans,spans[1:])), wall
        # A straddling member would invalidate the proposed breakdown.
        assert all(sum(a <= p[3] < p[5] <= b for a,b in spans)==1 for p in parts), wall
        for index,(a,b) in enumerate(spans):
            members = [p for p in parts if a <= p[3] and p[5] <= b]
            base = min(p[4] for p in members)
            width, height = b-a, top-base
            is_stock = (wall,a,b) in stock
            if is_stock:
                stock.remove((wall,a,b))
                template = spec['heights'][str(height)]
                assert width == spec['width'] and base == 0
                assert sorted((p[4]+p[6])/2 for p in members if p[1]=='toggle') == template['toggleCentres']
                assert sorted((p[4]+p[6])/2 for p in members if p[1]=='seam') == ([96] if height>96 else [])
                assert sum(p[1]=='rail' and p[2]==width for p in members)==2
                kind = 'standard'
            elif wall in DOORS:
                assert len(spans)==1 and base==0
                jambs = [p[2] for p in sorted(members,key=lambda p:p[3]) if p[1]=='rail' and p[4]==0]
                assert len(jambs)==2 and sum(jambs)+32 == width and max(jambs)<spec['width']
                assert sorted(jambs)==([9,9.25] if height==132 else [13.4375,27])
                kind = 'entrance'
            elif wall=='W8':
                kind = 'head' if base else 'niche'
                assert height < 96 if base else width < spec['width']
            else:
                assert width < spec['width'] and base == 0
                kind = 'mask infill' if wall.startswith('M') else 'wall infill'
            frame = dict(wall=wall, position=index+1, kind=kind, standard=is_stock,
                         width=width, height=height, left=a, right=b, base=base,
                         fitTrial=wall in HOLD and not is_stock)
            if kind=='entrance':
                frame['jambWidths'] = jambs
            frames.append(frame)
    assert not stock
    n_std = sum(f['standard'] for f in frames)
    n_head = sum(f['base']>0 for f in frames)
    assert (len(frames),n_std,n_head)==(25,10,1)
    return dict(units='inches', dimensions='Outside frame width and height, before skins',
                coordinates='Position runs left to right facing the finished side. W8 extends 3⅝ inches past the visible face on each end. Base is above stage.',
                rule='One frame per top rail, counting both jambs of a doorway together.',
                status='For review. Keep gross blanks until the corner fits are approved.',
                totals=dict(frames=len(frames), standard=n_std, custom=len(frames)-n_std,
                            customAtFloor=len(frames)-n_std-n_head, customOverhead=n_head),
                excluded=dict(pillarAssemblies=list(PILLARS), other=['recess interiors','surround','trim','platform']),
                frames=frames)


def draw(schedule):
    for face, filename in [('r','segoeui'), ('b','segoeuib')]:
        pdfmetrics.registerFont(TTFont(face,'C:/Windows/Fonts/'+filename+'.ttf'))
    ink,teal,steel,rule = '#172d41','#006d6a','#466173','#b5c7cf'
    mist,pale,hot,gold,white = '#f2f5f7','#e8f4f1','#fff2dc','#9d5413','#ffffff'
    c = Canvas(str(HERE/'flat-schedule.pdf'), pagesize=(1224,792), invariant=1)
    c.setTitle('Liars at a Funeral   /   F10   /   Flat schedule')
    c.setAuthor('Theatre NorthWest scenic carpentry study')

    def label(x,y,s,size=12,color=ink,font='r',align='l',limit=None):
        w=pdfmetrics.stringWidth(s,font,size)
        assert limit is None or w<=limit, (s,w,limit)
        c.setFillColor(HexColor(color))
        c.setFont(font,size)
        c.drawString(x-{'l':0,'c':.5,'r':1}[align]*w,y,s)

    def block(x,y,w,h,fill,border=None):
        if border:
            c.setStrokeColor(HexColor(border))
            c.setLineWidth(.8)
        c.setFillColor(HexColor(fill))
        c.rect(x,y,w,h,stroke=int(bool(border)),fill=1)

    def paragraph(x,y,w,s,size=12,leading=17,color=ink):
        words=''
        for word in s.split():
            trial=(words+' '+word).strip()
            if pdfmetrics.stringWidth(trial,'r',size)>w:
                label(x,y,words,size,color)
                words=''
                y-=leading
            words=(words+' '+word).strip()
        label(x,y,words,size,color)
        if y<61:
            raise ValueError('Paragraph exceeds frame')
        return y

    label(40,753,'LIARS AT A FUNERAL    /    THEATRE NORTHWEST',11,teal,'b')
    label(1184,753,'SCENIC CARPENTRY      /      PLANNING STUDY      /      F10',11,teal,'b','r')
    block(40,741,1144,1.6,teal)
    label(40,703,'Flat schedule   /   10 standard and 15 custom frames',27,ink,'b')
    label(40,678,'Outside frame dimensions before skinning. Count each entrance as one assembly under a single top rail. The raised W8 head counts separately.',12.5,steel)
    block(940,692,244,29,hot)
    label(1062,701,'FOR REVIEW   /   HOLD CUTS',11,gold,'b','c')
    block(40,49,1144,.75,rule)
    label(40,27,'Theatre NorthWest   /   Scenic design by Hans Saefkow   /   Sheets 1–12, 16 Dec 2026   /   Shop information from Brad',10,steel)
    label(1184,27,'Planning only    •    Verify all dimensions before cutting    /    F10',10,steel,'b','r')

    frames = schedule['frames']
    custom = [f for f in frames if not f['standard']]
    W8 = [f for f in frames if f['wall']=='W8']
    assert [f['kind'] for f in W8]==['standard','niche','head','niche','standard']
    assert [f['width'] for f in W8]==[48,34.125,96.25,32.875,48] and W8[2]['base']==93
    label(40,638,'Custom frames',17,ink,'b')
    label(742,638,'14 at floor level   /   1 overhead',12,teal,'b','r')
    block(40,596,702,28,ink)
    for x,s in [(53,'QTY'),(104,'LOCATION'),(237,'WIDTH × HEIGHT'),(396,'SHOP NOTES')]:
        label(x,605,s,10.6,white,'b')
    rows = [
        ('W1 / W15','Wall infills at W2 and W14.'),
        ('W5 / W11','Trial fit at W6 and W10. Check the angled ends.'),
        ('M1 / M4','Outer mask infills at W4 and W12.'),
        ('M2 / M3','Inner mask infills against W7 and W9.'),
        ('W3 / W13','32″ arched opening. Mirror the 9″ and 9¼″ sides.'),
        ('W7 / W9','Trial fit. Mirror the 13 7/16″ and 27″ sides.'),
        ('W8 left','Left niche, seen from the audience.'),
        ('W8 right','Right niche, seen from the audience.'),
        ('W8 head','Raised frame. Set the underside at 93″.')]
    for i,(location,note) in enumerate(rows):
        if i<6:
            matches=[f for f in custom if f['wall'] in location.split(' / ')]
        else:
            matches=[W8[(1,3,2)[i-6]]]
        assert len(matches)==(2 if i<6 else 1)
        dimensions={(f['width'],f['height']) for f in matches}
        assert len(dimensions)==1
        w,h=dimensions.pop()
        for f in matches:
            custom.remove(f)
        y=596-38*(i+1)
        if i%2==0:
            block(40,y,702,38,mist)
        if matches[0]['fitTrial']:
            block(40,y,3,38,gold)
        label(64,y+13,str(len(matches)),13,ink,'b','c')
        label(104,y+13,location,13,teal,'b')
        label(237,y+13,inches(w)+' × '+inches(h),13,ink,'b',limit=156)
        label(396,y+13,note,12,steel,limit=340)
    assert not custom
    block(40,253,702,.8,rule)
    block(40,146,702,86,hot)
    block(40,146,3,86,gold)
    label(54,211,'TRIAL WIDTHS    /    KEEP THE GROSS BLANKS',11,gold,'b')
    bottom = paragraph(54,190,674,
        'Fit W5 and W11 against the 30° corners before trimming. Check W7 and W9 between the pillar fronts and W8. Each trial frame is 72 7/16″ wide with a fitted skin of 67 15/16″. Keep both 32″ door openings clear.')
    assert bottom>=155
    label(40,116,'25 wall and mask frames   /   6 separate pillars',14,ink,'b')
    bottom = paragraph(40,94,694,
        'W2, W4, W6, W10, W12 and W14 are corner assemblies. The 25 flats exclude these pillars, the recess interiors, decorative columns, mantel boxes and trim.',color=steel)
    assert bottom>=68

    label(770,638,'Standard 48″ flats',17,ink,'b')
    label(1184,638,'Back views on F09',12,teal,'b','r')
    block(770,596,414,28,teal)
    for x,s in [(783,'QTY'),(836,'HEIGHT'),(933,'LOCATION')]:
        label(x,605,s,10.6,white,'b')
    std = [f for f in frames if f['standard']]
    for i,(height,name) in enumerate([(96,'8′'),(132,'11′'),(144,'12′'),(153,'12′ 9″')]):
        walls=[f['wall'] for f in std if f['height']==height]
        place='Both ends of W8' if walls==['W8','W8'] else ', '.join(walls) or 'None at this height'
        y=596-30*(i+1)
        if i%2==0:
            block(770,y,414,30,pale)
        label(794,y+10,str(len(walls)),12.6,ink,'b','c')
        label(836,y+10,name,12.6,teal,'b')
        label(933,y+10,place,12.6,ink,limit=243)
    block(770,475,414,.8,rule)

    label(770,446,'W8    /    Frame widths from the house',14,ink,'b')
    scale=1.42
    x0=977-(W8[0]['left']+W8[-1]['right'])*scale/2
    for f in W8:
        x=x0+scale*f['left']
        w=scale*f['width']
        y=198+scale*f['base']
        h=scale*f['height']
        full=f['standard']
        block(x,y,w,h,pale if full else mist,teal if full else steel)
        centre=x+w/2
        label(centre,423,inches(f['width']),10.7,ink,'b','c',w-3)
        label(centre,y+h/2-4,'48″ flat' if full else ('Head' if f['base'] else 'Niche'),
              11,teal if full else steel,'b','c',w-3)
    label(977,265,'93″ clear',11,steel,'b','c')
    label(977,247,'to the underside',11,steel,'r','c')
    label(977,180,'259¼″ frame   /   252″ visible   /   See W08 and W14',11,steel,'b','c')
    label(770,150,'Can more standard flats fit?',14,ink,'b')
    paragraph(770,129,414,
        'The widest jamb is 27″. Every infill and niche is under 48″ wide. A 4′ × 8′ frame laid sideways above the recess would leave 12″ in height and ¼″ in width to fill. That change would require new skin backing and a revised mantel connection.',size=11.8,leading=16,color=steel)
    c.showPage()
    c.save()


if __name__=='__main__':
    schedule=audit()
    draw(schedule)
    (HERE/'flat-schedule.json').write_text(json.dumps(schedule,indent=2,ensure_ascii=False)+'\n',encoding='utf8',newline='\n')
    print('F10',schedule['totals'])
