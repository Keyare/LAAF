"""W8. X from left, Y above stage, D positive UPSTAGE. Include both 1/8 skins."""
from itertools import combinations
frames=[];skins=[]
# Stage-referenced elevations. All panels retain rail and stile pairs at
# their boundaries, including the opening, vertical seams and niche returns.
support_levels=(24,48,72)
def skin(id,bay,face,box,blank,sheet,sx,sy):
    skins.append(dict(id=id,bay=bay,face=face,box=box,blank=blank,sheet=sheet,sx=sx,sy=sy))
def panel(bay,face,x,y,d,width,h):
    def add(kind,a,b,w,v):
        rip=face!='back'
        box=[x+a,y+b,d,w,v,3.5] if not rip else [x,y+b,d+a,1.5,v,w]
        frames.append(dict(id='A%02d'%(len(frames)+1),bay=bay,face=face,kind=kind,box=box,length=max(w,v),rip=rip))
    for b in [0,h-.75]:add('rail',0,b,width,.75)
    for a in [0,width-.75]:add('stile',a,.75,.75,h-1.5)
    levels=[y]
    for level in support_levels:
        # At the 36 in. access head and 38.75 in. niche sills,
        # omit the first row only if 72 in. is within 36 of the rail.
        if level==48 and 0<level-y<=12 and 72-y<=36:continue
        if y+.75<=level-.375 and level+.375<=y+h-.75:
            add('toggle',.75,level-y-.375,width-1.5,.75)
            levels.append(level)
    levels.append(y+h)
    assert all(0<b-a<=36 for a,b in zip(levels,levels[1:])),(bay,face,levels)
for i,(bay,x,w,y,h) in enumerate([('F',78.5,96.25,0,93),('N1',50,13,38.75,47.75),('N2',190.25,13,38.75,47.75)]):
    for j,face in enumerate(['L','R']):
        panel(bay,face,x-1.5 if j==0 else x+w,y,3.625,12.125,h)
        bx=x if j==0 else x+w-.125
        # Notch front of each niche return back 3.5 above spring.
        skin(bay+face,bay,face,[bx,y,.125,.125,h,12],[12,h] if not i else [h,12],32+j if not i else 35,
            30.25 if not i else 0,0 if not i else (2*(i-1)+j)*12.125)
    if not i:
        for k,(a,b,s,t) in enumerate([(78.5,0,30.125,93),(108.625,36,36,57),(144.625,0,30.125,93)]):
            panel(bay,'back',a,b,12.25,s,t)
            skin(('FB1','FH','FB2')[k],bay,'back',[a,b,12.125,s,t,.125],[s,t],(32,34,33)[k],0,0)
    else:
        panel(bay,'back',x,y,12.25,w,h)
        skin(bay+'B',bay,'back',[x,y,12.125,w,h,.125],[h,w],34,0,57.125+13.125*(i-1))
        skin(bay+'S',bay,'sill',[x+.125,y,.125,w-.25,.125,12],[w-.25,12],34,13*(i-1),83.375)
        frames.append(dict(id='A%02d'%(len(frames)+1),bay=bay,face='back',kind='sill',box=[x,38,12.125,w,.75,3.5],length=w,rip=False))
        for u in [.125,5.75,w-1.625]:
            frames.append(dict(id='A%02d'%(len(frames)+1),bay=bay,face='sill',kind='bearer',box=[x+u,38,3.625,1.5,.75,8.5],length=8.5,rip=True))
# Short-grain liners share 35 with the four straight returns.
# Face grain follows Y (96 in.). Liner lengths go across X (48 in.).
liners=[dict(id=k,sheet=35,sx=0,sy=48.5+3.625*i,blank=[42,3.5],grain="short")
        for i,k in enumerate(['W3','W7','W9','W13'])]
liners += [dict(id=k,sheet=35,sx=i*23.125,sy=63,blank=[23,3.5],grain="short")
           for i,k in enumerate(['N1','N2'])]
def pack(rip):
    bins=[]
    for p in sorted([p for p in frames if p['rip']==rip],key=lambda p:-p['length']):
        for row in bins:
            if sum(m['length']+.125 for m in row)+p['length']+.125<=144:
                row.append(p);break
        else:bins.append([p])
    return bins
whole=pack(False);rips=pack(True)
for p in skins+liners:
    assert p['sx']+p['blank'][0]<=48 and p['sy']+p['blank'][1]<=96
for p,q in combinations(skins+liners,2):
    if p['sheet']==q['sheet']:
        assert any(a[k]+a['blank'][i]+.125<=b[k] for a,b in [(p,q),(q,p)] for i,k in enumerate(['sx','sy'])),(p,q)
def clear(a,b):
    return any(a[i]+a[i+3]<=b[i] or b[i]+b[i+3]<=a[i] for i in range(3))
for a,b in combinations(frames,2):assert clear(a['box'],b['box']),(a,b)
for p in frames+skins:
    assert clear(p['box'],[108.625,0,0,36,36,16]),p
    for x in [50,190.25]:assert clear(p['box'],[x+.125,38.875,3.625,12.75,115,8.5]),p
data=dict(frames=frames,skins=skins,liners=liners)
if __name__=='__main__':
    print(len(frames),'pieces',len(whole),'whole',len(rips),'rip runs',len(skins),'skins')
    for row in whole+rips:print(*(p['length'] for p in row))

