from collections import Counter
import itertools
import highspy as hs
from math import prod
H=hs.Highs()
H.silent()
H.setOptionValue("time_limit",12)
K=.125
S={
'W1':(2,[48,30.5],132),'W5':(2,[48,21.25],132),
'W3':(2,[9,9.25],132),'W7':(2,[14.5,27],153),
'W8':(1,[48,30.5,29.25,48],153),
'M1':(2,[48,23],96),'M2':(2,[48,7.75],96)}
count=Counter()
for k,(qty,ws,h) in S.items():
 for w in ws:
  count[w,96]+=qty
  if h>96:count[w,h-96]+=qty
count[32,59.75]=2
count[32,80.75]=2
count[32,60]=2
count[32.25,60]=1
print(sum(w*h*q for (w,h),q in count.items())/4608, count)
pats={}
def add(px,py,offx=0,offy=0):
 a,b,x=px
 c,d,y=py
 return (max(a,c+offx),max(b,d+offy),x+[(item,u+offx,v+offy,rot) for item,u,v,rot in y])
def items(p):
 return tuple(sorted(x[0] for x in p[2]))
def save(p):
 w,h,x=p;k=items(p)
 if w>48 or h>96:return
 if not all(n<=count[item] for item,n in Counter(k).items()):return
 if k in pats and pats[k][0]*pats[k][1]<=w*h:return
 pats[k]=p
# Enumerate rigid rip patterns and their stack permutations
strips=[]
def stack(p,d,start):
 if p[2]:
  strips.append(p)
 if len(p[2])>=2:return
 for ix,((a,b),rot,(w,h)) in enumerate(d[start:],start):
  if b+p[1]+(K if p[2] else 0)>96:continue
  if p[2] and abs(p[0]-a)>10:continue
  stack(add(p,(a,b,[((w,h),0,0,rot)]),0,p[1]+(K if p[2] else 0)),d,ix)
d=[(ab,r,(w,h)) for w,h in count for r,ab in enumerate([(w,h),(h,w)]) if ab[0]<=48 and ab[1]<=96]
stack((0,0,[]),d,0)
strips=sorted(strips,key=lambda p:p[0])
print(len(strips))
def side(p,start):
 if p[2]:save(p)
 if len(p[2])>=5:return
 for i,s in enumerate(strips[start:],start):
  if s[0]+p[0]+(K if p[2] else 0)>48:return
  c=add(p,s,p[0]+(K if p[2] else 0),0)
  if not all(n<=count[item] for item,n in Counter(items(c)).items()):continue
  side(c,i)
side((0,0,[]),0)
print(len(pats))
var={k:H.addVariable(lb=0,ub=10,type=hs.HighsVarType.kInteger,obj=1+(len(k)-1)*0.0002) for k in pats}
for i,n in count.items():
 H.addConstr(H.qsum(k.count(i)*v for k,v in var.items() if i in k)==n)
H.run()
print(H.getModelStatus(), H.getObjectiveValue())
for k,v in var.items():
 if H.val(v)>.9:print(round(H.val(v)),pats[k])

