"""Study 11. Wood at the pillar contacts, in world inches before skinning.

Box order is minimum X, bottom, positive upstage depth, width, height,
depth. Each box is independent of the mirrored local pillar transforms.
"""
from collections import Counter

parts=[]
kerf=.125
stock=144
rows=[(0,.75),(23.625,24.375),(47.625,48.375),(71.625,72.375),
      (95.25,96),(96,96.75),(131.25,132)]
gaps=[(lo,hi-lo) for (_,lo),(hi,_) in zip(rows,rows[1:]) if hi>lo]
assert [h for y,h in gaps]==[22.875,23.25,23.25,22.875,34.5]

def add(wall,role,x,y,d,w,h,t,note):
    size={1.5:'1½″',2:'2″',3.5:'3½″'}[max(w,t)]
    assert min(w,t)==.75 and h>0
    box=[-x-w if wall<8 else x,y,d,w,h,t]
    parts.append(dict(id=f'K{len(parts)+1:02}',wall=f'W{wall}',box=box,
                      stock='¾″ × '+size,role=role,note=note))

for pillar,flat in [(2,3),(14,13)]:
    for y,h in gaps:
        add(pillar,'infill',197.375,y,74.125,1.5,h,.75,
            f'Fit between the return rails and toggles, tight to the end stile of W{flat}.')
for pillar,flat in [(4,5),(12,11)]:
    for y,h in gaps:
        add(pillar,'infill',187.875,y,122.375,.75,h,2,
            f'Fit in the front frame behind the W{flat} blocks. Keep the back flush with the toggles.')
def check_frames(sticks):
    """Match each infill to the actual work/sticks.json rail and toggle faces."""
    for key,at in [('W2S',3.5),('W14S',3.5),('W4F',2.625),('W12F',2.625)]:
        occupied=sorted((a,b) for face,kind,_,x,a,u,b in sticks
                        if face==key and kind in ('rail','toggle') and x<=at and at+.75<=u)
        assert occupied==rows,(key,'check infill heights',occupied)
        assert not any(x<at+.75 and u>at for face,kind,_,x,a,u,b in sticks
                       if face==key and kind in ('stile','infill')),(key,'infill through stile')

def clear(a,b):
    return any(a[i]+a[i+3]<=b[i] or b[i]+b[i+3]<=a[i] for i in range(3))

for i,piece in enumerate(parts):
    a=piece['box']
    assert all(clear(a,q['box']) for q in parts[:i])
    if piece['role']=='infill' and piece['wall'] in ('W4','W12'):
        # At 48″ the horizontal toggle itself also backs the triangular block.
        assert a[2]+a[5]==124.375

# Two half-width pieces per blank on K board 01. Rip the other two to 2 inches.
patterns=[[[f'K{i:02}',f'K{i+5:02}'] for i in range(1,6)],
          [[f'K{i:02}'] for i in range(11,16)],
          [[f'K{i:02}'] for i in range(16,21)]]
lookup={p['id']:p for p in parts}
assert len(lookup)==len(parts)==20
assert Counter(key for row in patterns for group in row for key in group)==Counter(lookup.keys())
offcuts=[]
for row in patterns:
    used=0
    for group in row:
        boxes=[lookup[key]['box'] for key in group]
        assert all(b[4]==boxes[0][4] for b in boxes)
        widths=[max(b[3],b[5]) for b in boxes]
        assert sum(widths)+sum(kerf for w in widths if w<3.5)<=3.5
        used+=boxes[0][4]+kerf
    assert used<=stock
    offcuts.append(stock-used)
assert offcuts==[16.625]*3
rear=[]
data=dict(parts=parts,boards=len(patterns),patterns=patterns,offcuts=offcuts,rear=rear)
