"""Check LAAF study 15 without a browser, external packages, or PDF analysis."""
from pathlib import Path
import json
import os
import math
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
check(len(skin)==84 and set(design.sheets)==set(range(1,31))|{37} and len(design.walls)==19, "skin takeoff")
curve = read("deck.json")
check(len(curve)==63 and all(a[0]<b[0] for a,b in zip(curve,curve[1:])), "ordered trace")
shape = [[-84,0]] + curve + [[84,0]]
area = sum((u-x)*(y+v)/2 for (x,y),(u,v) in zip(shape,shape[1:]))/144
check(abs(area-120.50432523)<0.00001, "platform area")
pieces = read("sticks.json")
from collections import Counter, defaultdict
from itertools import combinations

frames=defaultdict(list)
for wall,kind,length,x,y,u,v in pieces:
    check(kind in ('rail','stile','backer','toggle','seam','closure','corner'), f"{wall} unexpected member {kind}")
    section=1.5 if kind=='seam' else .75
    check((u-x,v-y)==((section,length) if kind in ('stile','backer','closure','corner') else (length,section)),
          f"{wall} {kind} cut length or cross section")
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
    step=w in ('W4','W12')
    deep=w in ('W6','W10')
    h=153 if deep else 132
    check(max(u for _,_,_,u,_ in front)==7.875 and sw==(9.25 if step else 4.375 if deep else 6.375),'frame extents '+w)
    for face,rows,length in [('F',front,6.25 if step else 6.375),('S',side,4.875 if step else 3.625 if deep else 5.625)]:
        check([u-x for k,x,y,u,v in rows if k=='seam' and (y,v)==(95.25,96.75)]==[length], w+face+' seam')
        check(not any(k=='toggle' for k,*_ in rows),w+face+' intermediate toggles')
        check(sorted(y for k,x,y,u,v in rows if k=='rail')==([0,96,h-.75] if step and face=='S' else [0,h-.75]),w+face+' end rails')
    check(sorted((x,y,u,v) for k,x,y,u,v in front if k=='corner')==
          ([(7.125,.75,7.875,108),(7.125,108,7.875,152.25)] if deep else [(7.125,0,7.875,132)] if step else [(7.125,.75,7.875,131.25)]),w+' single shared corner')
    check({x for k,x,y,u,v in side if k=='stile'}=={4.875 if step else 3.625 if deep else 5.625},w+' rear stile only')
    if step:
        check(('rail',5.625,96,9.25,96.75) in side and ('rail',0,131.25,9.25,132) in side,w+' contact above mask')
        check([(y,v) for k,x,y,u,v in front if k=='stile' and x==2.625]==[(.75,95.25),(96.75,131.25)],w+' block support')
    if deep:
        check(sorted((y+v)/2 for k,x,y,u,v in front+side if k=='backer' and v-y==16)==[36,36,108],w+' staggered stiles')
# W5 and W11 keep the original rough skin blanks. Only the narrow end
# is trimmed. Check the finished frame and its two seam supports separately.
for wall,seam,gross in [('W5',48,[48,21.25]),('W11',16.125,[21.25,48])]:
    rails=[(x,u) for k,x,y,u,v in frames[wall] if k=='rail']
    check(sorted(rails)==[(0,seam)]*2+[(seam,64.125)]*2,wall+' finished frame units')
    spans=sorted((x,u) for k,x,y,u,v in frames[wall] if k=='stile')
    check(spans==[(0,.75),(seam-.75,seam),(seam,seam+.75),(63.375,64.125)],wall+' end stiles and sheet seam')
    for base in (0,96):
        blanks=sorted((p['x'],p['w']) for p in skin if p['wall']==wall and p['y']==base)
        check(blanks==[(0,gross[0]),(gross[0],gross[1])],wall+' gross skin blanks')
