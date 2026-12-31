"""B01. Bent fascia and perimeter legs, referenced to the saved deck trace."""
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
import platformlayout as p
# Use the same fonts and drawing helpers as the other platform and backing plates.
exec(Path('dispo.py').read_text(encoding='utf8').split('def head(')[0].replace("'deck.pdf'", "'bends.pdf'"))
c.setTitle('Liars at a Funeral | B01 | Full-height edge legs and bent fascia')
ply,skin,leg='#98d6cc','#993826','#ffc66a'
assert all(f['height']==p.rise-p.top for f in p.edge)
joins=p.seams[1:-1]
butts=[min(p.edge,key=lambda f:abs(f['s']-s)) for s in joins]
assert all(abs(f['s']-s)<.002 for f,s in zip(butts,joins))
assert [f['id'] for f in butts]==p.bends['jointLegs']
assert [f['blank'] for f in p.strips]==[65,38,73,73,38,65] and all(f['blank']>f['length'] for f in p.strips)
assert (p.rise,p.top,p.frame)==(9,.75,5.25)
assert p.seams==[-p.spring,0,36,p.L/2,p.L-36,p.L,p.L+p.spring]

def num(x):return ('%.3f'%x).rstrip('0').rstrip('.')
def note(x,y,w,h,heading,txt,warn=False):
    col=gold if warn else teal
    box(x,y,w,h,hot if warn else pale)
    box(x,y,3,h,col)
    lab(x+14,y+h-20,heading,11,col,'b',maxw=w-25)
    low=para(x+14,y+h-39,w-28,txt,11.45,ink,15.75)
    assert low+15>=y+8,(heading,low)
def dot(x,y,r,col):
    c.saveState();c.setFillColor(hx(col));c.setStrokeColor(hx(white))
    c.setLineWidth(.9);c.circle(x,y,r,fill=1,stroke=1);c.restoreState()

lab(40,753,'LIARS AT A FUNERAL    /    THEATRE NORTHWEST',11,teal,'b')
lab(1184,753,'SCENIC CARPENTRY     /     BENT TRIM     /     B01',11,teal,'b','r')
ln(40,742,1184,742,teal,1.6)
lab(40,704,'Full-height edge legs and bent fascia',28,ink,'b')
lab(40,679,'The curved ¾ in. deck sets the profile. Run ⅛ in. skin around the plywood edge and the outside faces of the 2×4 legs. See P06 for all leg positions.',12.6,steel,maxw=1144)
box(926,692,258,29,hot);lab(1055,701,'FOR REVIEW   /   HOLD CUTS',11,gold,'b','c')
ln(40,49,1184,49,rule,.75)
lab(40,27,'Scenic design by Hans Saefkow   /   Theatre NorthWest   /   16 Dec 2026   /   Sheet 3',10,steel)
lab(1184,27,'Dimensions in inches    /    Trial rise    /    Do not scale',10,steel,'b','r')

lab(40,639,'Option B   /   Wrap plan',16.5,ink,'b')
for x,fill,stroke,t in [(292,ply,teal,'Frame'),(389,leg,gold,'2×4 post'),(484,skin,skin,'⅛ skin'),(570,'#ce4a64',red,'Joint support')]:
    box(x,639,14,8,fill,stroke,.8);lab(x+20,639,t,10.7,steel,'b')
dot(695,643,4.6,skin)
lab(705,639,'Seam',10.7,steel,'b')
ln(775,62,775,653,rule,.8)
def pos(x,d):return 398+3.63*x,561-3.63*(d-p.spring)
c.saveState()
clip=c.beginPath();clip.rect(40,322,718,291);c.clipPath(clip,stroke=0)
for m in p.members:
    if m['kind']=='rib':continue  # Simplified wrap plan. See P04 for all ribs.
    f,s=(('#ce4a64',red) if m['kind']=='joint' else ('#d5b4de','#704681') if m['kind']=='diagonal' else (ply,teal))
    polygon([pos(*q) for q in m['poly']],f,s,.65)
