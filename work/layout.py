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
def inch(value, signed=False):
    """Keep unrounded coordinates in the model and round each label only once."""
    ticks=math.floor(abs(value)*16+.5)
    whole,numer=divmod(ticks,16)
    frac=' '+str(Fraction(numer,16)) if numer else ''
    sign='−' if value<0 and ticks else '+' if signed and ticks else ''
    return sign+((str(whole) if whole or not numer else '')+frac).strip()+'″'
def dot(a,b,color=steel,width=1.05):
    dashed(a,b,color,width,(1.55,2.7))
def arrowhead(tip,tail,color=steel):
    x,y=tip
    angle=math.atan2(tail[1]-y,tail[0]-x)
    for s in (-1,1):
        line(x,y,x+8*math.cos(angle+s*.36),y+8*math.sin(angle+s*.36),color,1.35)
def dimension(a,b,label,offset=(0,0),size=13):
    dot(a,b)
    arrowhead(a,b);arrowhead(b,a)
    tag((a[0]+b[0])/2+offset[0],(a[1]+b[1])/2+offset[1]+4,label,ink,size)
def across(x1,x2,y,base,value,size=13):
    sign=1 if base<y else -1
    for x in (x1,x2):
        dot((x,base+sign*4),(x,y+sign*6),axis)
    dimension((x1,y),(x2,y),inch(value),size=size)
def radius(centre,end,value,pos=.55,color=red,size=12.8):
    dot(centre,end,color,1.4)
    arrowhead(end,centre,color)
    x,y=(a+(b-a)*pos for a,b in zip(centre,end))
    tag(x,y+4,inch(value)+' radius',color,size)
def atX(x):
    for (a,b),(u,v) in zip(p,p[1:]):
        if a<=x<=u:return b+(v-b)*(x-a)/(u-a)
    raise ValueError(x)
def atD(d,k):
    for (a,b),(u,v) in zip(p,p[1:]):
        if k*(a+u)>0 and min(b,v)<=d<=max(b,v):return a+(u-a)*(d-b)/(v-b)
    raise ValueError((d,k))

page('Platform edge    /    three curve centres','Plan view with the audience below. Measure from the straight back edge at W8 and the platform centreline. Dimensions round to the nearest 1/16″.')
def mapPoint(q):return 420+3.72*q[0],246+3.72*q[1]
left,centre,right=map(mapPoint,cv.centres)
cx,cy=centre
lx,rx=left[0],right[0]
sy=right[1]
bx,by=mapPoint((-cv.w,0))
ex=mapPoint((cv.w,0))[0]
nose=mapPoint((0,cv.h))

# The saved trace remains the deck edge. All witness points come from unrounded geometry.
path([mapPoint(q) for q in [p[0],[-cv.w,0],[cv.w,0],p[-1]]],ink,2.1)
path([mapPoint(q) for q in p],teal,3.5)
for i in range(3):
    pts=cv.sweep(i,120)
    for j in range(0,120,4):
        path([mapPoint(q) for q in pts[j:j+2+(i!=1)]],red,1.8)
for join in cv.ends[1:3]:dashed(centre,mapPoint(join),axis,.95,(7,4))
dashed(mapPoint((atD(96,-1),96)),mapPoint((atD(96,1),96)),axis,1,(7,4))
across(bx,ex,164,by,2*cv.w)
text(cx,147,'Overall width',11.5,steel,'b','c')
text(ex-12,by-8,'W8    /    STRAIGHT BACK EDGE',11,ink,'b','r')
text(cx+15,cy+4,'Nose centre',12.4,red,'b')
dot((cx-7,cy),(300,cy),axis)
dimension((306,cy),(306,by),inch(-cv.c),(-43,0))
for n,s in enumerate((-1,1)):
    x=lx if s<0 else rx
    edge=bx if s<0 else ex
    side=edge+s*44
    dot((edge+s*4,by),(side+s*6,by),axis)
    dot((x+s*6,sy),(side+s*6,sy),axis)
    dimension((side,by),(side,sy),inch(cv.s),size=12.6)
    across(x,cx,347,sy,cv.a)
    tag(x,sy-16,('Left' if s<0 else 'Right')+' centre',red,12.5)
    radius((x,sy),mapPoint(cv.sweep(n*2,100)[30 if n==0 else 70]),cv.r,.55)
