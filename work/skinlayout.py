from collections import Counter,defaultdict
from pathlib import Path
from itertools import combinations
import json,os
os.chdir(Path(__file__).resolve().parent)
walls={}
pieces={}
sheets=defaultdict(list)
layout=[]
def define(w,height,seg,full=False):
 wall=w if type(w)==str else 'W'+str(w)
 x=0
 for index,s in enumerate(seg):
  key = wall + chr(65+index)
  if type(s)==tuple: wid,off=s
  else: wid=s;off=0
  def record(id,y,h):
   pieces[id]=dict(wall=wall,id=id,x=x,y=y,w=wid,h=h)
  if off or height==96:record(key,off,height-off)
  else:record(key,0,96);record(key.lower().upper()+'T',96,height-96)
  x+=wid
 walls[wall]=(x,height)
define(1,132,[48,30.5])
define(15,132,[30.5,48])
define(5,132,[48,21.25])
define(11,132,[21.25,48])
define(3,132,[9,(32,72.25),9.25])
define(13,132,[9.25,(32,72.25),9])
define(7,153,[14.5,(32,72.25),27])
define(9,153,[27,(32,72.25),14.5])
define(8,153,[19.5,11,48,(24.125,93),(48,93),(24.125,93),48,29.25])
# Reuse the same four bays on the upper left. A separate upper layout
# frees a 48 in. wide centre blank for W8E without buying another sheet.
x=0
for key,width in [('W8AT',19.5),('W8BT',20.5),('W8CT',23.25),('W8CT2',15.25)]:
 pieces[key]=dict(wall='W8',id=key,x=x,y=96,w=width,h=57)
 x+=width
assert x==78.5
define('M1',96,[48,23])
define('M4',96,[23,48])
define('M2',96,[48,7.75])
define('M3',96,[7.75,48])
assert walls['W8']==(252,153)
assert walls['W9']==(73.5,153)
K=.125
pillars={}
for num in (2,4,6,10,12,14):
 wall='W'+str(num)
 faces={'front':8,'side':2,'back':5.5} if num in (4,12) else {'front':8,'side':8-.125}
 height=153 if num in (6,10) else 132
 pillars[wall]=faces
 offset=0
 for face,w in faces.items():
  for suffix,y,h in [('',0,96),('T',96,height-96)]:
   key=wall+face[0].upper()+suffix
   pieces[key]=dict(wall=wall,id=key,x=offset,y=y,w=w,h=h,face=face)
  offset+=w
 walls[wall]=(offset,height)
def add(s,id,x,y,r=False):
 d=pieces[id];assert 'sheet' not in d;d['sheet']=s
 w,h=d['w'],d['h']
 if r:w,h=h,w
 sheets[s].append((id,x,y,w,h,r))
 assert x+w<=48 and y+h<=96,(s,id,x,y,w,h)
def row(s,y,*keys):
 x=0
 for k in keys:
  add(s,k,x,y)
  x+=pieces[k]['w']+K
for s,id in enumerate(['W1A','W15B','W5A','W11B','W8C','W8G','M1A','M4B','M2A','M3B'],1):row(s,0,id)
row(11,0,'W1B','W3C','M2B')
row(12,0,'W15A','W13A','M3A')
row(13,0,'W8H','W3A','W13C')
row(14,0,'W7B','W7A')
row(15,0,'W9B','W9C')
row(16,0,'M1B','W5B','W4S')
row(17,0,'M4A','W11A','W12S')
row(18,0,'W7C','W8A')
row(19,0,'W9A','W8B','W6FT')
add(19,'W2FT',38.25,57.125)
row(20,0,'W3B','W7AT')
row(20,59.875,'W1AT')
row(21,0,'W13B','W9CT')
row(21,59.875,'W15BT')
row(22,0,'W8HT','W6ST','W10ST')
row(22,57.125,'W5AT')
add(22,'W4ST',0,93.25,True)
row(23,0,'W8GT')
row(23,57.125,'W11BT')
add(23,'W12ST',0,93.25,True)
row(24,0,'W7CT','W8AT')
row(24,57.125,'W1BT','W3AT','W14FT')
row(25,0,'W9AT','W8BT')
row(25,57.125,'W15AT','W13CT','W14ST')
row(26,0,'W8E')
row(27,0,'W8D','W8CT')
row(28,0,'W8F','W8CT2','W10FT')
for s,ids in [(26,['W5BT','W4FT','W4BT']),(27,['W11AT','W12FT','W12BT']),(28,['W3CT','W13AT','W2ST'])]:
 y=60.125
 for key in ids:
  add(s,key,0,y,True)
  y+=pieces[key]['w']+K
 assert y<=96
row(29,0,'W2F','W4F','W6F','W2S','W6S','W4B')
row(30,0,'W14F','W12F','W10F','W14S','W10S','W12B')
offcuts={14:[(0,80.875,32,15.125)],15:[(0,80.875,32,15.125)],
         26:[(36.125,60.125,11.875,35.875)],
         27:[(36.125,60.125,11.875,35.875)],28:[(36.125,60.125,11.875,35.875)]}
for s,drops in offcuts.items():
 for x,y,w,h in drops:
  assert x+w<=48 and y+h<=96
  for key,a,b,t,v,_ in sheets[s]:
   assert x+w+K<=a or y+h+K<=b or a+t+K<=x or b+v+K<=y,(s,key)
for s,sh in sheets.items():
 for a,b in combinations(sh,2):
  assert (a[1]+a[3]+K<=b[1] or a[2]+a[4]+K<=b[2] or b[1]+b[3]+K<=a[1] or b[2]+b[4]+K<=a[2]),(s,a,b)
for wall,(width,height) in walls.items():
 blanks=[v for v in pieces.values() if v['wall']==wall]
 for a,b in combinations(blanks,2):
  assert a['x']+a['w']<=b['x'] or a['y']+a['h']<=b['y'] or b['x']+b['w']<=a['x'] or b['y']+b['h']<=a['y'],(a,b)
 diff=width*height-sum(v['w']*v['h'] for v in blanks)
 assert diff==(96.25*93 if wall=='W8' else 32*72.25 if wall in ['W3','W7','W9','W13'] else 0)
assert all('sheet' in b for b in pieces.values())
layout=list(pieces.values())
area=sum(i['w']*i['h'] for i in layout)/144
assert len(sheets)==30 and len(layout)==86
assert sum(1 for b in layout if 'face' in b)==28
assert all(8+K<=offcuts[n][0][2] and 21+K<=offcuts[n][0][3] for n in (26,27))
if __name__=='__main__':
 print(walls,len(pieces),area,area/(32*len(sheets)))
 Path("skins.json").write_text(json.dumps(layout,indent=2))
 for i,ps in sheets.items():print(i,ps)
