"""Pillar cut rectangles in inches from each local face origin. See W12."""
from collections import Counter
members=[]
def frame(id):
    wall='W'+str(id)
    step=id in (4,12)
    deep=id in (6,10)
    h=153 if deep else 132
    depth=3.5 if deep else 2 if step else 1.5
    side=5.625 if step else 4.375 if deep else 6.375
    # W6S/W10S run from the back of the return skin to the bare
    # entrance flat. Measure to the timber, with no skin between them.
    side_depth=2.25 if deep else 1.5
    def add(face,k,x,y,u,v,d):
        assert u>x and v>y
        members.append(dict(cut=[wall+face,k,max(u-x,v-y),x,y,u,v],depth=d))
    def post(face,x,d,kind,joint=None,direction=1):
        if joint is None:
            add(face,kind,x,.75,x+.75,h-.75,d)
        else:
            add(face,kind,x,.75,x+.75,joint,d)
            add(face,kind,x,joint,x+.75,h-.75,d)
            bx=x+.75*direction
            add(face,'backer',bx,joint-8,bx+.75,joint+8,d)
    if step:
        # One profiled blank at the bevel, one full 1x4 behind the reveal.
        add('F','closure',.125,0,.875,h,3.5)
        add('F','corner',7.125,0,7.875,h,3.5)
        for a,b in ((.75,95.25),(96.75,h-.75)):
            add('F','stile',2.625,a,3.375,b,2)
        # The 96 in. mask ends here. Both extensions bear against W3 or W13.
        add('S','rail',side,96,side+3.625,96.75,1.5)
    else:
        post('F',0,depth,'stile',36 if deep else None)
        post('F',7.125,depth,'corner',108 if deep else None,-1)
    # The front corner is the first upright on the return.
    post('S',side-.75,side_depth,'stile',36 if deep else None,-1)
    for y in [0,h-.75]:
        add('F','rail',.875 if step else 0,y,7.125 if step else 7.875,y+.75,depth)
        add('S','rail',0,y,side+(3.625 if step and y else 0),y+.75,side_depth)
    # 1½ in. stapling face. Rip the depth only on shallow frames.
    add('F','seam',.875 if step else .75,95.25,7.125,96.75,depth)
    add('S','seam',0,95.25,side-.75,96.75,side_depth)

for n in [2,4,6,10,12,14]:
    frame(n)
def check_frames(sticks):
    actual=[p for p in sticks if p[0].endswith(('F','S'))]
    assert actual==[p['cut'] for p in members]
    for i,(k,kind,l,x,y,u,v) in enumerate(actual):
        assert kind!='toggle'
        for key,_,_,a,b,c,d in actual[:i]:
            if key==k:
                assert u<=a or x>=c or v<=b or y>=d,(k,kind,x,y,a,b)
    assert Counter(p[0] for p in actual if p[1]=='seam')==Counter(set(p[0] for p in actual))
    assert len([p for p in actual if p[1]=='backer'])==6
data=dict(members=members,boards=0)