head=sorted((x+u)/2 for k,x,y,u,v in frames['W8'] if k=='stile' and y==93.75)
check(head==[78.875,102.625,150.625,174.375],"W8 head uprights only at edges and skin seams")
check(sorted((p['x'],p['w'],p['h']) for p in skin if p['wall']=='W8' and p['y']==93)==[(78.5,24.125,60),(102.625,48,60),(150.625,24.125,60)],"W8 head skin joints")
# The seam locations are independent of the cut schedule. Treat a pair of
# staggered cuts as one stile when checking the horizontal rows of a tall flat.
doors={'W3':9,'W7':13.4375,'W9':27,'W13':9.25}
def verify_flat(wall,rows):
    width,height=design.walls[wall]
    width={'W5':64.125,'W11':64.125,'W7':72.4375,'W9':72.4375}.get(wall,width)
    spans={}  # centre line -> required vertical run between rails
    rails=[(0,width,height-.75)]
    if wall=='W8':
        # Each 48″ outer frame runs 3⅝″ behind the adjoining entrance.
        wings=[(-3.625,44.375),(44.375,78.5),(174.75,207.625),(207.625,255.625)]
        rails=[(a,b,y) for a,b in wings for y in (0,152.25)]+[(78.5,174.75,y) for y in (93,152.25)]
        through={c for a,b in wings for c in (a+.375,b-.375)}
        def wing_seams(y):
            return {p['x'] for p in skin if p['wall']=='W8' and p['y']==y
                    and p['x']>0 and any(a<p['x']<b for a,b in wings)}
        low=wing_seams(0)|{49.625,63.375,189.875,203.625}
        high=wing_seams(96)
        spans.update(dict.fromkeys(through | (low & high),(.75,152.25)))
        spans.update(dict.fromkeys(low-high,(.75,95.25)))
        spans.update(dict.fromkeys(high-low,(96.75,152.25)))
        spans.update(dict.fromkeys(head,(93.75,152.25)))
    elif wall in doors:
        offset=doors[wall]
        rails.extend([(0,offset,0),(offset+32,width,0),(offset,offset+32,86.25)])
        spans.update(dict.fromkeys((.375,offset-.375,offset+32.375,width-.375),(.75,height-.75)))
    else:
        # W11 keeps a 48″ outside bay. Its narrow blank is trimmed to fit.
        seam=16.125 if wall=='W11' else next(p['x'] for p in skin if p['wall']==wall and p['x'])
        rails=[(a,b,y) for a,b in ((0,seam),(seam,width)) for y in (0,height-.75)]
        spans.update(dict.fromkeys((.375,seam-.375,seam+.375,width-.375),(.75,height-.75)))

    check(sorted((x,u,y) for k,x,y,u,v in rows if k=='rail')==sorted(rails),wall+' perimeter and head rails')
    cuts=defaultdict(list)
    for kind,x,y,u,v in rows:
        end=3.625 if wall=='W8' else 0
        check(-end<=x<u<=width+end and 0<=y<v<=height,f"{wall} {kind} outside the flat")
        if wall in doors:
            check(y>=86.25 or u<=offset or x>=offset+32,wall+' arch opening blocked')
        if wall=='W8':
            for a,b,d,e in [(78.5,0,174.75,93),(50,38.75,63,87),(190.25,38.75,203.25,87)]:
                check(x>=d or a>=u or y>=e or b>=v,"W8 opening blocked")
        if kind=='stile':
            cuts[(x+u)/2].append((y,v))
    check(cuts.keys()==spans.keys(),f"{wall} upright centres {sorted(cuts)} vs {sorted(spans)}")
    backers=[(x,y,u,v) for k,x,y,u,v in rows if k=='backer']
    joints=[]
    for centre,(lo,hi) in sorted(spans.items()):
        segments=sorted(cuts[centre])
        if hi-lo<=144:
            check(segments==[(lo,hi)],f"{wall} continuous stile at {centre}")
            continue
        join=segments[0][1]
        check(join in (36,108) and segments==[(lo,join),(join,hi)],f"{wall} stile joint at {centre}")
        matches=[(x,y,u,v) for x,y,u,v in backers
                 if (y,v)==(join-8,join+8) and (u==centre-.375 or x==centre+.375)]
        check(len(matches)==1,f"{wall} 16-inch backer at {centre}, {join}")
        backers.remove(matches[0])
        joints.append((centre,join))
    check(not backers,wall+' unused splice backing')
    for (x,y),(u,v) in zip(joints,joints[1:]):
        if wall=='W8' and not any(a<x<u<b for a,b in wings):
            continue  # Stagger within each unit.
        check(y!=v,f"{wall} joints should alternate between {x} and {u}")

    # Check each horizontal between stile edges. At 96″ the wall panels,
    # W8 wings and jambs have seams. An unbroken arch skin takes a toggle.
    want=[]
    for level in range(24,height,24):
        active=sorted(p for p,(lo,hi) in spans.items() if lo<level<hi)
        for p,q in zip(active,active[1:]):
            left,right=p+.375,q-.375
            if left>=right:
                continue
            arch=wall in doors and left==doors[wall]
            if arch and level<87:
                continue
            if wall=='W8':
                if 78.5<=left<174.75 and level<=96:
                    continue
                if left in (50,190.25) and level in (48,72):
                    continue
            want.append(('seam' if level==96 and not arch else 'toggle',left,right,level))
    if wall=='W8':
        want.extend(('toggle',a,a+13,c) for a in (50,190.25) for c in (38.375,87.375))
    actual=[(k,x,u,(y+v)/2) for k,x,y,u,v in rows if k in ('toggle','seam')]
    check(sorted(actual)==sorted(want),f"{wall} horizontal rows missing {set(want)-set(actual)}, extra {set(actual)-set(want)}")