radius(centre,nose,cv.R,.58)
tag(cx,294,'CENTRELINE',steel,10.8)
tag(cx,by+96*3.72+4,'Nose joint    /    96″ from back',steel,11.2)
for q in (left,centre,right):pivot(*q)
for i,key in enumerate(('Start','Join 1','Join 2','End')):
    x,y=mapPoint(cv.ends[i])
    pt(x,y,5.2,white);pt(x,y,3.9,gold)
    side=-1 if i<2 else 1
    dx=side*(29 if i in (0,3) else 40)
    dy=32 if i in (0,3) else 26
    line(x+side*4,y+3,x+dx*.78,y+dy*.78,gold,1)
    tag(x+dx,y+dy+5,key,gold,12.2)
text(cx,nose[1]+24,'Nose    /    '+inch(cv.h)+' from back',12.5,ink,'b','c')
text(cx,726,'DOWNSTAGE    /    AUDIENCE',11,teal,'b','c')

line(826,139,826,723,rule,.8)
text(848,154,'Mark the three centres',17,ink,'b')
for i,(title,rows) in enumerate([
    ('LEFT AND RIGHT',[
        f'Mark {inch(cv.a)} each side of the centreline.',
        f'Measure {inch(cv.s)} towards the audience from',
        f'the straight back edge. Use a {inch(cv.r)} radius.']),
    ('NOSE',[
        'Extend the centreline behind the straight back',
        f'edge by {inch(-cv.c)}. Set the pivot on that extension.',
        f'Use a {inch(cv.R)} radius for the middle arc.']),
    ('WHERE THE CURVES MEET',[
        'Draw a line through the nose centre and each',
        'side centre. Extend each line to the curve.',
        'Change pivots at these two joins. See G02.'])]):
    note(848,170+104*i,336,title,rows)
line(848,506,878,506,teal,3);text(889,510,'Sheet 3 trace',11.8,ink,'b')
dashed((1021,506),(1051,506),red,1.8);text(1061,510,'Trial arcs',11.8,ink,'b')
pivot(862,540);text(889,544,'Centre',11.8,ink,'b')
pt(1036,540,4,gold);text(1061,544,'Swing limits',11.8,ink,'b')
rect(848,574,336,150,hot)
text(862,599,'THE ORIGINAL TRACE CONTROLS',11,gold,'b')
for i,s in enumerate([
 'These three arcs approximate the 63-point trace.',
 f'The largest gap across the curve is about {inch(cv.err)}.',
 'Rounded dimensions may differ by 1/16″ when',
 'added. Check the full-size template before cutting.',
 'The model and stock list use the trace. See P01–03.']):
    text(862,623+18*i,s,11.8,ink)
done()
page('Platform edge    /    where to change pivots','Use the straight back edge at W8 for all depths. Left and right refer to the plan on G01. The angle follows the edge clockwise from a line running to the right.')
def tang(a,q):
    x,d=q;cx,cd=a['centre']
    v=math.degrees(math.atan2(cx-x,d-cd))
    return f'{v:+.2f}°'
def offset(x):
    return inch(abs(x))+(' left' if x<0 else ' right' if x>0 else ' on centre')
rows=[]
for i,a in enumerate(arcs):
    q=a['start'];u=a['end']
    rows.append([['Left','Nose','Right'][i],['Start to Join 1','Join 1 to Join 2','Join 2 to End'][i],
                 offset(q[0]),inch(q[1]),offset(u[0]),inch(u[1]),inch(a['radius']),tang(a,q),tang(a,u)])
