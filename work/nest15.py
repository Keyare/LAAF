"""C07. Check a paper alternative without changing the production skin schedule."""
from pathlib import Path
from collections import Counter
from itertools import combinations
import os
os.chdir(Path(__file__).resolve().parent)
import skinlayout as base
import recess, sightlines, surround

# Derive the entire area removed by both stepped boxes across these three skins.
heads = ('W8D','W8E','W8F')
sides = [base.pieces[k] for k in heads]
assert [(p['x'],p['w'],p['y'],p['h']) for p in sides] == [
    (78.5,24.125,93,60),(102.625,48,93,60),(150.625,24.125,93,60)]
level = 93
for x,y,w,h in surround.cutouts[2:]:
    assert y == level and x <= 78.5 and x+w >= 174.75
    level += h
assert level == 109 and 153-level == 44
K = base.K
assert K == .125
patches = ('W6 patch','W10 patch')
def piece(key,x,y,rotate=False):
    width,height = (8,21) if key in patches else (base.pieces[key]['w'],base.pieces[key]['h'])
    if key in heads:
        height = 153-level
    if rotate:
        width,height = height,width
    return (key,x,y,width,height)

# The 96-inch edge runs up the page. Coordinates are from the bottom left.
turned = {'W8D','W8F','W11AT','W14FT','W5BT','W4RT','W12RT',
          'N1B','N2B','N1L','N1R','N2L','N2R'}
def place(key,x,y):
    return piece(key,x,y,key in turned)
trial = {
    24:[place('W7CT',0,0),place('W8GT',27.125,0),place('W1BT',0,57.125),
        place('W2FT',30.625,57.125),place('W4FT',38.75,57.125)],
    26:[place('W8E',0,0),place('W8D',0,44.125),place('W11AT',0,68.375),
        place(patches[0],36.125,68.375)],
    27:[place('M4A',0,0),place('W11A',23.125,0),place('W12S',44.5,0)],
    28:[place('W8CT',0,0),place('W12FT',34.25,0),place(patches[1],34.25,36.125),
        place('W8F',0,57.25),place('W14FT',0,81.5)],
    34:[],35:[]
}
for p in recess.skins + recess.liners:
    if p['sheet'] in (34,35):
        if p in recess.skins:
            _,_,_,w,h,d=p['box']
            face=d if p['face'] in ('L','R') else w
            height=d if p['face']=='sill' else h
            assert p['blank']==([height,face] if p['id'] in turned else [face,height])
        trial[p['sheet']].append((p['id'],p['sx'],p['sy'],*p['blank']))
for p in sightlines.skins:
    if p['sheet'] == 35:
        assert p['rotated'] and p['id'] in turned
        trial[35].append((p['id'],p['sx'],p['sy'],p['h'],p['w']))
trial[34].append(place('W3AT',36.125,0))
trial[35].append(place('W5BT',0,73.375))
for items in trial.values():
    items.sort(key=lambda a:(a[2],a[1]))
assert [len(v) for v in trial.values()] == [5,4,3,5,6,13]
assert trial[24][:2] == [p[:5] for p in base.sheets[24][:2]]
assert 36+K+21+K == 57.25
assert max(y+h for _,x,y,w,h in trial[35][:-1])+K == 73.375
assert 96 - (73.375+21.25+K) == 1.25
# Reconcile every wall ID, including all six from sheet 37, exactly once.
unchanged = [k for s,sh in base.sheets.items() if s not in trial and s!=37 for k,*_ in sh]
reassigned = [k for sh in trial.values() for k,*_ in sh if k in base.pieces]
assert Counter(unchanged+reassigned) == Counter(base.pieces.keys())
assert {a[0] for a in base.sheets[37]} == {'W8CT','W2FT','W12FT','W3AT','W14FT','W4FT'}
assert len(base.pieces) == 84 and len(reassigned) == 17
assert Counter(k for sh in trial.values() for k,*_ in sh if k in patches)==Counter(patches)
assert {k for v in trial.values() for k,*_ in v if k in turned} == turned

