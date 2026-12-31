"""Check LAAF study 10 without a browser, external packages, or PDF analysis."""
from pathlib import Path
import json
import os
import sys
import zipfile

if not __debug__:
    raise SystemExit("Run without -O to enable layout checks.")
root = Path(__file__).resolve().parent
work = root / "work"
out = root / "outputs"
sys.dont_write_bytecode = True
sys.path.insert(0,str(work))
old = Path.cwd()
try:
    import skinlayout as design
finally:
    os.chdir(old)

def read(name):
    return json.loads((work/name).read_text(encoding="utf8"))

def check(ok, explanation):
    if not ok:
        raise SystemExit("Check failed: "+explanation)

with zipfile.ZipFile(root/"reference"/"Liars Finals Dec 16 2026.zip") as z:
    originals = [n for n in z.namelist() if not n.startswith('__MACOSX/') and n.lower().endswith(".pdf")]
    check(len(originals)==12, "expected 12 originals")
    for path in originals:
        check((work/"plans"/Path(path).name).read_bytes()==z.read(path), path)
print("12 original sheets match the designer archive.")
skin = read("skins.json")
check(skin == design.layout, "regenerate skins from skinlayout.py")
check(len(skin)==86 and len(design.sheets)==30 and len(design.walls)==19, "skin takeoff")
curve = read("deck.json")
check(len(curve)==63 and all(a[0]<b[0] for a,b in zip(curve,curve[1:])), "ordered trace")
shape = [[-84,0]] + curve + [[84,0]]
area = sum((u-x)*(y+v)/2 for (x,y),(u,v) in zip(shape,shape[1:]))/144
check(abs(area-120.50432523)<0.00001, "platform area")
pieces = read("sticks.json")
from collections import defaultdict
from itertools import combinations

frames=defaultdict(list)
for wall,kind,length,x,y,u,v in pieces:
    check(length==max(u-x,v-y) and min(u-x,v-y)==.75, "frame rectangle "+wall)
    frames[wall].append((kind,x,y,u,v))
pillars=["W2","W4","W6","W10","W12","W14"]
expected=(set(design.walls)-set(pillars))|{w+f for w in pillars for f in "FS"}
check(set(frames)==expected, "missing or extra frame faces")
for w in pillars:
    faces={"front","side","back"} if w in ("W4","W12") else {"front","side"}
    for y in (0,96):
        check({p["face"] for p in skin if p["wall"]==w and p["y"]==y}==faces,"pillar skins "+w)

for w in pillars:
    front,side=frames[w+"F"],frames[w+"S"]
    sw=max(u for _,_,_,u,_ in side)
    check(max(u for _,_,_,u,_ in front)==7.875 and sw=={"W4":9.25,"W12":9.5}.get(w,6.375), "pillar widths "+w)
    if w in ("W4","W12"):
        def horizontal(rows):
            return sorted((kind,y,v) for kind,_,y,_,v in rows if kind in ("rail","toggle"))
        rows=horizontal(front)
        check(rows==horizontal(side) and len(rows)==7 and sum(k=="rail" for k,_,_ in rows)==4, "front and setback rows "+w)
        run=7.875-(13.5-sw)
        check(run=={"W4":3.625,"W12":3.875}[w], "setback overlap "+w)
# W5 and W11 keep the original rough skin blanks. Only the narrow end
# is trimmed. Check the finished frame and its two seam supports separately.
for wall,seam,gross in [('W5',48,[48,21.25]),('W11',16.125,[21.25,48])]:
    rails=[(x,u) for k,x,y,u,v in frames[wall] if k=='rail']
    check(rails==[(0,64.125)]*4,wall+' finished frame width')
    for base in (0,96):
        spans=sorted((x,u) for k,x,y,u,v in frames[wall] if k=='stile' and y==base+.75)
        check(spans==[(0,.75),(seam-.375,seam+.375),(63.375,64.125)],wall+' end stiles and sheet seam')
        blanks=sorted((p['x'],p['w']) for p in skin if p['wall']==wall and p['y']==base)
        check(blanks==[(0,gross[0]),(gross[0],gross[1])],wall+' gross skin blanks')