table(40,136,1144,[12,100,243,390,526,673,808,923,1030],
      ['PIVOT','SWING','START FROM CENTRE','START DEPTH','END FROM CENTRE','END DEPTH','RADIUS','START ANGLE','END ANGLE'],rows,32,12.4)
text(40,301,'Depths at matching distances from centreline',17,ink,'b')
text(730,301,'Nearest 1/16″',11,steel,'b','r')
rows=[]
for x in (0,8,16,24,32,40,48,56,64,cv.tx,72,76,80,82,84):
    a=atX(-x);b=atX(x);d=cv.depth3(x)
    rows.append([inch(x),inch(a),inch(b),inch(d),inch(d-a,True),inch(d-b,True)])
table(40,318,690,[13,110,227,351,457,574],
      ['OFFSET','LEFT TRACE','RIGHT TRACE','TRIAL ARC','LEFT CHANGE','RIGHT CHANGE'],rows,25.5,12.2)
text(756,301,'Full-size layout',17,ink,'b')
note(756,318,428,'1    MARK THE SWING LIMITS',[
 'Locate the three centres as shown on G01. Mark the start, both',
 'joins and the end using the table above. At each join the two',
 'curves should meet smoothly at the same angle. The angles',
 'describe the direction of the edge as you move left to right.'])
note(756,442,428,'2    COMPARE THE DEPTHS',[
 'Measure the offset to each side of centreline and check the depth',
 'from the straight back. A positive change puts the trial arc closer',
 'to the audience. Near the sides, the change in depth can exceed',
 'the gap measured across the curve. Each value is rounded',
 'independently from the saved geometry.'])
note(756,583,428,'3    CHECK THE NOSE JOINT AT 96″ FROM THE BACK',[
 f'The trace crosses at {offset(atD(96,-1))} and {offset(atD(96,1))} of centre.',
 f'The trial arcs cross at {inch(math.sqrt(cv.R**2-(96-cv.c)**2))} on each side of centre.',
 'Keep the original trace until the template is approved.',
 'Transfer the approved profile to the plywood deck and',
 'recheck the seam, bearing and edge clearances. See B01.'])
done()

page('Arch heads    /    centres and radii','Front elevations. Measure horizontal positions from the left edge of each finished face and heights up from stage level. Dimensions round to the nearest 1/16″.')
text(40,155,'W3, W7, W9, W13    /    Half-ellipse',18,teal,'b')
text(660,155,'W8    /    Two circular niche heads',18,teal,'b')
def bow(cx,cy,a,b,col):
    path([(cx+a*math.cos(i*math.pi/80),cy-b*math.sin(i*math.pi/80)) for i in range(81)],col,2.7)
    for s in [-1,1]:line(cx+a*s,cy,cx+a*s,cy+26,col,2.7)
cx=302;cy=326
half=16;rise=8.5;scale=14;da=half*scale;db=rise*scale
f=math.sqrt(half**2-rise**2)
dot((cx-da-18,cy),(cx+da+22,cy),axis)
dashed((cx,cy-db-12),(cx,cy+7),axis)
dot((cx+4,cy-db),(576,cy-db),axis)
dot((cx+da,cy),(576,cy),axis)
dimension((570,cy-db),(570,cy),inch(rise))
bow(cx,cy,da,db,teal)
text(cx,184,'Peak at 84 1/4″',12,ink,'b','c')
dimension((cx,cy),(cx+da,cy),inch(half))
for side in (-1,1):
    pt(cx+side*scale*f,cy,4,gold)
    text(cx+side*scale*f,cy+18,'Left pin' if side<0 else 'Right pin',11,gold,'b','c')
