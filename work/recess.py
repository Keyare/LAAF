"""W8. X from left, Y above stage, D positive UPSTAGE. Include both 1/8 skins."""
from itertools import combinations
frames=[];skins=[]
# Each rear corner has one 3/4 x 1-1/2 upright along the return.
# Its inside face runs from D11.5 to D13. The lining laps 5/8, the back
# toggles meet the final 3/4, and both ends land on the return rails.
support_levels=(24,48,72)
def skin(id,bay,face,box,blank,sheet,sx,sy):
    skins.append(dict(id=id,bay=bay,face=face,box=box,blank=blank,sheet=sheet,sx=sx,sy=sy))
def panel(bay,face,x,y,d,width,h):
    def add(kind,a,b,w,v):
        rip=True
        box=[x+a,y+b,d,w,v,1.5] if face=='back' else [x,y+b,d+a,1.5,v,w]
        frames.append(dict(id='A%02d'%(len(frames)+1),bay=bay,face=face,kind=kind,box=box,length=max(w,v),rip=rip))
    cap=face=='back' and bay=='F' and y==36
    sill=3.5 if cap else .75
    if cap:
        frames.append(dict(id='H01',bay=bay,face=face,kind='header',
                           box=[x,y,d,width,sill,1.5],length=width,rip=None))
    else:add('rail',0,0,width,.75)
    add('rail',0,h-.75,width,.75)
    if face=='back':
        # Keep the seam jambs and FH side stiles. The outermost stiles
        # are now the shared return posts, reached by the back toggles.
        lo=.75 if bay=='F' and x!=78.5 else 0
        hi=width-.75 if bay=='F' and x+width!=174.75 else width
        if lo:add('stile',0,sill,.75,h-sill-.75)
        if hi<width:add('stile',hi,sill,.75,h-sill-.75)
    else:
        add('stile',0,.75,.75,h-1.5)
        lo,hi=.75,11.5-d
        frames.append(dict(id='A%02d'%(len(frames)+1),bay=bay,face=face,kind='corner',
                           box=[x+(.75 if face=='L' else 0),y+.75,11.5,.75,h-1.5,1.5],
                           length=h-1.5,rip=True))
    levels=[y]
    for level in support_levels:
        # At the 36 in. access head and 38.75 in. niche sills,
        # omit the first row only if 72 in. is within 36 of the rail.
        if level==48 and 0<level-y<=12 and 72-y<=36:continue
        if y+.75<=level-.375 and level+.375<=y+h-.75:
            add('toggle',lo,level-y-.375,hi-lo,.75)
            levels.append(level)
    levels.append(y+h)
    assert all(0<b-a<=36 for a,b in zip(levels,levels[1:])),(bay,face,levels)
for i,(bay,x,w,y,h) in enumerate([('F',78.5,96.25,0,93),('N1',50,13,38.75,47.75),('N2',190.25,13,38.75,47.75)]):
    for j,face in enumerate(['L','R']):
        panel(bay,face,x-1.5 if j==0 else x+w,y,3.625,10.125,h)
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
        # Flat boards span beneath both side returns. The existing face rail
        # already carries the first 3.5 in. Trim only the last board in width.
        for d,t in [(3.625,3.5),(7.125,3.5),(10.625,3.125)]:
            frames.append(dict(id='A%02d'%(len(frames)+1),bay=bay,face='sill',kind='plank',
                               box=[x-1.5,38,d,w+3,.75,t],length=w+3,rip=False))

# 3/4 in. plywood plates, separate from 1x4 counts. See W08 and B03.
# Local X from the left of each elevation. Y at bottom, D upstage.
plates=[]
def splice(wall,role,x,y,d):
    plates.append(dict(id='JP%02d'%(len(plates)+1),wall=wall,role=role,x=x,
                       box=[x-6,y,d,12,3.5,.75]))
for wall,h,xs in [('W3',132,[9,41]),('W7',153,[14.5,46.5]),('W8',153,[78.5,174.75]),
                  ('W9',153,[27,59]),('W13',132,[9.25,41.25])]:
    for x in xs:splice(wall,'top',x,h-3.5,3.625)
for x in (78.5,174.75):splice('W8','shoulder',x,93,3.625)
for x in (108.625,144.625):splice('W8','rear',x,89.5,13.75)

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
headers=[p for p in frames if p['kind']=='header']
assert len(headers)==1 and headers[0]['box']==[108.625,36,12.25,36,3.5,1.5]
assert len(frames)==sum(map(len,whole+rips))+len(headers)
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
data=dict(frames=frames,skins=skins,liners=liners,plates=plates)
if __name__=='__main__':
    print(len(frames),'pieces',len(whole),'whole',len(rips),'rip runs',len(skins),'skins')
    for row in whole+rips:print(*(p['length'] for p in row))

