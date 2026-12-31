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
def arc(i,j):
    x,y=p[i];u,v=p[(i+j)//2];l,h=p[j];U,V,L,H=u-x,v-y,l-x,h-y
    f=(U*U+V*V)/2;g=(L*L+H*H)/2
    X=x+(f*H-g*V)/(U*H-L*V);Y=y+(g*U-f*L)/(U*H-L*V)
    r=math.hypot(X-x,Y-y)
    errors=[]
    for (a,b),(d,e) in zip(p[i:j],p[i+1:j+1]):
        t=max(0,min(1,((X-a)*(d-a)+(Y-b)*(e-b))/((d-a)**2+(e-b)**2)))
        for k in (0,t,1):errors.append(abs(math.hypot(X-a-k*(d-a),Y-b-k*(e-b))-r))
    return dict(start=i,end=j,centre=[X,Y],radius=r,max_error=max(errors))
idx=[0,5,10,15,20,25,31,37,42,47,52,57,62]
arcs=[arc(i,j) for i,j in zip(idx,idx[1:])]
err=max(a["max_error"] for a in arcs)
assert err<.063
page('Platform edge    /    centres for twelve arcs','Plan from above. Origin is centre of the W8 face. Positive X goes right on the drawing. Positive D goes toward the audience.')
def ptxy(v):return 431+3.79*v[0],242+3.79*v[1]
for x in range(-80,81,16):line(*ptxy([x,-20]),*ptxy([x,116]),'#e4eaed',.65)
for y in range(0,113,16):line(*ptxy([-84,y]),*ptxy([84,y]),'#e4eaed',.65)
line(431,133,431,694,axis,1)
path([ptxy(q) for q in [p[0],[-84,0],[84,0],p[-1]]],ink,2.1)
text(112,230,'−84',11,ink,'b');text(750,230,'+84',11,ink,'b','r')
text(442,259,'0, 0    /    W8',11,ink,'b')
for i,a in enumerate(arcs):
    m,n=a['start'],a['end'];u,v=ptxy(a['centre']);k,l=ptxy(p[(m+n)//2])
    color=[teal,ink][i%2];line(u,v,k,l,'#a7b9be',.9)
    path([ptxy(q) for q in p[m:n+1]],color,4)
    pt(*ptxy(p[m]),2.8,gold);cross(u,v,5)
    side=-1 if i<6 else 1
    tx,ty=u+side*13,v-9
    if i in (5,6):tx,ty=u+side*29,v-9
    if i in (4,7):tx,ty=u+side*11,v+17
    text(tx,ty,'%02d'%(i+1),11,gold,'b','c')
    normal=math.hypot(k-u,l-v)
    text(k+31*(k-u)/normal,l+26*(l-v)/normal+4,'C%02d'%(i+1),11.5,color,'b','c')
pt(*ptxy(p[-1]),2.8,gold)
text(431,730,'DOWNSTAGE    /    AUDIENCE',10.5,teal,'b','c')
table(818,143,366,[12,76,175,272],['ARC','CENTRE X','CENTRE D','RADIUS'],[[f'C{i+1:02}',*[f'{t:.3f}' for t in (*a['centre'],a['radius'])]] for i,a in enumerate(arcs)],30,12.3)
note(818,552,366,'CIRCULAR APPROXIMATION',[
 'Gold crosses are pivot locations. Use G02 for the',
 'start and end of each swing. C06 and C07 have',
 'nearby but distinct pivots upstage of W8.',
 'The sheet 3 trace has 63 points. It governs the',
 'final template. No single circle fits the full edge.',
 f'Maximum radial difference before rounding is',
 f'{err:.4f} in. This measures fit to the saved linework.'])
done()
page('Platform edge    /    swing limits','Mark the 13 break points before positioning pivots. The positions are in inches from the same W8 origin used on G01 and P04.')
rows=[]
for i,a in enumerate(arcs):
    q=p[a['start']];r=p[a['end']]
    rows.append([f'C{i+1:02}',*[f'{z:.3f}' for z in (*q,*r,*a['centre'],a['radius'])],f'{a["max_error"]:.4f}'])
table(40,143,1144,[14,117,249,380,509,636,775,905,1025],['ARC','START X','START D','END X','END D','CENTRE X','CENTRE D','RADIUS','MAX Δ'],rows,33,13)
note(40,593,551,'LAY OUT THE CURVE',[
 'Strike the W8 baseline and its perpendicular centreline. Mark the signed X',
 'coordinate along the baseline, then offset by D. Negative D goes upstage.',
 'Swing only between the two shown endpoints. Use a temporary extension',
 'for a pivot beyond the sheet. Keep the good side of the trace.'])
note(609,593,575,'CHECK THE TEMPLATE',[
 'Each arc passes through the two endpoints and one intermediate trace point.',
 'The maximum difference includes the straight segments between saved points.',
 'Check transitions with a flexible batten before shaping the fascia. Do not use',
 'these radii for the straight chord blanks or as a claim about drawing accuracy.'])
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
text(325,386,'32 in. clear    /    Horizontal half-axis 16    /    Rise 8½',12,steel,'b','c')
line(741,335,1094,335,axis);line(918,180,918,361,axis)
bow(918,335,8.25*17,8.25*17,gold);bow(918,335,6.5*17,6.5*17,teal)
line(918,335,996.13,256.87,teal,1.2)
text(983,304,'R 6½',12,teal,'b');text(1033,223,'R 8¼ trim',12,gold,'b')
text(918,355,'Centre Y 78½',11,gold,'b','c')
text(918,386,'13 in. clear    /    Sill 38¾    /    Peak 85',12,steel,'b','c')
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
 'Confirm clearances, liner and casing together on the same template.'])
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
print('G01–04',len(arcs),'arcs. Max radial error',err)