head=sorted((x+u)/2 for k,x,y,u,v in frames['W8'] if k in ('stile','infill') and y==93.75)
check(head==[78.875,102.625,126.625,150.625,174.375],"W8 centre uprights")
check(sorted((p['x'],p['w'],p['h']) for p in skin if p['wall']=='W8' and p['y']==93)==[(78.5,24.125,60),(102.625,48,60),(150.625,24.125,60)],"W8 head skin joints")
for wall,rows in frames.items():
    for (_,x,y,u,v),(_,a,b,d,e) in combinations(rows,2):
        check(x>=d or a>=u or y>=e or b>=v, "overlapping members "+wall)
    # Check each bay between adjacent uprights. Rails back the 96-inch join.
    levels=defaultdict(list)
    for kind,x,y,u,v in rows:
        if kind in ("stile","infill"):
            levels[y,v].append((x,u))
        if wall=="W8":
            for a,b,d,e in [(78.5,0,174.75,93),(50,38.75,63,85),(190.25,38.75,203.25,85)]:
                check(x>=d or a>=u or y>=e or b>=v,"W8 opening blocked")
    for (y,v),posts in levels.items():
        posts.sort()
        for (_,left),(right,_) in zip(posts,posts[1:]):
            if any(k=="stile" and x>=left and u<=right and b<v and d>y
                   for k,x,b,u,d in rows):
                continue
            if (wall in ("W3","W7","W9","W13") and right-left==32) or (wall=="W8" and right-left==96.25):
                continue
            heights=sorted((b+d)/2 for k,x,b,u,d in rows if k=="toggle" and x==left and u==right and b>=y and d<=v)
            want=[h for h in range(24,154,24) if y+.375<=h<=v-.375 and (h==96 or v+.75-h>12)]
            if wall=="W8" and y==93.75:want=[120]
            if wall=="W8" and left in (50,190.25) and y==.75:
                want=[24,38.375,87.375]
            if not (wall=='W8' and left in (50,190.25) and y==.75):
                points=[y-.75]+heights+[v+.75]
                for i,(lo,hi) in enumerate(zip(points,points[1:])):
                    check(hi-lo<=(36 if i in (0,len(points)-2) else 24),wall+' support spacing at '+str(lo))
            check(heights==want, f"{wall} supports between {left} and {right} above {y}: {heights} vs {want}")
import recess,contacts,surround
contacts.check_frames(pieces)
# The 12 ft limit applies to each individual 1×4, including ripped stock.
# Adjacent panel rails are separate members. H01 is a 2×4.
members_1x4=[(length,wall,kind) for wall,kind,length,*coords in pieces]
members_1x4.extend((p['length'],'W8',p['id']) for p in recess.frames if p['kind']!='header')
members_1x4.extend((p['length'],'W8',p['id']) for p in surround.data['parts'] if p['kind']=='frame')
members_1x4.extend((p['box'][4],p['wall'],p['id']) for p in contacts.data['parts'])
members_1x4.extend((p['box'][4],p['wall'],p['id']) for p in contacts.data['rear'])
check(len(members_1x4)==613, '1x4 part count')
longest,wall,part=max(members_1x4)
check(longest<=144,f'{wall} {part} is {longest:g} inches and exceeds one 12 ft 1×4')
print(f'Longest individual 1×4 including W8 is {wall} {part} at {longest:g} inches.')
from stock08 import stock_groups
boards,narrow,wide=stock_groups(pieces,recess)
from collections import Counter
patterns=sorted(Counter(tuple(row) for row in boards).items(),reverse=True)
from stock08 import cut_length
drops=[144-cut_length(row) for idx,(row,n) in enumerate(patterns,1) if idx in (2,19,25,26) for _ in range(n)]
check(len(drops)==12 and min(drops)>=4.125,'rear corner block recovery')
bins=[]
for length in sorted(narrow, reverse=True):
    for i,used in enumerate(bins):
        if used+length+.125<=144:
            bins[i]+=length+.125
            break
    else:
        bins.append(length+.125)
check(max(bins)<=144 and sum(144-used>=19.125 for used in bins)>=2,"stock B and tie drops")
check((len(pieces),len(boards),len(bins),len(wide))==(459,99,24,22),"frame takeoff")
for wall in ('W3','W7','W9','W13'):
    top=max(v for k,x,y,u,v in frames[wall])
    check([(x,u) for k,x,y,u,v in frames[wall] if v==top and k=='rail']==[(0,{'W3':50.25,'W7':73.5,'W9':73.25,'W13':50.25}[wall])],wall+' continuous top')
