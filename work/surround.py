"""W8 applied surround. X right, Y up, D upstage, inches.
Remove the four rectangles from the face skin only. Frame contact at D=1/8.
"""
from itertools import combinations
cutouts = [[69.25,9,9.25,84], [174.75,9,9.25,84],
           [65.5,93,122.25,8], [77.375,101,98.5,8]]
units = ('L','R','M1','M2')
parts = []
def add(role,box,material,length,width,note,source):
    assert sorted(box[3:])==sorted((length,width,.75 if material=='1x4' else .125))
    parts.append(dict(id='SR%03d'%(len(parts)+1),unit=unit,role=role,box=list(box),
                kind='frame' if material=='1x4' else 'skin',stock=material,
                length=length,width=width,note=note,source=source))
def board(role,box,length,width,source,note):
    add(role,box,'1x4',length,width,note,source)
def cover(role,box,length,width,source,note):
    add(role,box,'1/8 skin',length,width,note,source)

for i,unit in enumerate(units[:2]):
    x,y,w,h = cutouts[i]
    for off in (.125,w-.875):
        board('stile',(x+off,y,-3.375,.75,h,3.5),h,3.5,'A','Column upright')
    for level in (9.375,24,48,72,92.625):
        board('rail',(x+.875,level-.375,-3.375,w-1.75,.75,3.5),7.5,3.5,'A','Between uprights')
    # The base now seats directly on wood. Both column and side skins
    # stop on the shoulder at Y18. The clear opening stays unchanged.
    cover('face',(x,18,-3.5,w,75,.125),75,w,'N','Column front')
    for off in (0,w-.125):
        cover('return',(x+off,18,-3.375,.125,75,3.5),75,3.5,'17' if i==0 else '13','Column side')
    bx=x-1.25 if i==0 else x
    sx=x-1.125 if i==0 else x+w-.125
    for yy in (9,17.125):
        board('base rail',(x+.125,yy,-4.625,9,.75,1.25),9,1.25,'A','Base front rail')
        board('base rail',(sx,yy,-4.625,1.25,.75,4.625),
              4.625,1.25,'A','Base side rail')
    cover('base',(bx,9,-4.75,w+1.25,9,.125),10.5,9,'N','Base front')
    cover('base',(bx if i==0 else bx+w+1.125,9,-4.625,.125,9,4.625),9,4.625,'N','Outer base return')
    cover('base',(x if i else x+w-.125,9,-4.625,.125,9,4.75),9,4.75,'N','Inner base return')

# W8 head stile centres are X78⅞, 102⅝, 150⅝ and 174⅜. Two points on
# each tier line up with the continuous centre stiles. Additional upright
# positions back the seams, lip and ends, not individual wall fixings.
stations = [[.375,13.375,37.125,61.125,85.125,108.875,121.875],
            [.375,25.25,37.25,61.25,73.25,98.125]]
splits = [85.125,61.25]
for i,unit in enumerate(units[2:]):
    x,y,w,h=cutouts[i+2]
    board('cap',(x,y+7.25,-3.25,w,.75,3.375),w,3.375,'B','Mantel top')
    board('rail',(x,y,-1.375,w,.75,1.5),w,1.5,'C','Mantel bottom')
    board('lip',(x,y+6.5,-4,w,1.5,.75),w,1.5,'C','Mantel front lip')
    for u in stations[i]:
        board('upright',(x+u-.375,y+.75,-1.375,.75,6.5,1.5),
              6.5,1.5,'A','Mantel upright')
        board('block',(x+u-.375,y+6.5,-3.25,.75,.75,1.875),
              1.875,.75,'A','Behind lip')
    split=splits[i]
    assert split in stations[i]
    for start,n in [(0,split),(split,w-split)]:
        cover('face',(x+start,y,-1.5,n,6.5,.125),n,6.5,'N','Mantel front')
        cover('soffit',(x+start,y+6.375,-3.25,n,.125,1.75),n,1.75,'N','Lip underside')

