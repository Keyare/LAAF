# Editing the set without retracing the plans

Read [PROJECT.md](PROJECT.md) for the shop decisions, source hierarchy and open questions. Start with the editable files below. Reopen an original PDF only for a disputed dimension, a new detail or a revised sheet. Ordinary rebuilds use saved geometry.

## Where to make a change

Paths in this table are relative to the repository root. The scripts have several independent copies of dimensions. Editing one diagram does not update all of them.

| Change | Main edit | Also check |
| --- | --- | --- |
| Wall sizes, locations and entrances | `work/model.tpl` → `catalogue`, `cutout`, pillarPlan, `alcove` | `walls.py`, `skinlayout.py`, arch and niche outlines in `skinpdf.py`, frame counts, study notes |
| Surface outline | `work/deck.json` | `dispo.py` definitions `mod` and `parts`, curve stations, labels and nests. Check `profile`, `partition`, `depth`, `floorAt` and plan drawing in the model. |
| Deck rise or build-up | `model.tpl` → `rise`, `shell`, `rims`, `fascia`, `partition`, `aZone`, `seatCheck` | Several literal heights use 9, 8.25, 5.625 or 3. Check the casket, camera height, clearance, section in `final.py`, offcuts in `skinpages.py`, `dispo.py` and video captions. |
| Hidden entry and casket | `model.tpl` → `alcove`, `coffin`, `casket`, `aZone`, `marker`, `map` | Update both the dressed and cutaway objects. Check W03, A02, seat defaults, `test.cjs` seat capture and `movie.cjs`. |
| Skin blanks or kerf | `work/skinlayout.py` → `define`, `K`, `row`, `add` | `skinpdf.py` and `skinpages.py` for cut order, offcuts, dimensions, letter IDs and totals. Update the model and cover quantities. |
| 1×4 frames | `model.tpl` → `sketch` and calls for each rectangular section | `final.py` stock lengths, kerf, F01–07 drawings and schedules, count checks, text and cover |
| Colour, furniture, room views | `model.tpl` lighting, materials, prop builders, `views`, `tourList` | PDF stills use `test.cjs`. The MP4 uses a separate scene list in `movie.cjs`. |
| Occupancy or prop weight | `final.py`, `dispo.py`, `model.tpl`, `movie.cjs` and project notes | Revisit the load cases with the technical team. These scripts do not calculate structural capacity. |

## Coordinate systems

- **World in the model.** Inches. The origin is the stage lip at centreline. X is positive to house right (stage left), Y is height above the stage, and Z increases downstage. The upstage wall face uses `US = -232.187` by scale. The centreline nose is therefore about 117.84 in. upstage by the model versus 117¾ in. labelled on sheet 3. Preserve the written reference when setting out.
- **Curve.** `deck.json` contains 63 ordered pairs `[X,D]`. D is depth downstage from the W8 face. Use `Z = US + D`. The straight rear corners `[-84,0]` and `[84,0]` are added by the scripts. The front is traced, so never replace it silently with a semicircle. For the original sheet 3 only, the saved PDF line endpoints in `dl.json` are in points measured from the upper left. Subtract 1308.3569532 from PDF X and 285.4584936 from downward PDF Y, then divide each result by 3 to get X and D. All 63 saved points match this transform to within 0.000007 in. That describes numerical rounding only.
- **Walls.** In `catalogue` a row is `[id,width,height,worldX,worldZ,yaw,doorOffset,name]`. Yaw is radians. Local X runs from the viewer’s left across the wall when facing its finished side. The 32 in. arch starts at the door offset. Top-view location keys and trim are partly schematic.
- **Skins.** In `skins.json`, each record gives the wall, blank ID, lower-left installed `x,y`, installed width and height `w,h`, and source sheet number. W7AT means wall 7, strip A, upper blank above the 96 in. seam. Arch heads start at 72¼ in. before shaping. W8 centre blanks start at 93 in. Only the Python `sheets` tuples carry the actual cutting coordinates and rotation. W13CT turns 90° on sheet 27. M1–M4 in the skin records mean entrance masks. M1–M2 on the deck pages mean centre modules.
- **Pillars.** Use `pillarPlan` in `model.tpl` for position and handedness. Skin coordinates are unfolded. The face field selects front, side or back. W4/12 turn at two edges, with the setback parallel to the front. Check S04 and F03 before changing face widths.
- **Frame estimate.** `sticks.json` rows are `[wall,kind,length,x0,y0,x1,y1]`. The last four values bound a rectangle on that wall in local inches. A pillar frame key ends in F (front) or S (side or setback). Frame keys and skin IDs are separate. Pack 1½ in. strips separately from full boards, using two rips per board and a ⅛ in. crosscut kerf. Check the 24 in. grid in `sketch` and `Verify.py`. The 96 in. double rail replaces one row of toggles. Red curves need additional backing.