cross(cx,cy);pt(cx,cy,2,gold)
text(cx,cy+18,'Centre at 75 3/4″',11,gold,'b','c')
across(cx-da,cx+da,381,cy+26,32)
cx=910;scale=17
inner=6.5*scale;outer=8.25*scale
dot((cx-outer-28,cy),(cx+outer+28,cy),axis)
dashed((cx,cy-outer-13),(cx,cy+7),axis)
bow(cx,cy,outer,outer,gold);bow(cx,cy,inner,inner,teal)
radius((cx,cy),(cx-inner/math.sqrt(2),cy-inner/math.sqrt(2)),6.5,.53,teal,11.5)
radius((cx,cy),(cx+outer/math.sqrt(2),cy-outer/math.sqrt(2)),8.25,.52,gold,11.5)
cross(cx,cy);pt(cx,cy,2,gold)
text(cx,cy+18,'Centre at 78 1/2″',11,gold,'b','c')
across(cx-inner,cx+inner,381,cy+26,13)
text(1075,233,'Peak at 85″',12,ink,'b')
text(1075,254,'Sill at 38 3/4″',12,ink,'b')
# Keep the drawing and fitted origins separate. The viewer checks these against
# the physical opening and trimRange at build time.
entrances={'W3':(9,2.875),'W7':(13.4375,4.375),'W9':(27,.125),'W13':(9.25,0)}
doors=[[name,left+half-trim] for name,(left,trim) in entrances.items()]
table(40,414,557,[12,90,205,327,439],['FLAT','CENTRE OFFSET','CENTRE HEIGHT','LEFT PIN','RIGHT PIN'],[[k,inch(x),inch(75.75),inch(x-f),inch(x+f)] for k,x in doors],30)
table(630,414,554,[13,117,231,351,449],['NICHE','CENTRE OFFSET','CENTRE HEIGHT','INNER RADIUS','TRIM RADIUS'],[[k,inch(x),inch(78.5),inch(6.5),inch(8.25)] for k,x in [('W8 left',56.5),('W8 right*',196.75)]],30)
text(642,529,'* Right offset mirrors the nominal jamb gap. Check both walls of each recess.',11.4,steel)
text(642,550,'The outer radius assumes a concentric 1 3/4″ casing as drawn on sheet 5.',11.4,steel)
note(40,587,557,'ELLIPSE FROM TWO PINS    /    MARK BOTH AT 75 3/4″',[
 'Use the fitted left skin edge. On W7 the centre is 29 7/16″ from the bare left end.',
 f'Each pin is {inch(f)} from the centre. Keep the sum of the distances from the',
 'pencil to both pins at 32″ and trace the upper half. The profile gives an 8 1/2″',
 'rise. A single compass radius would change the head shape.'])
note(630,587,554,'DIMENSION CHECK    /    CONFIRM BEFORE CUTTING',[
 'The drawings specify a 13″ opening. The trace is 12 7/8″ wide, giving a 6 7/16″',
 'inner radius and about 8 3/16″ outside. The traced centres are 56 5/8″ and',
 '196 11/16″ from the left, both 78 1/2″ high. The model uses the table above.',
 'Check the 1/8″ liner and casing on a full-size template. See B02.'])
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
 'W5 and W11 are each 30° to W8 and 60° to a perpendicular wall. From the downstage end, a 48″ run',
 'along either face moves 41 9/16″ horizontally toward centre and 24″ upstage. Check both diagonals',
 'against the full plan. Opposite signs on 90° entries indicate parallel runs traced in opposite directions.'])
note(40,588,744,'PILLARS AND RETURNS',[
 'These are face directions. A saw setting depends on the joint, stock, overlap and finished thickness.',
 'W09 shows square ends with triangular blocks. Check both 64 1/8″ trial widths against full-size',
 'templates. Resolve the W12 setback before cutting. The blue masks come from sheet 4.',
 'Use W01 to locate the flats and F03 to compare pillar frames.'])
done()
c.save()
Path("layout.json").write_bytes(json.dumps(dict(pages=pages,angles=angles,arcs=arcs,doors=doors,entrances=entrances),ensure_ascii=False).encode("utf8"))
print('G01–04',len(arcs),'arcs. Max normal discrepancy',err)
