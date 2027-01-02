"""W10–11, executed inside alcoves.py after the pillar detail."""
import surround as su
from collections import Counter

def surround_pages():
    wood, outline, goldwood = '#aadcd2', '#17605e', '#f5ca8d'
    skin, face = '#A34429', '#f1cab8'
    def inch(n):
        return number(n)+'″'
    def dotted(a,b,u,v):
        line(a,b,u,v,steel,.85,[1.3,2.25])
    header(10,'W8   /   Columns and mantel',
           'Proposed scenic surround. Fit frames to bare W8 timber before skinning. Check rear screw access. The two columns start at the trial 9″ deck level.',
           'Sheets 5, 6 and 9    /    Stock on W11')
    label(36,653,'Audience view   /   Left open, right skinned',15.2,ink,'b')
    swatch(410,653,wood,'Frame')
    swatch(498,653,face,'1/8″ skin')
    k=4.12
    X=lambda x:326+(x-126.625)*k
    Y=lambda y:145+y*k
    for a,b,z,ht in [(65.5,187.75,611,101),(77.375,175.875,632,109)]:
        for edge in (a,b):dotted(X(edge),Y(ht)+3,X(edge),z+4)
        dimension(X(a),X(b),z,inch(b-a),size=11.4)
    for y in (9,24,48,72,93,101,109):
        dotted(57,Y(y),X(77 if y in (24,48,72) else 184)+2,Y(y))
        label(54,Y(y)-4,inch(y),10.6,steel,'b','r')
    rect(X(64),Y(0),125*k,9*k,mist,rule,.8)
    label(326,Y(4.5)-4,'Platform   /   9″ trial rise',11.7,steel,'b','c')
    for p in su.parts:
        if p['kind']=='skin' or p['role']=='lip':continue
        x,y,d,w,h,t=p['box']
        rect(X(x),Y(y),w*k,h*k,goldwood if p['role'] in ('rail','base rail','cap') else wood,outline,.55)
    for p in su.parts:
        if p['kind']!='skin' and p['role']!='lip':continue
        x,y,d,w,h,t=p['box']
        if x+w<=126.625:continue
        left=max(x,126.625)
        rect(X(left),Y(y),(x+w-left)*k,h*k,face if p['kind']=='skin' else goldwood,skin,.55)
    line(326,Y(93),326,Y(109),white,1.3)
    # Contact centrelines show the bare target, not a screw pattern.
    for q in su.lands:
        if q['x']<126.625:
            x,y=X(q['x']),Y(q['y'])
            poly([(x,y+4),(x+4,y),(x,y-4),(x-4,y)],gold,white,.7)
    label(326,Y(82),'Keep the recess clear',14,teal,'b','c')
    label(326,Y(76),'96 1/4″ wide × 93″ above stage',12,ink,'b','c')
    label(326,Y(65),'Remove W8 face skin only in these four areas.',11.4,ink,'b','c')
    table(147,Y(61),358,[8,100,167,232,300],['UNIT','LEFT','BASE','WIDTH','HEIGHT'],
          [[name,*map(inch,q)] for name,q in zip(['Left','Right','Lower','Upper'],su.cutouts)],19.5,10.65)
    label(326,Y(32),'X from W8 left. Height above stage.',11.1,steel,'r','c')
    label(326,Y(28),'Diamonds mark rear contact centres on the open half.',10.7,gold,'b','c')
    dimension(X(78.5),X(174.75),Y(19),'96 1/4″ clear',size=11.5)
    callout(36,59,563,71,'REAR SCREW ACCESS   /   COLUMN CONTACTS',
            'Check through W8 toggles into matching rails at 24″, 48″ and 72″. Column centres are 73⅞″ and 179⅜″. Dry-fit and mark before lining. Confirm edge distances and attachment design.',False,10.8)
    line(616,59,616,667,rule,.85)
    label(637,652,'Base   /   Left column at 17½″ above stage',15,ink,'b')
    label(637,633,'Plan beneath the shoulder. Mirror the right base.',11.2,steel)
    px=lambda x:675+(x-68)*22
    py=lambda d:576+d*22
    rect(px(68),py(.125),10.5*22,14,mist)
    label(px(73.25),py(.125)+4,'W8    /    framing plane',10,steel,'b','c')
    for p in su.parts:
        x,y,d,w,h,t=p['box']
        if p['unit']=='L' and y<=17.5<y+h:
            col=skin if p['kind']=='skin' else goldwood if p['role']=='base rail' else wood
            rect(px(x),py(d),w*22,t*22,col,skin if p['kind']=='skin' else outline,.75)
    for x in (68,78.5):dotted(px(x),py(.125),px(x),608)
    dimension(px(68),px(78.5),605,'10 1/2″')
    dimension(py(-4.75),py(0),656,'4 3/4″',True)
    for d in (0,-4.75):dotted(653,py(d),px(68),py(d))
    label(px(73.875),py(-1.6),'Bare stiles',11,steel,'b','c')
    label(px(73.875),py(-4.15),'9″ front rail',10,ink,'b','c')
    label(932,610,'Screw base rails to bare stiles',12,teal,'b')
    paragraph(932,591,255,'Start 1¼″ rips at 9″ and 17⅛″ from stage. Screw from front and outer side into bare stiles. Check driver clearance and crossing screws.',11.2,ink,14)
    paragraph(932,521,255,'Cap at 18″. Fit 75″ skins above on a 9¼″ × 3½″ shaft. Keep the opening clear. Check deck contact.',11.2,steel,14)
    line(637,456,1188,456,rule,.8)
    label(637,431,'Mantel   /   Section through an upright',15,ink,'b')
    label(637,411,'Audience at left. Repeat for both tiers.',11.2,steel)
    px=lambda d:817+32*d
    py=lambda y:119+32*(y-93)
    rect(px(.125),py(93),17,8*32,mist)
    label(px(.125)+12,py(97),'W8 framing plane',10.3,steel,'b','c',90)
    for p in su.parts:
        x,y,d,w,h,t=p['box']
        if p['unit']=='M1' and x<=102.625<x+w:
            col=skin if p['kind']=='skin' else goldwood if p['role'] in ('lip','cap','rail') else wood
            rect(px(d),py(y),t*32,h*32,col,outline if col!=skin else skin,.65)
    dimension(py(93),py(101),666,'8″',True)
    for y in (93,101):dotted(663,py(y),px(-4 if y==101 else -1.5),py(y))
    dimension(px(-4),px(0),387,'4″')
    dimension(px(-1.5),px(0),98,'1 1/2″')
    for d in (-1.5,0):dotted(px(d),py(93),px(d),94)
    label(859,384,'Removable tiers   /   Check rear screw access',12,teal,'b')
    paragraph(859,365,325,'Check rear access through W8 stiles at X 102⅝″ and 150⅝″ into box uprights at 97″ and 105″ high. Support each tier independently for fit and strike.',11.4,ink,15.6)
    label(859,287,'Upright centres from each tier’s left end',11.7,teal,'b')
    for i,row in enumerate(su.stations):
        label(859,267-21*i,('Lower  ' if not i else 'Upper  ')+', '.join(map(inch,row)),9.75,ink,width=328)
    label(859,223,'Face and soffit seams at 85⅛″ lower and 61¼″ upper.',11.1,steel)
    callout(858,60,330,144,'HOLD FOR FULL-SIZE FIT',
            'Check the 8″ × 4″ profile and 9″ × 1¼″ base against sheet 9. Finish bevels and flutes are omitted. Rear contacts are trial locations only. Verify screw design, installation access, overhead support and retention before cutting.',True,11.1)
    c.showPage()

    header(11,'W8   /   Surround stock and cuts',
           'Additional material for the W10 detail. Allow 1/8″ for each saw cut. Retain the two long strips from W8C and W8G before trimming those sheets.',
           'Two columns    /    Two mantel tiers')
    label(36,652,'Timber   /   Eight more 12′ boards of 1×4',15,ink,'b')
    def rows(kind):
        counts=Counter((p['note'],p['length'],p['width'],p['source']) for p in su.parts if p['kind']==kind)
        return [[name,inch(n),inch(w),str(q),source] for (name,n,w,source),q in counts.items()]
    stops=[9,196,286,363,431]
    headings=['PART','LENGTH','WIDTH','QTY','SOURCE']
    bottom=table(36,635,531,stops,headings,rows('frame'),18,11.1)
    label(36,bottom-27,'Skins   /   One more 48″ × 96″ sheet of 1/8″',14.7,ink,'b')
    end=table(36,bottom-40,531,stops,headings,rows('skin'),16.8,10.7)
    assert end>65,end
    line(587,60,587,661,rule,.8)
    label(608,652,'Board allocation   /   54 pieces',15,ink,'b')
    for y,t,body in [
        (628,'A    /    Four boards','From each board cut one upright at 84″. Cut three, three, two and two 7 1/2″ rails respectively. Save the four tails.'),
        (577,'A    /    Rip the tails','Rip tails 1 and 2 into pairs of 1 1/2″ strips. Cut five, five and three short uprights from three strips. Rip the fourth to 3/4″ for 13 lip blocks. Rip 1¼″ from tails 3 and 4. Cut two 9″ fronts and two 4⅝″ sides per strip.'),
        (496,'B    /    Two boards','Crosscut 122¼″ and 98½″ tops, then rip to 3⅜″. Save both full-width ends for F07.'),
        (454,'C    /    Two boards','Rip two 1½″ strips per board. Cut a bottom and lip per tier. Save the two 45⅜″ drops for F07.')]:
        label(608,y,t,11.5,teal,'b')
        paragraph(608,y-16,577,body,11.1,ink,14.4)
    line(608,407,1188,407,rule,.8)
    label(608,383,'Sheet N   /   Cut along the 96″ direction',14.6,ink,'b')
    z=4.4
    X=649
    Y=142
    rect(X,Y,z*96,z*48,mist,steel,.75)
    top=Y+48*z
    for j,row in enumerate(su.skin_rows):
        left=X
        for n,w in row:
            rect(left,top-w*z,n*z,w*z,face if w>=6 else wood,outline,.55)
            if w>=4:
                label(left+n*z/2,top-w*z/2-3,inch(n),9.6,ink,'b','c')
            left+=(n+.125)*z
        if j<5:
            label(X-6,top-row[0][1]*z/2-3,inch(row[0][1]),9.8,steel,'b','r')
        top-=(row[0][1]+.125)*z
    paragraph(1084,342,102,'Trim the short base pieces to the listed widths.',10.7,steel,14.5)
    paragraph(1084,258,102,'Last three rows are 1¾″ wide. Cut shoulder strips from the last two tails.',10.7,steel,14.5)
    callout(608,60,580,68,'SHEETS 17 AND 13    /    SAVE THE COLUMN CUTOUTS',
            'Recover two 3½″ × 75″ side skins per 9¼″ × 84″ cutout. Trim away kerf and damaged edges first. Verify four continuous pieces. Finish trim is extra.',False,11.1)
    c.showPage()

surround_pages()
