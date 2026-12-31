"""Check LAAF study 03 without a browser, external packages, or PDF analysis."""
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
check(len(skin)==85 and len(design.sheets)==30 and len(design.walls)==19, "skin takeoff")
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
            want=[h for h in range(24,154,24) if y+.375<=h<=v-.375]
            if wall=="W8" and left in (50,190.25) and y==.75:
                want=[24,38.375,85.375]
            check(heights==want, f"{wall} supports between {left} and {right} above {y}: {heights} vs {want}")
def stock(ripped):
    bins=[]
    subset=[r for r in pieces if r[0].endswith(("F","S"))==ripped]
    for wall,kind,length,x,y,u,v in sorted(subset,key=lambda a:-a[2]):
        for i,used in enumerate(bins):
            if used+length+.125<=144:
                bins[i]+=length+.125
                break
        else:
            bins.append(length+.125)
    check(max(bins)<=144,"stock length")
    return len(bins)
whole,rips=stock(False),stock(True)
check((len(pieces),whole,rips)==(522,107,28),"frame takeoff")
check(sum(p[1]=="toggle" for p in pieces)==238, "toggle count")
print(f"{area:.3f} square feet, {len(skin)} blanks on {len(design.sheets)} skins, {len(pieces)} parts on {whole+(rips+1)//2} boards.")
print("Checked 24-inch grid, 6 pillar pairs of frames, W8 openings and rectangle clearances.")
# Saved platform coordinates must agree with the rules, the viewer and the original trace.
import platformlayout as plan
platform_data=read("platform.json")
check(platform_data == plan.data, "stale platform.json")
check(platform_data["outline"]==[[-84,0]]+curve+[[84,0]],"wrong deck trace")
check((plan.frame,plan.T,plan.top)==(5.25,.75,.75),"shop build-up")
check(len(plan.members)==64 and len(plan.legs)==26,"platform layout counts")
check(len({r["id"] for r in plan.members+plan.legs})==90,"duplicate location key")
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
for p in plan.members:
    check(abs(signed_area(p["poly"]))>0 and p["length"]<=p["blank"]+.001<=96.001,p["id"]+" blank")
    for x,d in p["poly"]:
        check(abs(x)<=84.001 and 0<=d<=plan.on(curve,x)+.001,p["id"]+" outside trace")
for a,b in combinations(plan.members,2):
    check(intersect(a["poly"],b["poly"])<.001,"platform overlap "+a["id"]+" / "+b["id"])
for j in plan.legs:
    x,d,w,l=j["x"],j["d"],j["w"]/2,j["l"]/2
    rect=[(x-w,d-l),(x+w,d-l),(x+w,d+l),(x-w,d+l)]
    check(any(intersect(p["poly"],rect)>.01 for p in plan.members),j["id"]+" misses framing")
print("Checked 64 profile outlines and 26 trial positions. Overlap in plan does not verify bearing capacity.")
geo=read("layout.json")
check(len(geo["pages"])==4 and len(geo["arcs"])==12 and len(geo["angles"])==19,"layout keys")
check(geo["angles"]==read("flatangles.json"),"stale angles")
check(max(a["max_error"] for a in geo["arcs"])<.041,"arc fit to trace")
html = (out/"Liars-Set-Walkthrough.html").read_text(encoding="utf8")
for source in ("skins.json","deck.json","platform.json","layout.json"):
    check((work/source).read_text(encoding="utf8") in html, "outdated viewer data for "+source)
check((out/"Liars-Carpentry-Study.pdf").read_bytes().startswith(b"%PDF-"), "study PDF")
video=out/"Liars-Guided-Walk.mp4"
if video.exists():
    with video.open("rb") as movie:
        check(movie.read(12)[4:8]==b"ftyp","movie container")
else:
    print("Optional local MP4 absent. Full rebuild generates it.")
print("Viewer data and output headers checked. Geometry and counts only. No structural validation.")