## Study 03 additions

Edit `platformlayout.py` for the 64 frame profiles and 26 provisional 2×4 bearing points. Dimensions are in stage inches. A fitted blank uses the projected stock extent plus one inch, rounded up to a quarter. The centreline lengths are geometric. Changes affect `platform.py`, `recovery.py`, the model and A01. The leg markers have no approved cut length. P08 checks the three drops with kerf against the traced edge.

Edit `layout.py` for the G sheets and `flatangles.json` for the measured axes. Source samples come from sheets 3 and 4. The JSON output contains the same SVG diagrams seen under Layout. Match any revised opening to `walls.py`, `model.tpl`, `skinpdf.py` and `final.py`. The derived frame and layout JSON files are generated by Study or Full before the viewer is built.

## How a rebuild works

Use the repository rebuild command in the root instructions. This dependency list helps diagnose changes. Run individual commands from the repository root, especially `work/walls.py`, which writes relative to the working directory.

1. `skinlayout.py` writes `skins.json`. `skinpages.py` imports `skinpdf.py` and `skinlayout.py` to write the full `skins.pdf`. `skinopt.py` is an earlier experimental search with different W8 pieces. Keep it out of the regular build.
2. `dispo.py` reads `deck.json` to produce `deck.pdf`. `walls.py` draws `walls.pdf` from its own dimension definitions.
3. `build.cjs` embeds Three.js, the template, the saved geometry and layout JSON files and the available fallback image in the standalone HTML. `test.cjs` opens that file in Edge, captures the new stills and exports `sticks.json`. Rebuild the HTML again after capture to update its fallback poster.
4. `final.py` uses drawing helpers from the beginning of `dispo.py` and creates `intro.pdf` from the stills and stick list. It joins those pages with the report sections in the 30-page study. Keep the `def head(` boundary in `dispo.py` synchronized with the helper extraction in `final.py`.
5. `movie.cjs` renders the browser model and encodes the guided walk. Changes to the model, cameras or captions require a video rebuild. An unchanged exported MP4 will otherwise continue to show the previous set.

## Check the change

- Keep an unchanged revision available. Record the affected source sheet, the shop decision, units and status before editing the corresponding definitions.
- Check the baseline of **15 walls plus four masks**, **85 blanks on 30 sheets**, **522 frame parts on 121 boards**, **120.504 sq ft** for each deck layout and **30 PDF pages**. A design change can legitimately change these figures. Reconcile it before updating the expected values or printed captions. Keep Python assertions enabled.
- The nesting checks cover sheet fit, kerf, overlaps and intended opening areas. Deck area checks compare partitions with the traced outline. They do not establish strength, bearing or clearance. Inspect the sharp curved tips and all support-sensitive joints separately.
- Inspect the final PDF at print size. Compare the three-dimensional model, drawings and captions. Check a doorway from both sides, walk the camera, inspect the seat and access views, and sample the exported video. Archive the revised editable inputs and regenerated outputs together.