check(sum(p[1]=="toggle" for p in pieces)==184,"toggle count")
print(f"{area:.3f} square feet, {len(skin)} blanks on {len(design.sheets)} skins, {len(pieces)} parts on 99 + 12 + 4 boards.")
print("Checked 24-inch grid and 36-inch edge limit, 6 pillar pairs of frames, W8 openings and rectangle clearances.")
# Saved platform coordinates must agree with the rules, the viewer and the original trace.
import platformlayout as plan
platform_data=read("platform.json")
check(platform_data == json.loads(json.dumps(plan.data)), "stale platform.json")
check(platform_data["outline"]==[[-84,0]]+curve+[[84,0]],"wrong deck trace")
check((plan.frame,plan.T,plan.top)==(5.25,.75,.75),"shop build-up")
check(len(plan.members)==31 and len(plan.legs)==36,"platform layout counts")
check(len({r["id"] for r in plan.members+plan.legs})==67,"duplicate location key")
def signed_area(points):
    return sum(x*v-d*u for (x,d),(u,v) in zip(points,points[1:]+points[:1]))/2
def intersect(subject,clip):
    # Clip against a convex polygon. All measurements in plan view.
    sign=1 if signed_area(clip)>0 else -1
    for (x,y),(u,v) in zip(clip,clip[1:]+clip[:1]):
        if not subject: return 0
        side=lambda p: sign*((u-x)*(p[1]-y)-(v-y)*(p[0]-x))
        a=subject[-1]; result=[]
        for b in subject:
            fa,fb=side(a),side(b)
            if (fa>=0)!=(fb>=0):
                result.append([a[k]+(b[k]-a[k])*fa/(fa-fb) for k in (0,1)])
            if fb>=0:result.append(b)
            a=b
        subject=result
    return abs(signed_area(subject))
check(sum(p["kind"]=="rib" for p in plan.members)==10,"rib quantity")
for p in plan.members:
    spec=('2x4',1.5,3.5,4.75) if p["kind"]=='rib' else ('plywood',.75,8.25,0) if p['kind']=='joint' else ('plywood',.75,5.25,3)
    check(tuple(p[k] for k in ["material","width","height","bottom"])==spec,p["id"]+" cross section")
    check(abs(signed_area(p["poly"]))>0 and p["length"]<=p["blank"]+.001<=96.001,p["id"]+" blank")
    for x,d in p["poly"]:
        check(abs(x)<=84.001 and 0<=d<=plan.on(curve,x)+.001,p["id"]+" outside trace")
for a,b in combinations(plan.members,2):
    check(intersect(a["poly"],b["poly"])<.001,"platform overlap "+a["id"]+" / "+b["id"])
import math
check(plan.data['option']=='B' and len(plan.posts)==4,'study version and load posts')
ribs=[p for p in plan.members if p['kind']=='rib']
check(sorted(p['a'][0] for p in ribs if p['length']==46.5)==[-24,-24,0,0,24,24],'central rib stations')
check(sorted(p['a'][1] for p in ribs if p['length']==34.5)==[24,24,48,48],'wing rib stations')
check(sum(p['kind']=='diagonal' for p in plan.members)==2,'two shoulder diagonals')
web,=[p for p in plan.members if p['kind']=='joint']
check(web['a']==[0,96.75] and web['b'][0]==0 and abs(web['b'][1]-min(d for x,d in plan.edge[6]['poly']))<.001,'centre support to E07')
check(all(p['kind']=='joint' or max(d for x,d in p['poly'])<=96.75 for p in plan.members),'no nose rim or ribs')
check([j['id'] for j in plan.legs if j['role']=='interior']==[f'J{i:02}' for i in range(1,20)],'19 corner legs')
for j in plan.legs:
    rect=j["poly"]
    check(abs(abs(signed_area(rect))-5.25)<.001,j['id']+" footprint")
    if j['role']=='interior':
        check(len(j['corner'])==2,j['id']+' corner members')
        for axis,member in enumerate(j['corner']):
            board=next(p for p in plan.members if p['id']==member)
            side,span=zip(*rect) if axis==0 else zip(*[(d,x) for x,d in rect])
            face,run=zip(*board['poly']) if axis==0 else zip(*[(d,x) for x,d in board['poly']])
            check(board['unit']==j['unit'] and (max(side)==min(face) or min(side)==max(face))
                  and min(run)<=min(span)<max(span)<=max(run),j['id']+' corner contact '+member)
    check(j['height']==plan.rise-plan.top,j['id']+" full height")
    check(all(abs(x)<=84.0001 and -.0001<=d<=plan.on(curve,x)+.0001 for x,d in rect),j['id']+" projects past curve")
    check(all(intersect(m["poly"],rect)<.0002 for m in plan.members),j["id"]+" frame overlap")
    if j['role']=='edge':
        check(abs(math.dist(rect[0],rect[1])-1.5)<.001,j['id']+' narrow face')
        centre=[sum(pair)/2 for pair in zip(*rect[:2])]
        check(math.dist(centre,plan.point(j['s']))<.03,j['id']+' wrap face')