def through_cuts(items,limits=((0,48),(0,96))):
    """Find through-cuts leaving a full kerf and the scheduled rectangles."""
    if not items:
        return True
    if len(items)==1:
        _,x,y,w,h=items[0]
        return all(a==b or b-a>=K for a,b in
                   [(limits[0][0],x),(limits[1][0],y),(x+w,limits[0][1]),(y+h,limits[1][1])])
    for axis in (1,0):
        lo,hi=limits[axis]
        for cut in sorted({a[axis+3]+a[axis+1] for a in items}):
            left=[a for a in items if a[axis+1]+a[axis+3]<=cut]
            right=[a for a in items if a[axis+1]>=cut+K]
            if not right or len(left)+len(right)!=len(items):
                continue
            def child(a,b):
                return [(a,b) if j==axis else q for j,q in enumerate(limits)]
            if through_cuts(left,child(lo,cut)) and through_cuts(right,child(cut+K,hi)):
                return True
    return False

for sheet,items in trial.items():
    for k,x,y,w,h in items:
        assert 0<=x<x+w<=48 and 0<=y<y+h<=96,(sheet,k)
    for a,b in combinations(items,2):
        assert any(i[t]+i[t+2]+K<=j[t] for t in (1,2) for i,j in ((a,b),(b,a))), (sheet,a,b)
    assert through_cuts(items), sheet

# Use the same title block, fonts and vector primitives as the shop set.
exec(Path('dispo.py').read_text(encoding='utf8').split('def head(')[0]
     .replace("'deck.pdf'","'nest15.pdf'"))
c.setTitle('Liars at a Funeral | C07 | W8 skin stock alternative')
lab(40,753,'LIARS AT A FUNERAL    /    THEATRE NORTHWEST',11,teal,'b')
lab(1184,753,'SCENIC CARPENTRY     /     SKIN STOCK     /     C07',11,teal,'b','r')
ln(40,742,1184,742,teal,1.6)
lab(40,704,'W8 mantel relief   /   Could 36 skin sheets cover the set?',26,ink,'b')
box(895,692,289,29,hot)
lab(1039.5,701,'CONCEPT ONLY   /   NO CUT APPROVAL',11,gold,'b','c')
lab(40,679,'Keep the 37-sheet schedule. Only after a full-size scribe, test 44″ in place of 60″ for W8D, W8E and W8F. Both mantel tiers cover the lower 16″ from 93″ to 109″.',12.6,steel,maxw=1144)
lab(40,653,'⅛″ skin   /   48″ × 96″   /   ⅛″ kerf',11.5,teal,'b')
lab(275,653,'Sizes as laid on stock. Measure X right and Y up from the lower left. R = 90° turn. Face grain runs up the page.',11.5,ink)
box(925,651,10,10,'#ffe0a5',gold,.5)
lab(942,652,'Shorter W8',10.9,ink,'b')
box(1023,651,10,10,'#abddd6',teal,.5)
lab(1040,652,'From 37',10.9,ink,'b')
box(1107,651,10,10,'#d9cdea',steel,.5)
lab(1124,652,'Patch',10.9,ink,'b')
def dim(n):
    whole=int(n)
    return (str(whole) if whole or n==0 else '')+{0:'',.125:'⅛',.25:'¼',.375:'⅜',.5:'½',.625:'⅝',.75:'¾',.875:'⅞'}[n-whole]
def tone(k):
    if k in heads:return '#ffe0a5',gold
    if k in patches:return '#d9cdea','#634681'
    if k in base.pieces and base.pieces[k]['sheet']==37:return '#abddd6',teal
    return ('#dce9ee' if k in base.pieces else '#e5ecee'),ink