# Keep old part IDs stable. Two rectangular covers close each plinth.
for i,unit in enumerate(units[:2]):
    x,y,w,h=cutouts[i]
    sx=x-1.125 if i==0 else x+w-.125
    cover('shoulder',(x-1.125 if i==0 else x+.125,17.875,-4.625,10.25,.125,1.25),
          10.25,1.25,'N','Front shoulder')
    cover('shoulder',(sx,17.875,-3.375,1.25,.125,3.375),
          3.375,1.25,'N','Side shoulder')

def overlap(a,b):
    return all(max(a[i],b[i]) < min(a[i]+a[i+3], b[i]+b[i+3]) for i in range(3))
for a,b in combinations(parts,2):
    assert not overlap(a['box'],b['box']), (a,b)
for p in parts:
    x,y,d,w,h,t=p['box']
    assert min(w,h,t)>0 and d+t<=.125
    assert not overlap(p['box'],[78.5,0,-8,96.25,93,9]),p
    if d+t>0:
        X,Y,W,H=cutouts[units.index(p['unit'])]
        assert X<=x and x+w<=X+W and Y<=y and y+h<=Y+H,p

# Exact row nests, including 1/8″ saw loss. Each row runs along the 96″ edge.
skin_rows = [[(75,9.25),(10.5,9)],[(75,9.25),(10.5,9)],[(85.125,6.5)],
             [(61.25,6.5),(9,4.625),(9,4.625)],[(37.125,6.5),(37.25,6.5),(9,4.75),(9,4.75)],
             [(85.125,1.75)],[(61.25,1.75),(10.25,1.25),(10.25,1.25)],
             [(37.125,1.75),(37.25,1.75),(3.375,1.25),(3.375,1.25)]]
assert sum(row[0][1]+.125 for row in skin_rows)<=48
assert all(sum(n+.125 for n,w in row)<=96 for row in skin_rows)
assert sorted(i for row in skin_rows for i in row)==sorted((p['length'],p['width']) for p in parts if p['source']=='N')
assert sum(p['kind']=='frame' for p in parts)==54 and len(parts)==78
assert 75+2*.125<=84 and 2*3.5+3*.125<=9.25
# A tails 3 and 4 each produce two front and two side rails.
assert 2*(9+.125+4.625+.125)<=144-(84+.125)-2*(7.5+.125)

def touches(a,b):
    deltas=[min(a[i]+a[i+3],b[i]+b[i+3])-max(a[i],b[i]) for i in range(3)]
    return sorted(deltas)[0]==0 and sorted(deltas)[1]>0

# Every base rail must meet a column upright directly, before skinning.
# The taller wall and the deck do not count towards this check.
for u in units[:2]:
    stiles=[p for p in parts if p['unit']==u and p['role']=='stile']
    bases=[p for p in parts if p['unit']==u and p['role']=='base rail']
    assert len(stiles)==2 and len(bases)==4
    for rail in bases:
        assert sum(touches(rail['box'],q['box']) for q in stiles)==(2 if rail['length']==9 else 1)

# These are *contact lines* to review, not a screw schedule. Confirm rear
# tool access, edge distance and fasteners with venue and structural lead.
lands=[]
for u in units:
    column=u in units[:2]
    for p in parts:
        if p['unit']!=u or p['role']!=('rail' if column else 'upright'):continue
        x,y,d,w,h,t=p['box']
        if column and y+h/2 not in (24,48,72):continue
        if not column and x+w/2 not in (102.625,150.625):continue
        assert d+t==.125
        lands.append(dict(unit=u,id=p['id'],x=x+w/2,y=y+h/2))
assert len(lands)==10
data=dict(parts=parts,cutouts=cutouts,units=units,stations=stations,boards=8,sheets=1,skin_rows=skin_rows,
          rearLands=lands,splits=splits)

def check_lands(sticks):
    for q in lands:
        assert any(w=='W8' and k in ('stile','toggle') and a<q['x']<b and y<q['y']<z
                   for w,k,_,a,y,b,z in sticks),q

if __name__=='__main__':
    from pathlib import Path
    import json
    check_lands(json.loads(Path(__file__).with_name('sticks.json').read_text(encoding='utf-8')))
    print('W8 frame — 8 bare base rail seats, 10 rear wall lands, 54 boards and 24 skins')