for a,b in combinations(plan.legs,2):
    check(intersect(a["poly"],b["poly"])<.0001,a['id']+" overlaps "+b['id'])
print("Checked 31 profiles and 36 floor-to-deck legs including 19 corner, 4 interior and 13 perimeter posts.")
geo=read("layout.json")
check(len(geo["pages"])==4 and len(geo["arcs"])==3 and len(geo["angles"])==19,"layout keys")
check(geo["angles"]==read("flatangles.json"),"stale angles")
import curve3 as cv, math, recess
check(json.loads(json.dumps(cv.arcs))==geo["arcs"] and cv.err<=.684,"three-centre overlay")
for a,b in zip(cv.arcs,cv.arcs[1:]):
    check(a['end']==b['start'] and abs(math.dist(a['centre'],b['centre'])-abs(a['radius']-b['radius']))<1e-6,"arc tangency")
    check(abs(math.dist(a['centre'],a['end'])-a['radius'])<1e-6 and abs(math.dist(b['centre'],b['start'])-b['radius'])<1e-6,"arc meeting")
check(len(plan.edge)==13 and len(plan.strips)==6,"edge legs and bent lengths")
for seam,leg,a,b in zip(plan.bends['seams'],plan.bends['jointLegs'],plan.strips,plan.strips[1:]):
    j=next(p for p in plan.edge if p['id']==leg)
    check(abs(j['s']-seam)<.001 and math.dist(plan.point(seam),[sum(t)/2 for t in zip(*j['poly'][:2])])<.12,'butt joint '+leg)
    mid=len(a['poly'])//2
    check(a['poly'][mid-1]==b['poly'][0] and a['poly'][mid]==b['poly'][-1],'strip continuity')
check(all(p["length"]<p["blank"]<=96 and p['grain']==('short' if p['id'] in ['F2','F5'] else 'long') and p['blank']<=(48 if p['grain']=='short' else 96) and p['sheet']==31 for p in plan.strips),"fascia grain")
check(abs(sum(p['length'] for p in plan.strips)-plan.L-2*curve[0][1])<.001,"fascia coverage")
check(len(recess.liners)==6 and all(p['grain']=='short' and p['sheet']==35 and p['blank'][1]==3.5 and p['sy']>=48.5 for p in recess.liners),'short-grain liners')
check((len(frames['W8']),sum(p['wall']=='W8' for p in skin))==(73,14),'W8 front takeoff')
check((len(recess.frames),len(recess.skins),len(recess.whole),len(recess.rips))==(63,13,1,12),"W8 rear takeoff")
check(sum(map(len,recess.whole))==6 and sum(map(len,recess.rips))==56,'six sill boards and 56 ripped members')
check(all(sum(p['length']+.125 for p in run)<=144 for run in recess.whole+recess.rips),'W8 12 foot stock')
check(all(p['kind']=='plank' for p in recess.whole[0]),'W8 full-width stock reserved for sill planks')
check(all(.75 in p['box'][3:] and 1.5 in p['box'][3:] for run in recess.rips for p in run),'W8 ¾ × 1½ rips')
for bay in ('F','N1','N2'):
    for face in ('back','L','R'):
        surfaces=[p['box'] for p in recess.skins if p['bay']==bay and p['face']==face]
        members=[p['box'] for p in recess.frames if p['bay']==bay and p['face']==face and p['kind']!='sill']
        check(surfaces and members,'missing W8 surface or frame')
        for x,y,d,w,h,t in surfaces:
            if face=='back':
                check(d==12.125 and t==.125 and all(b[2]==d+t for b in members),'rear skin on audience side '+bay)
            elif face=='L':
                check(w==.125 and all(b[0]+b[3]==x for b in members),'left return lining '+bay)
            else:
                check(w==.125 and all(b[0]==x+w for b in members),'right return lining '+bay)
            if face!='back':
                check(d+t==12.125,'inside corner '+bay)
    for face in ('L','R'):
        shared=[p['box'] for p in recess.frames if p['bay']==bay and p['face']==face and p['kind']=='corner']
        check(len(shared)==1,'one shared rear corner '+bay+face)
        x,y,d,w,h,t=shared[0]
        check((d,w,t)==(11.5,.75,1.5),'corner section '+bay+face)
        for level in ([24,48,72] if bay=='F' else [72]):
            toggles=[p for p in recess.frames if p['bay']==bay and p['kind']=='toggle' and p['box'][1]==level-.375]
            side=[p['box'] for p in toggles if p['face']==face]
            rear=[p['box'] for p in toggles if p['face']=='back']
            check(y<=level-.375<level+.375<=y+h and len(side)==1,'shared corner height '+bay+face)
            a,b,c,u,v,z=side[0]
            check(c+z==d and a<=x<x+w<=a+u,'side toggle to shared corner '+bay+face)
            check(any((a==x+w if face=='L' else a+u==x) and d+t-c==.75 for a,b,c,u,v,z in rear),
                  'back toggle to shared corner '+bay+face)
        rails=[p['box'] for p in recess.frames if p['bay']==bay and p['face']==face and p['kind']=='rail']
        check(any(b+v==y for a,b,c,u,v,z in rails) and any(b==y+h for a,b,c,u,v,z in rails),
              'shared corner between return rails '+bay+face)