def card(n,x,y,note):
    items=trial[n]
    box(x,y,372,231,white,rule,.8)
    box(x,y+204,372,27,mist)
    lab(x+10,y+212,'Sheet '+str(n),13.2,ink,'b')
    lab(x+362,y+213,note,10.9,teal,'b','r',maxw=278)
    ox,oy=x+10,y+8
    scale=1.97
    box(ox,oy,48*scale,96*scale,white,steel,.75)
    for k,u,v,w,h in items:
        fill,col=tone(k)
        a,b,ww,hh=ox+u*scale,oy+v*scale,w*scale,h*scale
        box(a,b,ww,hh,fill,ink,.55)
        name=k.split()[0]
        vertical = ww<fm.stringWidth(name,'b',9.5)+4
        fs=min(9.5, (ww if vertical else hh)*.78)
        if fs>=4.8:
            lab(a+ww/2+(fs*.33 if vertical else 0),b+hh/2-(0 if vertical else fs*.33),
                name,fs,ink,'b','c',90 if vertical else 0)
    for off,label,anchor in [(118,'PART','l'),(229,'X','r'),(274,'Y','r'),(362,'W × H','r')]:
        lab(x+off,y+188,label,10.2,steel,'b',anchor)
    ln(x+115,y+182,x+362,y+182,rule,.6)
    pitch=min(22,176/len(items))
    for i,(k,u,v,w,h) in enumerate(items):
        line=y+182-pitch*(i+.5)-3.9
        fill,col=tone(k)
        if i%2==0:box(x+115,line-3.15,249,pitch-.4,mist)
        lab(x+118,line,k+('  R' if k in turned else ''),11,col,'b',maxw=73)
        for offset,txt in [(229,dim(u)),(274,dim(v)),(362,dim(w)+' × '+dim(h))]:
            lab(x+offset,line,txt,11,ink,'r','r')
    if n!=35:
        notes={
            24:['W8GT stays beside W7CT. Keep W8GT2','on 25. W1BT now runs with the grain.'],
            26:['W8E uses the full 48″ width. Check both','factory edges. Keep the patch beside W11AT.'],
            27:['All three strips need a full 96″ edge.','The 2″ strip at right is W12S.','The W10 patch moves from 27 to 28.'],
            28:['The 21″ patch has no trim allowance.','36″ + ⅛″ + 21″ + ⅛″ = 57¼″.'],
            34:['Keep the recess backs and sills in place.','W3AT fits beside FH below the first back.']
        }[n]
        for i,t in enumerate(reversed(notes)):
            lab(x+118,y+14+i*14,t,10.6,steel,maxw=246)
for i,(sheet,note) in enumerate([(24,'First crosscut at 57″'),(26,'First crosscut at 44″'),(27,'Full-height rips'),
                              (28,'First crosscut at 57⅛″'),(34,'First crosscut at 57″'),(35,'W5BT after both closure tops')]):
    card(sheet,40+386*(i%3),407-241*(i//3),note)
for i,(title,body) in enumerate([
    ('01    /    VERIFY THE 109″ EDGE    •    B06',
     'Scribe both mantel tiers against the actual frame. Check the proposed 23″, 47¼″ and 23″ backing pieces, fastener access and full support along the lower skin edge.'),
    ('02    /    CHECK THE FACE AND GRAIN',
     'Check the turned faces against their neighbours, especially W8D and W8F beside W8E. Keep all six liners across the grain on 35. Check the actual stock size, kerf and finish.'),
    ('03    /    KEEP THE TWO LAYOUTS SEPARATE',
     'This trial relocates all six blanks from 37. It replaces the S03 drops on 26–28 and uses the 48″ × 22⅝″ spare on B03. If any check fails, retain all 37 sheets and the gross blanks.')]):
    x=40+i*386
    box(x,61,372,94,hot if i==0 else pale)
    lab(x+12,136,title,11,gold if i==0 else teal,'b',maxw=347)
    assert para(x+12,118,348,body,11.2,ink,14.7)>=58
ln(40,49,1184,49,rule,.75)
lab(40,27,'Design by Hans Saefkow   /   Theatre NorthWest   /   Review E02   /   S03, S04, W06, W10–11, W13 and B03',10,steel)
lab(1184,27,'Optional layout only   /   Dimensions in inches   /   Do not scale',10,steel,'b','r')
c.showPage()
c.save()
print('C07: 84 wall IDs reconciled, 36 rectangles on six trial sheets, two patches and ⅛″ through-cuts checked.')