for wall,rows in frames.items():
    for (_,x,y,u,v),(_,a,b,d,e) in combinations(rows,2):
        check(x>=d or a>=u or y>=e or b>=v, "overlapping members "+wall)
    if not wall.endswith(('F','S')):
        verify_flat(wall,rows)
import recess,contacts,surround
contacts.check_frames(pieces)
surround.check_lands(pieces)
for rec in contacts.members:
    key=rec['cut'][0]
    if key.endswith('S'):
        check(rec['depth']==(2.25 if key in ('W6S','W10S') else 1.5),key+' side timber depth')
# Mirrored entrance returns abut the flat before either 1/8-inch finish is fitted.
check(123.75+.125+2.25==126+.125,'bare return plane')
check(72.4375-.125-4.375==67.9375,'fitted W7/W9 skin width')
# The 12 ft limit applies to each individual 1×4, including ripped stock.
# H01 and the 96″ seam supports are separate 2×4s.
members_1x4=[(length,wall,kind) for wall,kind,length,*coords in pieces if kind!='seam']
members_1x4.extend((p['length'],'W8',p['id']) for p in recess.frames if p['kind']!='header')
members_1x4.extend((p['length'],'W8',p['id']) for p in surround.data['parts'] if p['kind']=='frame')
check(len(members_1x4)==474, '1x4 part count')
longest,wall,part=max(members_1x4)
check(longest<=144,f'{wall} {part} is {longest:g} inches and exceeds one 12 ft 1×4')
print(f'Longest individual 1×4 including W8 is {wall} {part} at {longest:g} inches.')
from stock08 import stock_groups, seam_patterns, cut_length, narrow_patterns, A_RECOVERY, D_PATTERNS, DEEP, D_RECOVERY
boards,narrow,wide=stock_groups(pieces,recess)
seam_boards=seam_patterns(pieces)
seams=[length for wall,kind,length,*_ in pieces if kind=='seam']
check(Counter(length for row in seam_boards for length in row)==Counter(r[2] for r in pieces if r[1]=='seam' and r[0] in design.walls),'wall seam lengths')
check(all(cut_length(row)<=96 for row in seam_boards),'2×4 seam stock including kerf')
full_width=[length for wall,kind,length,*_ in pieces
            if (wall in ('W6F','W10F') or not wall.endswith(('F','S'))) and kind!='seam']
check(Counter(sum(boards,[])+A_RECOVERY)==Counter(full_width),'1×4 flat lengths')
check(all(cut_length(row)<=144 for row in boards),'1×4 stock including kerf')
bins=narrow_patterns(narrow)
check(max(map(cut_length,bins))<=144 and Counter(sum(bins,[])+[5.625]*2)==Counter(narrow),'stock B and W11')
check(Counter(sum(D_PATTERNS,[])+D_RECOVERY)==Counter(length for wall,kind,length,*_ in pieces if wall in DEEP and kind!='seam'),'stock D cuts and recovery')
check(len(D_PATTERNS)==2 and max(map(cut_length,D_PATTERNS))<=144,'2¼-inch stock rip lengths')
check((len(pieces),len(full_width),len(narrow),len(wide))==(391,314,22,12),'frame takeoff')
check((len(boards),len(bins))==(101,8),'boards and ripped strips')
check((len(seams),len(seam_boards))==(33,6),'21 flat and 12 recovered pillar seam rails')
check(sum(p[1]=='toggle' for p in pieces)==142,'toggle count')
check(sum(p[1]=='backer' for p in pieces)==23,'stile backer count')
sched=read('flat-schedule.json')
check(sched['totals']==dict(frames=25,standard=10,custom=15,customAtFloor=14,customOverhead=1),'F10 totals')
print(f"Platform area {area:.3f} square feet, {len(skin)} blanks on sheets 1–30 and 37, {len(pieces)} frame parts.")
print(f"Flat, mask and pillar stock: {len(boards)} + {(len(bins)+1)//2} + 6 + {len(D_PATTERNS)} boards of 1×4 and {len(seam_boards)} seam boards of 2×4.")
print("Checked 24-inch rows, 33 seam supports, 23 backed staggered stiles, 6 pillar pairs of frames and W8 openings.")
# Saved platform coordinates must agree with the rules, the viewer and the original trace.
import platformlayout as plan
platform_data=read("platform.json")
check(platform_data == json.loads(json.dumps(plan.data)), "stale platform.json")
# Find reusable units by their actual rails and compare with the viewer.
standard=read('standards.json')
check(standard==platform_data['standards'],'stale standard flat detail')
check([standard[k] for k in ('width','stileThickness','depth','skinThickness','seamThickness','stockLength')]
      ==[48,.75,3.5,.125,1.5,144],'standard flat stock dimensions')
