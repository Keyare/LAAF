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
    cover('face',(x,y,-3.5,w,h,.125),h,w,'N','Column front')
    for off in (0,w-.125):
        cover('return',(x+off,y,-3.375,.125,h,3.5),h,3.5,'17' if i==0 else '13','Column side')
    # Base projects forward and outward only, preserving the clear opening.
    bx=x-1.25 if i==0 else x
    ox=bx if i==0 else x+w
    for yy in (9,17.25):
        board('base rail',(x+.125*i,yy,-4.625,w-.125,.75,1.125),w-.125,1.125,'A','Base front rail')
        board('base rail',(ox+(.125 if i==0 else 0),yy,-4.625,1.125,.75,4.625),
              4.625,1.125,'A','Base side rail')
    cover('base',(bx,9,-4.75,w+1.25,9,.125),10.5,9,'N','Base front')
    cover('base',(bx if i==0 else bx+w+1.125,9,-4.625,.125,9,4.625),9,4.625,'N','Outer base return')
    cover('base',(x if i else x+w-.125,9,-4.625,.125,9,1.125),9,1.125,'N','Inner base return')

stations = [[.375,21,42,63,84,104,121.875],[.375,19,38,57,78,98.125]]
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
    split=(84,57)[i]
    for start,n in [(0,split),(split,w-split)]:
        cover('face',(x+start,y,-1.5,n,6.5,.125),n,6.5,'N','Mantel front')
        cover('soffit',(x+start,y+6.375,-3.25,n,.125,1.75),n,1.75,'N','Lip underside')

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
skin_rows = [[(84,9.25),(10.5,9)],[(84,9.25),(10.5,9)],[(84,6.5)],
             [(57,6.5),(9,4.625),(9,4.625)],[(38.25,6.5),(41.5,6.5)],
             [(84,1.75)],[(57,1.75),(9,1.125),(9,1.125)],[(38.25,1.75),(41.5,1.75)]]
assert sum(row[0][1]+.125 for row in skin_rows)<=48
assert all(sum(n+.125 for n,w in row)<=96 for row in skin_rows)
assert sorted(i for row in skin_rows for i in row)==sorted((p['length'],p['width']) for p in parts if p['source']=='N')
assert sum(p['kind']=='frame' for p in parts)==54 and len(parts)==74
data=dict(parts=parts,cutouts=cutouts,units=units,stations=stations,boards=8,sheets=1,skin_rows=skin_rows)