for f in p.edge+p.posts: polygon([pos(*q) for q in f['poly']],leg,gold,.8)
for f in p.strips:polygon([pos(*q) for q in f['poly']],skin,skin,1.45)
c.restoreState()
for f in p.edge:
    s=f['s']
    x,y=pos(*p.point(s))
    tx,ty=pos(*p.point(s,-8.9))
    if f in butts:dot(x,y,4.2,skin)
    col=skin if f in butts else steel
    ln(x,y,x+(tx-x)*.7,y+(ty-y)*.7,col,.85)
    lab(tx,ty-3,f['id'],10.5,col,'b','c')
lab(398,592,'Six continuous runs   /   Five joints at posts',15.5,ink,'b','c')
lab(398,568,'F1 and F6 return to W8. F2 and F5 turn the shoulders.',12,steel,'r','c')
lab(398,548,'F3 and F4 sweep from E03 and E11 to meet at E07.',12,steel,'r','c')
lab(398,510,'One 5¼ in. diagonal per shoulder',11.8,'#704681','b','c')
lab(398,488,'The nose has no rim or cross-ribs.',11.6,teal,'b','c')
ln(40,319,752,319,rule,.8)
lab(40,292,'Fascia runs   /   Left to right from the audience',16,ink,'b')
lab(40,270,'Trim the rough blanks against the approved full-size template. Confirm grain on sheet 31 before cutting.',11.5,steel)
cols=[50,133,313,433,561,663]
box(40,231,712,23,ink)
for x,t in zip(cols,['ID','ENDS','PROFILE','GRAIN','RUN','BLANK']):
    lab(x,238,t,10.7,white,'b')
ends=['W8']+[f['id'] for f in butts]+['W8']
for i,f in enumerate(p.strips):
    y=213-23*i
    if i%2==0:box(40,y-6,712,23,pale)
    for j,(x,t) in enumerate(zip(cols,[f['id'],ends[i]+'   to   '+ends[i+1],['Straight','Shoulder','Nose','Nose','Shoulder','Straight'][i],f['grain'].title(),num(f['length']),str(f['blank'])+' × 9'])):
        lab(x,y,t,11.5,gold if j==3 and f['grain']=='short' else ink,'b' if j in [0,3] else 'r')
lab(40,68,'Air staples fasten the skin. The wrap carries no assigned deck load. See B03 for grain and nesting.',11.3,steel)
lab(795,639,'Through the curved edge',16.5,ink,'b')
lab(795,617,'Side section through a full-height post   /   Trial rise',11.6,steel)
u,y,k=870,394,22
def section(z,h,w,fill,edge=ink,x=0):box(u+k*x,y+k*z,w*k,h*k,fill,edge,.9)
section(8.25,.75,4.35,'#eaf3f8')
section(0,8.25,3.5,leg,gold)
section(0,9,.125,skin,skin,-.125)
ln(u-17,y,u+106,y,ink,1.1)
for z,txt in [(0,'0'),(8.25,'8¼'),(9,'9')]:
    v=y+k*z
    ln(827,v,u-6,v,axis,.7)
    lab(821,v-3.5,txt,10.8,steel,'b','r')
ln(833,y,833,y+9*k,axis,.7)
lab(857,y+4.5*k,'⅛ in. skin',11.3,skin,'b','c',90)
for z,depth,t,sub in [(8.625,4.35,'¾ in. curved deck','Sets the finished sweep.'),(5.95,3.5,'2×4 post   /   8¼ in. high','1½ in. face against the skin.'),(2.25,3.5,'3½ in. depth','Long side points inwards.')]:
    a,b=u+k*depth,y+k*z
    ln(a,b,983,b,steel,.75)
    lab(990,b-4,t,12,ink,'b')
    lab(990,b-23,sub,11.45,steel)
lab(990,y-3,'Stage floor',11.45,steel)
note(795,269,389,94,'01    /    FRAME AND DECK',
     'Fit the curved plywood over the straight frame and shoulder diagonals. Check the full-size template against P01 and G01–02. See P05 for the centre support.')
note(795,153,389,106,'02    /    EDGE LEGS AND SKIN',
     'Posts reach from stage floor to deck underside. Attach to the frame where possible. Test the bends and wrap the skin over the narrow faces and deck edge. Check the backing at each joint.')
note(795,65,389,78,'HOLD FOR STRUCTURAL REVIEW',
     'Confirm rise, post placement, bearing, attachments and bracing before construction. No load rating is established.',True)
c.showPage();c.save()
print('B01 checked',len(p.edge),'full-height edge legs and joints at',p.bends['jointLegs'])
