"""Sightline returns against W5 and W11. Coordinates follow W12. Mirror for W4."""
import math
tip = 131.75 + 64.125 * math.cos(math.pi/6)
face = 185.25
def depth(x):
    return 2 + (tip - (face + x)) * math.tan(math.pi/6)
# Two parallel planes. The reveal skin ends on the angled finish.
# The bevelled timber reaches the bare flat, 1/8 inch farther normal to it.
cos30 = math.cos(math.pi/6)
skin_edge = [depth(x) for x in (0,.125)]
edge = [skin_edge[0]] + [depth(x)+.125/cos30 for x in (.125,.875)]
# Trim back a square end along W11 (mirror W5). Its rear corner
# touches the outside edge of the post. Its face meets the reveal skin.
trim = (tip - (face+.125) + .125*math.sin(math.pi/6))/cos30
assert 0 < trim < 3 and edge[1] < 3.5
assert 3 < edge[0] < 3.25 and 2 < edge[-1] < edge[1]
# The front is unchanged. Offset the post by the thickness of the new skin.
skins=[]
for i,wall in enumerate(('W4','W12')):
    for suffix,base,h,sheet,sx,sy,rotated in [
        ('',0,96,32+i,42.375,0,False),('T',96,36,35,0,66.625+i*3.375,True)]:
        skins.append(dict(wall=wall,id=wall+'R'+suffix,w=3.25,h=h,y=base,
                          face='closure',sheet=sheet,sx=sx,sy=sy,rotated=rotated))
def check(recess):
    placed=[(v['sheet'],v['sx'],v['sy'],*v['blank']) for v in recess.skins+recess.liners]
    for v in skins:
        a,x,y=v['sheet'],v['sx'],v['sy']
        w,h=(v['h'],v['w']) if v['rotated'] else (v['w'],v['h'])
        assert x+w<=48 and y+h<=96
        for b,l,t,s,u in placed:
            assert a!=b or x+w+.125<=l or l+s+.125<=x or y+h+.125<=t or t+u+.125<=y,(v,b,l,t,s,u)
        placed.append((a,x,y,w,h))
data=dict(depths=edge,skinDepths=skin_edge,trim=trim,skins=skins,bevel=30,tip=tip)
