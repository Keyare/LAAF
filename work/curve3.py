"""Three tangent arcs for shop layout. Original deck.json remains the trace."""
import json,math
from pathlib import Path
points=json.loads(Path(__file__).with_name("deck.json").read_text())
s=points[0][1]
h=points[len(points)//2][1]
w=abs(points[0][0])
r=37.0
# Match both vertical sides and the downstage point. Internal tangency sets R.
a=w-r
q=h-s
R=(a*a+q*q-r*r)/(2*(q-r))
c=h-R
tx=a*R/(R-r)
td=c+(s-c)*R/(R-r)
centres=[(-a,s),(0.,c),(a,s)]
radii=[r,R,r]
ends=[(-w,s),(-tx,td),(tx,td),(w,s)]
arcs=[dict(id='C0'+str(i+1),start=ends[i],end=ends[i+1],centre=centres[i],radius=radii[i]) for i in range(3)]
def depth3(x):
    return c+math.sqrt(max(R*R-x*x,0)) if abs(x)<=tx else s+math.sqrt(max(r*r-(abs(x)-a)**2,0))
def sweep(i,n=72):
    x,d=centres[i];t,u=[math.atan2(v-d,z-x) for z,v in ends[i:i+2]]
    return [(x+radii[i]*math.cos(t+(u-t)*j/n),d+radii[i]*math.sin(t+(u-t)*j/n)) for j in range(n+1)]
# A ray through the two pivots separates the nearest arc regions.
def error(x,y):
    t=(y-c)*a/(s-c)
    return abs(math.hypot(x,y-c)-R) if abs(x)<=t else abs(math.hypot(abs(x)-a,y-s)-r)
def worst():
    errs=[]
    for (x,y),(u,v) in zip(points,points[1:]):
        dx,dy=u-x,v-y
        ts=[0,1]
        for X,D in centres:
            ts.append(((X-x)*dx+(D-y)*dy)/(dx*dx+dy*dy))
        for sign in [-1,1]:
            den=sign*dx*(s-c)-dy*a
            if den:ts.append(((y-c)*a-sign*x*(s-c))/den)
        errs.extend(error(x+k*dx,y+k*dy) for k in ts if 0<=k<=1)
    return max(errs)
err=worst()
if __name__=='__main__': print(arcs,err)

