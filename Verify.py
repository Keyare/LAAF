"""Check LAAF study 01 without a browser, external packages, or PDF analysis."""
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
check(len(skin)==57 and len(design.sheets)==28 and len(design.walls)==13, "skin takeoff")
curve = read("deck.json")
check(len(curve)==63 and all(a[0]<b[0] for a,b in zip(curve,curve[1:])), "ordered trace")
shape = [[-84,0]] + curve + [[84,0]]
area = sum((u-x)*(y+v)/2 for (x,y),(u,v) in zip(shape,shape[1:]))/144
check(abs(area-120.50432523)<0.00001, "platform area")
pieces = read("sticks.json")
bins = []
for wall,kind,length,x,y,u,v in sorted(pieces,key=lambda a:-a[2]):
    check(length==max(u-x,v-y) and length>0, "frame rectangle "+wall)
    for i,used in enumerate(bins):
        if used+length+.125<=144:
            bins[i]+=length+.125
            break
    else:
        bins.append(length+.125)
check(len(pieces)==182 and len(bins)==86 and max(bins)<=144, "frame takeoff")
print(f"{area:.3f} square feet, {len(skin)} blanks on {len(design.sheets)} skins, {len(pieces)} parts on {len(bins)} boards.")
html = (out/"Liars-Set-Walkthrough.html").read_text(encoding="utf8")
for source in ("skins.json","deck.json"):
    check((work/source).read_text(encoding="utf8") in html, "outdated viewer data for "+source)
check((out/"Liars-Carpentry-Study.pdf").read_bytes().startswith(b"%PDF-"), "study PDF")
with (out/"Liars-Guided-Walk.mp4").open('rb') as movie:
    check(movie.read(12)[4:8]==b"ftyp","movie container")
print("Viewer data and output headers checked. Geometry and counts only. No structural validation.")