for height in (96,132,144,153):
    template=standard['heights'][str(height)]
    check(template['skinHeights']==([96] if height==96 else [96,height-96]),f'{height} standard skin heights')
    check(template['toggleCentres']==[h for h in range(24,height,24) if h!=96],f'{height} standard toggle rows')
    if height>144:
        check(template['jointCentresBackView']==[108,36] and template['backerLength']==16,'153 standard stagger')
units=defaultdict(list)
for wall,rows in frames.items():
    if wall.endswith(('F','S')):
        continue
    height=design.walls[wall][1]
    for k,a,y,b,v in rows:
        if k!='rail' or b-a!=standard['width'] or v!=height:
            continue
        units[wall].append([a,b])
        template=standard['heights'][str(height)]
        inside=[r for r in rows if a<=r[1] and r[3]<=b]
        check(not any(x<a<u or x<b<u for _,x,_,u,_ in rows),wall+' member bridges a standard frame boundary')
        check(('rail',a,0,b,.75) in inside,wall+' standard bottom rail')
        check(sorted((x,u,(y+v)/2) for kind,x,y,u,v in inside if kind=='toggle')==
              [(a+.75,b-.75,level) for level in template['toggleCentres']],wall+' standard 46½″ toggles')
        check([(x,y,u,v) for kind,x,y,u,v in inside if kind=='seam']==
              ([(a+.75,95.25,b-.75,96.75)] if height>96 else []),wall+' standard 2×4')
        if height>144:
            # Reading across the back reverses the local face X axis.
            joints=[min(y2 for kind,x1,y1,x2,y2 in inside if kind=='stile' and x1==x) for x in (b-.75,a)]
            check(joints==template['jointCentresBackView'],wall+' standard back-view joint order')
check({w:sorted(ranges) for w,ranges in units.items()}==platform_data['modules'],'standard module locations')
check(Counter(design.walls[w][1] for w in units for _ in units[w])=={96:4,132:4,153:2},'ten standard frames')

# The long and short edges of the continuous closure post and its ⅛″
# skin terminate on parallel bare and finished faces at W4 / W12.
sight=platform_data['sightlines']
check(sight['bevel']==30 and len(sight['depths'])==3,'sightline bevel')
for offset,depth in zip((0,.125),sight['skinDepths']):
    check(abs(185.25+offset+(depth-2)*math.sqrt(3)-sight['tip'])<1e-6,'reveal at finished angled face')
for offset,depth in zip((.125,.875),sight['depths'][1:]):
    check(abs(185.25+offset+(depth-2)*math.sqrt(3)-sight['tip']-.25)<1e-6,'bevel on bare angled flat')
check(abs(sight['tip']-sight['trim']*math.sqrt(3)/2+.0625-185.375)<1e-6,'W5/W11 square skin edge at bevel')
check(sight['depths'][0]<3.25 and sight['depths'][1]<3.5,'closure blank allowance')
check(sorted((p['id'],p['w'],p['y'],p['h'],p['sheet']) for p in sight['skins'])==
      sorted((w+'R'+suffix,3.25,y,h,35 if suffix else sheet) for w,sheet in [('W4',32),('W12',33)]
             for suffix,y,h in [('',0,96),('T',96,36)]),'sightline skins')
shared=[]
for sheet,items in design.sheets.items():
    if sheet>=32:
        shared.extend((sheet,x,y,w,h) for key,x,y,w,h,_ in items)
shared.extend((p['sheet'],p['sx'],p['sy'],*p['blank']) for p in recess.skins+recess.liners)
for p in sight['skins']:
    w,h=(p['h'],p['w']) if p['rotated'] else (p['w'],p['h'])
    shared.append((p['sheet'],p['sx'],p['sy'],w,h))
