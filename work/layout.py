"""G layout plates shared by the offline SVG viewer and the shop PDF."""
from pathlib import Path
import json,math,os,html
os.chdir(Path(__file__).resolve().parent)
exec(Path('dispo.py').read_text(encoding='utf8').split('def head(')[0].replace("'deck.pdf'","'layout.pdf'"))
c.setTitle("Liars at a Funeral | Curve centres and flat angles")
p=json.loads(Path("deck.json").read_text())
angles=json.loads(Path("flatangles.json").read_text())
pages=[];svg=[];w=1224;h=792
def text(x,y,t,size=12,col=ink,font="r",anchor="l"):
    t=str(t)
    lab(x,h-y,t,size,col,font,anchor)
    a=dict(c="middle",l="start",r="end")[anchor]
    weight=700 if font=="b" else 400
    svg.append(f'<text x="{x}" y="{y}" text-anchor="{a}" font-weight="{weight}" font-size="{size}" fill="{col}">{html.escape(t)}</text>')
def line(x,y,u,v,col=steel,th=1):
    ln(x,h-y,u,h-v,col,th)
    svg.append(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{col}" stroke-width="{th}"/>')
def rect(x,y,a,b,col):
    box(x,h-y-b,a,b,col);svg.append(f'<rect x="{x}" y="{y}" width="{a}" height="{b}" fill="{col}"/>')
def path(q,col=ink,th=1.5):
    for a,b in zip(q,q[1:]):line(*a,*b,col,th)
def pt(x,y,r=4,col=teal):
    c.setFillColor(hx(col));c.circle(x,h-y,r,stroke=0,fill=1)
    svg.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>')
def cross(x,y,r=7,col=gold):
    line(x-r,y,x+r,y,col,1.4);line(x,y-r,x,y+r,col,1.4)
def page(title,sub):
    svg.clear();svg.append('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1224 792" font-family="Segoe UI, Arial, sans-serif" role="img" aria-label="'+html.escape(title)+'">')
    rect(0,0,w,h,white)
    text(40,39,'LIARS AT A FUNERAL    /    THEATRE NORTHWEST',11,teal,"b")
    text(1184,39,'LAYOUT     /     G%02d'%(len(pages)+1),11,teal,"b","r")
    line(40,51,1184,51,teal,1.6)
    text(40,89,title,27,ink,"b")
    text(40,113,sub,12.8,steel)
    rect(941,68,243,28,hot);text(1062,87,"FOR REVIEW   /   HOLD CUTS",11,gold,"b","c")
    line(40,744,1184,744,rule)
    text(40,766,'Scenic design by Hans Saefkow    /    16 Dec 2026    /    Sheets 3–8',10,steel)
    text(1184,766,'Inches    /    Verify against full-size templates    /    Do not scale',10,steel,"b","r")
    pages.append(dict(title=title))
def done():
    c.showPage();pages[-1]['svg']=''.join(svg)+'</svg>'
def table(x,y,width,stops,header,rows,rh=32,sz=12):
    for j,row in enumerate([header]+rows):
        rect(x,y+j*rh,width,rh,ink if j==0 else (mist if j%2==1 else white))
        for i,s in enumerate(row):
            weight='b' if i==0 or not j else 'r'
            size=10.5 if not j else sz
            assert fm.stringWidth(str(s),weight,size)<(stops+[width])[i+1]-stops[i]-3, str(s)
            text(x+stops[i],y+(j+.66)*rh,s,size,white if not j else teal if not i else ink,weight)
def note(x,y,width,title,strings):
    rect(x,y,width,42+17*len(strings),pale);text(x+14,y+21,title,11,teal,'b')
    for i,s in enumerate(strings):
        assert fm.stringWidth(s,'r',11.8)<width-23,s
        text(x+14,y+42+17*i,s,11.8,ink)
import curve3 as cv
arcs=cv.arcs
err=cv.err
assert cv.points==p and len(arcs)==3 and err<.684
for i,a in enumerate(arcs):
    for q in [a['start'],a['end']]:
        assert abs(math.dist(q,a['centre'])-a['radius'])<1.e-7
    if i:
        assert a['start']==arcs[i-1]['end']
        assert abs(math.dist(a['centre'],arcs[i-1]['centre'])-abs(a['radius']-arcs[i-1]['radius']))<1.e-7
def dashed(a,b,color=axis,width=1,pattern=(5,4)):
    x,y=a;u,v=b
    ln(x,h-y,u,h-v,color,width,list(pattern))
    st=' '.join(map(str,pattern))
    svg.append(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{color}" stroke-width="{width}" stroke-dasharray="{st}"/>')
def tag(x,y,s,color=ink,size=11.5):
    span=fm.stringWidth(s,'b',size)+11
    rect(x-span/2,y-size-2,span,size+6,white)
    text(x,y,s,size,color,'b','c')
def pivot(x,y):
    pt(x,y,5.5,red);pt(x,y,4.25,white);cross(x,y,8,red)
def number(t):return f'{t:.5f}'.rstrip('0').rstrip('.')
def atX(x):
    for (a,b),(u,v) in zip(p,p[1:]):
        if a<=x<=u:return b+(v-b)*(x-a)/(u-a)
    raise ValueError(x)
def atD(d,k):
    for (a,b),(u,v) in zip(p,p[1:]):
        if k*(a+u)>0 and min(b,v)<=d<=max(b,v):return a+(u-a)*(d-b)/(v-b)
    raise ValueError((d,k))
page('Platform edge    /    three tangent arcs','Plan from above. Set the origin at the centre of W8. Measure X right or left from centreline and D downstage from W8. All dimensions are in inches.')
def mapPoint(q):return 403+3.78*q[0],220+3.78*q[1]
line(46,149,72,149,teal,3)
text(81,153,'Sheet 3 trace',11.5,ink,'b')
dashed((200,149),(232,149),red,1.8)
text(242,153,'Trial arcs',11.5,ink,'b')
pivot(367,149);text(383,153,'Pivot',11.5,ink,'b')
pt(483,149,3.6,gold);text(496,153,'Tangent point',11.5,ink,'b')
text(754,153,'P01–03   /   G02',11,steel,'b','r')
for x in range(-80,81,16):line(*mapPoint([x,0]),*mapPoint([x,114]),'#e4eaed',.65)
for y in range(0,113,16):line(*mapPoint([-84,y]),*mapPoint([84,y]),'#e4eaed',.65)
path([mapPoint(q) for q in [p[0],[-84,0],[84,0],p[-1]]],ink,2.1)
text(86,210,'X −84',11.5,ink,'b')
text(720,210,'X +84',11.5,ink,'b','r')
text(168,210,'W8 FACE    /    D 0',11,teal,'b')
text(418,238,'0, 0',11,steel,'b')
text(102,260,'STAGE RIGHT',10,steel,'b')
text(703,260,'STAGE LEFT',10,steel,'b','r')
# Common pivot rays mark tangency. Both side pivots and their joins align with C02.
for i in (0,2):
    dashed(mapPoint(cv.centres[1]),mapPoint(cv.ends[1 if i==0 else 2]),'#a15e47',1.15)
    dashed(mapPoint(cv.centres[i]),mapPoint(cv.ends[0 if i==0 else 3]),red,1.15)
dashed(mapPoint(cv.centres[1]),mapPoint([0,cv.h]),red,1.1)
dashed(mapPoint([atD(96,-1),96]),mapPoint([atD(96,1),96]),axis,1.05,(7,4))
path([mapPoint(q) for q in p],teal,3.5)
for i,a in enumerate(arcs):
    pts=cv.sweep(i,120)
    for j in range(0,120,4):
        path([mapPoint(q) for q in pts[j:j+2+(i!=1)]],red,1.85)
    pivot(*mapPoint(a['centre']))
    if i!=1:
        sx,sy=mapPoint(a['centre'])
        tag(sx,sy-33,a['id']+'    R '+number(a['radius']),red,13)
        tag(sx,sy-16,f'X {a["centre"][0]:+.0f}    D {cv.s:.3f}',red,10.8)
for i,key in enumerate(('S','T1','T2','E')):
    x,d=mapPoint(cv.ends[i]);pt(x,d,5.2,white);pt(x,d,3.9,gold)
    side=-1 if i<2 else 1
    dx=side*(24 if i in (0,3) else 41)
    dy=30 if i in (0,3) else 21
    line(x+side*4,d+3,x+dx*.78,d+dy*.78,gold,1)
    tag(x+dx,d+dy+5,key,gold,12)
tag(512,199,'C02    X 0    D '+f'{cv.c:.3f}',red,12)
tag(403,364,'C02    R '+f'{cv.R:.3f}',red,12.8)
tag(403,220+96*3.78+4,'D 96    /    NOSE JOINT',steel,10.3)
tag(152,529,'C01',teal,12);tag(654,529,'C03',teal,12)
tag(403,628,'C02',teal,12)
pt(*mapPoint((0,cv.h)),3.5,ink)
text(403,674,f'Nose    /    X 0    D {cv.h:.5f}',12.5,ink,'b','c')
text(403,721,'DOWNSTAGE    /    AUDIENCE',11,teal,'b','c')
line(768,139,768,723,rule,.8)
text(788,156,'Pivot coordinates',17,ink,'b')
table(788,169,396,[12,90,177,289],['ARC','X','D','RADIUS'],[[a['id'],*[number(t) for t in (*a['centre'],a['radius'])]] for a in arcs],29,12.4)
text(788,317,'Swing limits',17,ink,'b')
table(788,330,396,[12,83,182,282],['POINT','X','D','MEETING'],[[key,number(x),number(d),meet] for key,(x,d),meet in zip(['S','T1','T2','E'],cv.ends,['Side / C01','C01 / C02','C02 / C03','C03 / side'])],29,12)
note(788,489,396,'ALIGN THE PIVOTS',[
 'C02 sits 6.467 in. upstage of W8 on centreline.',
 'Line up C02, C01 and T1. Repeat with C02, C03 and T2.',
 'The arcs meet without a kink along each pivot line.',
 'The two end arcs meet the straight sides at S and E.'])
rect(788,614,396,110,hot)
text(802,635,'THE ORIGINAL TRACE CONTROLS',11,gold,'b')
for i,s in enumerate([
 'The three swings approximate the 63-point trace.',
 'Maximum normal gap is about 11/16 in. (under 0.684 in.).',
 'Keep the trace for stock and 3D geometry until the',
 'full-size template is approved. Compare stations on G02.']):
    text(802,655+17*i,s,11.8,ink)
done()
page('Platform edge    /    swing limits and station checks','Follow S to E from left to right on G01. Tangent directions are measured clockwise from the positive X axis, with D increasing toward the audience.')
def tang(a,q):
    x,d=q;cx,cd=a['centre']
    v=math.degrees(math.atan2(cx-x,d-cd))
    return f'{v:+.2f}°'
rows=[]
for i,a in enumerate(arcs):
    q=a['start'];u=a['end']
    rows.append([a['id'],['S to T1','T1 to T2','T2 to E'][i],*[number(t) for t in (*q,*u,*a['centre'],a['radius'])],tang(a,q),tang(a,u)])
table(40,136,1144,[12,82,187,294,403,515,621,717,823,940,1047],
      ['ARC','SWING','START X','START D','END X','END D','PIVOT X','PIVOT D','RADIUS','TAN. START','TAN. END'], rows,32,12.4)
text(40,301,'Depths at matching X stations',17,ink,'b')
text(730,301,'Inches from the W8 face',11,steel,'b','r')
rows=[]
def delta(t):return '0.000' if abs(t)<.0005 else f'{t:+.3f}'
for x in (0,8,16,24,32,40,48,56,64,cv.tx,72,76,80,82,84):
    a=atX(-x);b=atX(x);d=cv.depth3(x)
    rows.append([f'{x:.3f}' if x==cv.tx else str(x),f'{a:.3f}',f'{b:.3f}',f'{d:.3f}',delta(d-a),delta(d-b)])
table(40,318,690,[13,107,226,350,455,575],
      ['|X|','TRACE D  −X','TRACE D  +X','ARC D  ±X','ΔD  AT  −X','ΔD  AT  +X'],rows,25.5,12.2)
text(756,301,'Full-size layout',17,ink,'b')
note(756,318,428,'1    MARK THE SWING LIMITS',[
 'Mark the pivots, S, T1, T2 and E from W8. Use a temporary',
 'extension upstage for C02. Swing C01 from S to T1, then C02',
 'from T1 to T2 and C03 from T2 to E. Check that the tangent',
 'direction agrees at each join. These angles describe the edge.'])
note(756,442,428,'2    COMPARE THE DEPTHS',[
 'Read −X on the drawing left and +X on the right. Trace depths',
 'use straight interpolation between the saved sheet 3 points.',
 'ΔD is arc depth minus trace depth at the same X. Positive',
 'values place the arc farther downstage. A depth difference',
 'can exceed the normal gap where the curve is steep.'])
note(756,583,428,'3    CHECK THE NOSE JOINT AT D 96',[
 f'Trace X runs from {atD(96,-1):.3f} to +{atD(96,1):.3f} in.',
 f'The trial arcs cross this line at X ±{math.sqrt(cv.R**2-(96-cv.c)**2):.3f} in.',
 'Keep the original trace until the template is approved.',
 'Transfer the approved profile to the fascia backing and',
 'recheck the seam, bearing and edge clearances. See B01.'])
done()
page('Arch heads    /    centres and radii','Front elevations. Measure local X from the left edge of each finished face and Y up from stage level. Check the opening with a full-size template.')
text(40,155,'W3, W7, W9, W13    /    Half-ellipse',18,teal,'b')
text(660,155,'W8    /    Two circular niche heads',18,teal,'b')
def bow(cx,cy,a,b,col):
    path([(cx+a*math.cos(i*math.pi/80),cy-b*math.sin(i*math.pi/80)) for i in range(81)],col,2.7)
    for s in [-1,1]:line(cx+a*s,cy,cx+a*s,cy+40,col,2.7)
    cross(cx,cy);pt(cx,cy,2,gold)
line(83,335,566,335,axis);line(325,198,325,357,axis)
bow(325,335,224,119,teal)
text(325,202,'Peak 84¼',12,ink,'b','c');text(333,272,'8½',13,ink,'b')
text(436,326,'16',13,ink,'b','c')
f=math.sqrt(16**2-8.5**2)
for side in (-1,1):
    pt(325+side*14*f,335,4,gold)
    text(325+side*14*f,354,'F1' if side<0 else 'F2',11,gold,'b','c')
text(325,355,'Centre Y 75¾',11,gold,'b','c')
text(325,386,'32 in. rough    /    Horizontal half-axis 16    /    Rise 8½',12,steel,'b','c')
line(741,335,1094,335,axis);line(918,180,918,361,axis)
bow(918,335,8.25*17,8.25*17,gold);bow(918,335,6.5*17,6.5*17,teal)
line(918,335,996.13,256.87,teal,1.2)
text(983,304,'R 6½',12,teal,'b');text(1033,223,'R 8¼ trim',12,gold,'b')
text(918,355,'Centre Y 78½',11,gold,'b','c')
text(918,386,'13 in. rough    /    Sill 38¾    /    Peak 85',12,steel,'b','c')
doors=[['W3',25],['W7',30.5],['W9',43],['W13',25.25]]
table(40,414,557,[12,105,211,319,437],['FLAT','CENTRE X','CENTRE Y','LEFT FOCUS X','RIGHT FOCUS X'],[[k,f'{x:g}','75.75',f'{x-f:.3f}',f'{x+f:.3f}'] for k,x in doors],30)
table(630,414,554,[13,135,251,356,444],['NICHE','CENTRE X','CENTRE Y','INNER R','OUTER R'],[['W8 left','56.50','78.50','6.50','8.25'],['W8 right*','196.75','78.50','6.50','8.25']],30)
text(642,529,'* Right offset mirrors the nominal jamb gap. Check both walls of each recess.',11.4,steel)
text(642,550,'The outer radius assumes a concentric 1¾ in. casing as drawn on sheet 5.',11.4,steel)
note(40,587,557,'ELLIPSE FROM TWO PINS',[
 'Use the two foci at Y 75¾. Hold the sum of distances from the pencil to',
 'the pins at 32 in. Trace the upper half. Each focus is 13.555 in. from centre.',
 'The 8½ in. rise comes from the vector profile. The written peak fixes the',
 'spring height. A single compass radius would change the head shape.'])
note(630,587,554,'DIMENSION CHECK    /    CONFIRM BEFORE CUTTING',[
 'The printed 13 in. opening gives R 6½. The traced opening is 12⅞ wide,',
 'giving R 6 7/16 and about R 8 3/16 outside. Traced centres are about',
 '(56.61, 78.51) and (196.69, 78.51). The model follows the nominal table.',
 'See B02. Check clearances with the ⅛ in. liner and casing on the template.'])
done()
page('Flat angles    /    plan from above','Use the W8 face as 0°. Looking down, clockwise is positive. X runs right and D downstage. The audience is at the bottom of this page.')
cx=415;cy=194;k=1.30
def A(x,d):return cx+k*x,cy+k*d
line(cx,149,cx,456,rule)
path([A(x,d) for x,d in [[-84,0]]+p+[[84,0]]],axis,1.2)
for a in angles:
    key=a['id'];(x,y),(u,v)=a['sampleXD'];s=1 if x+u>0 else -1
    mask=key.startswith('M');pillar=a['second']!=None
    color=gold if pillar else '#4186a3' if mask else teal if abs(a['angle'])==30 else ink
    line(*A(x,y),*A(u,v),color,6 if pillar else 4)
    X,Y=A((x+u)/2,(y+v)/2)
    dx,dy=(0,-12) if mask or key in ('W1','W8','W15') else (24*s,4) if abs(a['angle'])==90 else (0,-14)
    if pillar:dx,dy=0,21
    text(X+dx,Y+dy,key,11.7,color,'b','c')
    if abs(a['angle'])==30:
        sx,sy=A(-187.6 if s<0 else 187.6,107.6)
        line(sx,sy,sx-s*86,sy,axis,1)
        path([(sx-s*40*math.cos(j*math.pi/180),sy-40*math.sin(j*math.pi/180)) for j in range(31)],gold,1.6)
        text(sx-s*65,sy-9,'30°',12,gold,'b','c')
text(cx,439,'AUDIENCE',11,steel,'b','c')
def deg(t):return ('+' if t>0 else '')+str(t)+'°'
rows=[[a['id'],deg(a['angle']),('Setback 0°, reveal 90°' if a['id'] in ('W4','W12') else 'Return '+deg(a['second']) if a['second']!=None else 'Mask' if a['id'][0]=='M' else '60° to side axes' if abs(a['angle'])==30 else 'Perpendicular to W8' if a['angle'] else 'Parallel to W8')] for a in angles]
table(814,141,370,[12,88,167],['FLAT','AXIS','SECOND FACE OR CHECK'],rows,29,11.7)
note(40,474,744,'SET OUT THE TWO DIAGONALS',[
 'W5 and W11 are each 30° to W8 and 60° to a perpendicular wall. From the downstage end, a 48 in. run',
 'along either face moves 41.57 in. horizontally toward centre and 24 in. upstage. Check both diagonals',
 'against the full plan. Opposite signs on 90° entries indicate parallel runs traced in opposite directions.'])
note(40,588,744,'PILLARS AND RETURNS',[
 'These are face directions. A saw setting depends on the joint, stock, overlap and finished thickness.',
 'Verify the angled backs at W4 and W12 separately. The scaled rear line is about 30.2° with a disputed',
 'length. Template the mitres. The blue masks come from the dressed plan on sheet 4.',
 'Use W01 to locate the flats and F03 to compare pillar frames.'])
done()
c.save()
Path("layout.json").write_bytes(json.dumps(dict(pages=pages,angles=angles,arcs=arcs,doors=doors),ensure_ascii=False).encode("utf8"))
print('G01–04',len(arcs),'arcs. Max normal discrepancy',err)

