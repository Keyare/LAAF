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
           'Proposed scenic surround. Fix the frames to exposed W8 timber before fitting the skins. The two columns start at the trial 9″ deck level.',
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
    label(326,Y(82),'Keep the recess clear',14,teal,'b','c')
    label(326,Y(76),'96 1/4″ wide × 93″ above stage',12,ink,'b','c')
    label(326,Y(65),'Remove W8 face skin only in these four areas.',11.4,ink,'b','c')
    table(147,Y(61),358,[8,100,167,232,300],['UNIT','LEFT','BASE','WIDTH','HEIGHT'],
          [[name,*map(inch,q)] for name,q in zip(['Left','Right','Lower','Upper'],su.cutouts)],19.5,10.65)
    label(326,Y(32),'Left offsets start at the left edge of W8.',11.1,steel,'r','c')
    label(326,Y(28),'Measure heights from stage level.',11.1,steel,'r','c')
    dimension(X(78.5),X(174.75),Y(19),'96 1/4″ clear',size=11.5)
    callout(36,59,563,71,'KEEP BOTH BASES OUT OF THE OPENING',
            'Over the column skins, each 9″ base adds 1 1/4″ at the front and outside only. The inside edge stays flush with the opening. Verify the deck, base fit and casket route in place.',False,11.1)
    line(616,59,616,667,rule,.85)
    label(637,652,'Column   /   Plan above the base',15,ink,'b')
    label(637,633,'Left shown. Reverse the base on the right.',11.2,steel)
    px=lambda x:670+(x-69.25)*26
    py=lambda d:574+d*26
    rect(px(68.75),py(.125),10.25*26,15,mist)
    label(px(73.875),py(.125)+4,'W8   /   framing plane',10,steel,'b','c')
    for p in su.parts:
        x,y,d,w,h,t=p['box']
        if p['unit']=='L' and y<=32<y+h:
            rect(px(x),py(d),w*26,t*26,skin if p['kind']=='skin' else wood,
                 skin if p['kind']=='skin' else outline,.75)
    for x in (69.25,78.5):dotted(px(x),py(.125),px(x),614)
    dimension(px(69.25),px(78.5),609,'9 1/4″')
    dimension(py(-3.5),py(0),653,'3 1/2″',True)
    for d in (0,-3.5):dotted(651,py(d),px(69.25),py(d))
    label(px(73.875),py(-1.8),'Open between rails',11,steel,'b','c')
    label(942,590,'Two 84″ uprights',12.3,teal,'b')
    paragraph(942,570,243,'Fit five 7 1/2″ rails between them. Keep the end rails flush. Centre the other three at 24″, 48″ and 72″ above stage.',11.3,ink,15)
    paragraph(942,498,243,'Both 3 1/2″ side skins meet the back of the front skin.',11.2,steel,15)
    line(637,456,1188,456,rule,.8)
    label(637,431,'Mantel   /   Section through an upright',15,ink,'b')
    label(637,411,'Audience at left. Repeat for both tiers.',11.2,steel)
    px=lambda d:817+32*d
    py=lambda y:119+32*(y-93)
    rect(px(.125),py(93),17,8*32,mist)
    label(px(.125)+12,py(97),'W8 framing plane',10.3,steel,'b','c',90)
    for p in su.parts:
        x,y,d,w,h,t=p['box']
        if p['unit']=='M1' and x<=86.5<x+w:
            col=skin if p['kind']=='skin' else goldwood if p['role'] in ('lip','cap','rail') else wood
            rect(px(d),py(y),t*32,h*32,col,outline if col!=skin else skin,.65)
    dimension(py(93),py(101),666,'8″',True)
    for y in (93,101):dotted(663,py(y),px(-4 if y==101 else -1.5),py(y))
    dimension(px(-4),px(0),387,'4″')
    dimension(px(-1.5),px(0),98,'1 1/2″')
    for d in (-1.5,0):dotted(px(d),py(93),px(d),94)
    label(859,384,'One box per tier',12.2,teal,'b')
    paragraph(859,365,325,'Rip the top to 3 3/8″. Set a 1 1/2″ lip on its front edge. Fit a short block behind the lip at each upright. Skin the face and the underside of the lip.',11.4,ink,15.6)
    label(859,287,'Upright centres from each tier’s left end',11.7,teal,'b')
    for i,row in enumerate(su.stations):
        label(859,267-21*i,('Lower    ' if not i else 'Upper    ')+', '.join(map(inch,row)),11.2,ink,width=328)
    label(859,223,'Lower seam at 84″. Upper seam at 57″ from its left end.',11.1,steel)
    callout(858,60,330,144,'HOLD FOR FULL-SIZE FIT',
            'Sheet 9 gives an 8″ × 4″ mantel profile and 9″ × 1 1/4″ base trim. The widths follow the proportions on sheet 5. These square steps omit the finish bevels and flutes. Confirm the profile, backing, fixings and overhead restraint before cutting.',True,11.1)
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
    bottom=table(36,635,531,stops,headings,rows('frame'),19.15,11.1)
    label(36,bottom-27,'Skins   /   One more 48″ × 96″ sheet of 1/8″',14.7,ink,'b')
    end=table(36,bottom-40,531,stops,headings,rows('skin'),18.15,10.9)
    assert end>65,end
    line(587,60,587,661,rule,.8)
    label(608,652,'Board allocation   /   54 pieces',15,ink,'b')
    for y,t,body in [
        (628,'A    /    Four boards','From each board cut one upright at 84″. Cut three, three, two and two 7 1/2″ rails respectively. Save the four tails.'),
        (577,'A    /    Rip the tails','Rip tails 1 and 2 into pairs of 1 1/2″ strips. Cut five, five and three short uprights from three strips. Rip the fourth to 3/4″ for 13 lip blocks. Rip one 1 1/8″ strip from each remaining tail for the four front and four side base rails.'),
        (496,'B    /    Two boards','Rip each to 3 3/8″. Cut one top at 122 1/4″ and the other at 98 1/2″.'),
        (454,'C    /    Two boards','Rip each into two 1 1/2″ strips. One pair makes the lower bottom and lip. The other pair makes the upper bottom and lip.')]:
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
    paragraph(1084,258,102,'The last three rows are 1 3/4″ wide for the lip strips. Cut both inner returns after the 57″ strip.',10.7,steel,14.5)
    callout(608,60,580,68,'SHEETS 17 AND 13    /    SAVE THE COLUMN CUTOUTS',
            'Each 9 1/4″ × 84″ area yields two 3 1/2″ × 84″ returns. Keep the full length intact. Check the blanks before cutting sheet N. Counts exclude decorative finish trim.',False,11.1)
    c.showPage()

surround_pages()