for (s,x,y,w,h),(t,a,b,u,v) in combinations(shared,2):
    check(s!=t or x+w+.125<=a or a+u+.125<=x or y+h+.125<=b or b+v+.125<=y,
          f'skin overlap on shared sheet {s}')
print('Checked ten standard frames, W4/W12 closure posts and skins, and shared sheets.')
check(platform_data["outline"]==[[-84,0]]+curve+[[84,0]],"wrong deck trace")
check((plan.frame,plan.T,plan.top)==(5.25,.75,.75),"shop build-up")
check(len(plan.members)==32 and len(plan.legs)==36,"platform layout counts")
check(len({r["id"] for r in plan.members+plan.legs})==68,"duplicate location key")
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
check(plan.data['option']=='B' and len(plan.posts)==4,'study version and load posts')
ribs=[p for p in plan.members if p['kind']=='rib']
check(sorted(p['a'][0] for p in ribs if p['length']==46.5)==[-24,-24,0,0,24,24],'central rib stations')
check(sorted(p['a'][1] for p in ribs if p['length']==34.5)==[24,24,48,48],'wing rib stations')
check(sum(p['kind']=='diagonal' for p in plan.members)==2,'two shoulder diagonals')
webs=[p for p in plan.members if p['kind']=='joint']
check([p['a'] for p in webs]==[[-.375,96.75],[.375,96.75]],'paired centre webs')
for web in webs: check(web['b'][0]==web['a'][0] and abs(web['b'][1]-min(d for x,d in plan.edge[6]['poly']))<.001,'centre support to E07')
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
print("Checked 32 profiles and 36 floor-to-deck legs including 19 corner, 4 interior and 13 perimeter posts.")
geo=read('layout.json')
check(dict(geo['doors'])=={'W3':22.125,'W7':25.0625,'W9':42.875,'W13':25.25},'G03 fitted offsets')
check(all(r['modelFaceWidth']==72.4375 for r in geo['angles'] if r['id'] in ('W7','W9')),'W7/W9 widths')
check(len(geo["pages"])==4 and len(geo["arcs"])==3 and len(geo["angles"])==19,"layout keys")
check(geo["angles"]==read("flatangles.json"),"stale angles")
# P03 keeps the full central riser. The three nose pieces meet its downstage edge.
alt=platform_data['fourSheet']
check(alt['C1']==[-24,24,0,96] and alt['D3']==[-24,24,96,114.5] and len(alt)==8,'P03 C1 and D3')
check(all(alt[k][2]==96 for k in ('D3','D4','D5')),'P03 straight nose seam')
check(96<min(plan.on(curve,x) for x in (-24,24)) and max(y for x,y in curve)<114.5,'P03 D3 blank depth')
# Test the opposite nesting of the tips at every breakpoint of both traced edges.
saw=.125
left=48+saw
rem=48-2*(12+saw)
def tip(x): return max(0,plan.on(curve,x)-96)
tests={left,96}|{u for x,d in curve for u in (left-24-x,120-x) if left<=u<=96}
check(rem>=18.5 and min(rem-tip(left-24-u)-tip(120-u) for u in tests)>saw,'P03 D4 D5 cut clearance')

import curve3 as cv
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
check((len(frames['W8']),sum(p['wall']=='W8' for p in skin))==(89,12),'W8 front takeoff')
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
check("markStandards" in html and "standardStatus" in html and "Study 15" in html, "standard flat highlight")
check("Liars-Carpentry-Study.pdf" in html and "Option B" in html, "viewer to print link")
check(len(read15:=json.loads((work/"backing.json").read_text(encoding="utf8")))==138 and len({b["id"] for b in read15})==138, "BK schedule")
from collections import Counter
check(Counter(t["kind"] for t in json.loads((work/"connections.json").read_text(encoding="utf8")))==dict(floor=40,tie=72,post=24,free=12,base=10,head=2,brace=8),"Connection symbol totals")
for source in ("skins.json","deck.json","platform.json","layout.json","alternate15.json","backing.js","connections.js","inspect.js"):
    check((work/source).read_text(encoding="utf8") in html, "outdated viewer data for "+source)
for name in ("Liars-Carpentry-Study.pdf","Standard-Flats.pdf"):
    check((out/name).read_bytes().startswith(b"%PDF-"), name)
print("Viewer data and output headers checked. Geometry and counts only. No structural validation.")