print("Checked pillar widths and direct joints, rear skins and shared return corners of all three W8 openings.")
for p in recess.frames:
    if p['kind']=='stile':
        x,y,d,w,h,t=p['box']
        want=[i for i in (24,48,72) if y<i<y+h and not (i==48 and y>=36)]
        for level in want:
            check(any(q['kind']=='toggle' and q['box'][1]+.375==level and q['bay']==p['bay'] and q['face']==p['face'] and
                (q['box'][0] in (x+w,) or q['box'][0]+q['box'][3]==x if p['face']=='back' else
                 q['box'][2]==d+t or q['box'][2]+q['box'][5]==d) for q in recess.frames),p['id']+' toggle')
# Every rear piece is in the same W8 coordinate system as its front frame.
def face_boxes(wall):
    return [[x,y,.125,u-x,v-y,3.5] for k,x,y,u,v in frames[wall]]
w8front=face_boxes('W8')
w8rear=[p['box'] for p in recess.frames]
for bay in ('N1','N2'):
    sill,=[p['box'] for p in recess.skins if p['bay']==bay and p['face']=='sill']
    x,y,d,w,h,t=sill
    check((d,w,t)==(.125,12.75,12) and [x-.125,y-.75,d,13,.75,3.5] in w8front,
          'first 3½ inches under sill '+bay)
    planks=sorted((p['box'] for p in recess.frames if p['bay']==bay and p['kind']=='plank'),key=lambda b:b[2])
    check(planks==[[x-1.625,y-.75,start,16,.75,depth] for start,depth in [(3.625,3.5),(7.125,3.5),(10.625,3.125)]],
          'continuous backing under sill and both returns '+bay)
check(len(recess.headers)==1 and recess.headers[0]['id']=='H01','W8 single 2×4 header')
x,y,d,w,h,t=recess.headers[0]['box']
check((x,y,d,w,h,t)==(108.625,36,12.25,36,3.5,1.5),'W8 36 inch header')
jambs=[p['box'] for p in recess.frames if p['face']=='back' and p['kind']=='stile']
for edge in (x-.75,x+w):
    check(any(a==edge and u==.75 and b<=y<y+h<=b+v and (c,z)==(d,t) for a,b,c,u,v,z in jambs),
          'header to jamb '+str(edge))
check(all(recess.clear(b,[x,0,0,w,y,16]) for b in w8front+w8rear+[p['box'] for p in recess.skins]),
      'W8 access opening clear')
check(all(recess.clear(a,b) for a,b in combinations(w8front+w8rear,2)),'W8 frame overlap')
print("Checked three arcs, fascia, liners, 63 W8 rear parts, 13 rear skins, six sill planks and the door head.")
html = (out/"Liars-Set-Walkthrough.html").read_text(encoding="utf8")
check("Liars-Carpentry-Study.pdf" in html and "Option B" in html, "viewer to print link")
for source in ("skins.json","deck.json","platform.json","layout.json"):
    check((work/source).read_text(encoding="utf8") in html, "outdated viewer data for "+source)
check((out/"Liars-Carpentry-Study.pdf").read_bytes().startswith(b"%PDF-"), "study PDF")
print("Viewer data and output headers checked. Geometry and counts only. No structural validation.")

