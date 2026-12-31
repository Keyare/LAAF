# Editing Study 05

Consult [the shop record](PROJECT.md) for source dimensions and decisions. Keep the original sheets intact and edit the files under `work/`. Recheck related diagrams and viewer text after each change.

## Sources and dependencies

| Edit | Main source | Cross-check |
| --- | --- | --- |
| Stage, openings and wall sizes | `model.tpl` definitions `catalogue`, `cutout`, `pillarPlan` and `alcove` | `walls.py`, `skinlayout.py`, `skinpdf.py`, `final.py` and `flatangles.json` |
| W8 recess and niche boxes | `recess.py` via `platformlayout.py` | `alcoves.py` for W05–06, `recessParts` in `model.tpl`, B02, F02, rear access and lighting |
| Surface outline and panel cuts | `deck.json` and `dispo.py` | Trace, seams, area, stock, viewer floor and all platform geometry |
| Three tangent arcs | `curve3.py` | `dispo.py` for P01–03 and `layout.py` for G01–02. Keep the original trace until template approval. |
| Arch, niche and flat angles | `layout.py` and `flatangles.json` | G03–04, `model.tpl`, `skinpdf.py` and `walls.py` |
| Platform rise, members and legs | `platformlayout.py` | `platform.py`, `recovery.py`, `model.tpl`, `dispo.py`, `final.py`, fascia, camera height and access |
| Perimeter wrap, arch liners and grain | `bends.py`, `archbacks.py` and `bendstock.py` | B01–03, `platformlayout.py`, G01–03, F02, W05–06 and sheet 35 in `recess.py` |
| Casket, occupancy and sightlines | `model.tpl` definitions `coffin`, `aZone`, `seatCheck` and `map` | Both dressed and cutaway views, A01–02, W03, `test.cjs` and venue review |
| Skin blanks and kerf | `skinlayout.py` | `skinpdf.py` and `skinpages.py` for IDs, offcuts, orientation and S01–04 |
| Flat framing | `model.tpl` function `sketch` | `final.py`, F01–07, stock packing and `Verify.py` |
| Colour, props or tour | `model.tpl` lighting, builders, `views` and `tourList` | Browser views and stills captured by `test.cjs` |

## Coordinate systems

- **World in the model.** Inches. The origin is the stage lip at centreline. X is positive to house right (stage left), Y is height above the stage, and Z increases downstage. The upstage wall face uses `US = -232.187` by scale. The centreline nose is therefore about 117.84 in. upstage by the model versus 117¾ in. labelled on sheet 3. Preserve the written reference when setting out.
- **Curve.** `deck.json` contains 63 ordered pairs `[X,D]`. D is depth downstage from the W8 face. Use `Z = US + D`. The straight rear corners `[-84,0]` and `[84,0]` are added by the scripts. For the original sheet 3 only, the saved PDF line endpoints in `dl.json` are in points measured from the upper left. Subtract 1308.3569532 from PDF X and 285.4584936 from downward PDF Y, then divide each result by 3 to get X and D. All 63 saved points match this transform to within 0.000007 in. This precision reflects coordinate rounding only.
- **Walls.** In `catalogue` a row is `[id,width,height,worldX,worldZ,yaw,doorOffset,name]`. Yaw is radians. Local X runs from the viewer’s left across the wall when facing its finished side. The 32 in. arch starts at the door offset. Top-view location keys and trim are partly schematic.
- **Skins.** In `skins.json`, each record gives the wall, blank ID, lower-left installed `x,y`, installed width and height `w,h`, and source sheet number. W7AT means wall 7, strip A, upper blank above the 96 in. seam. Arch heads start at 72¼ in. before shaping. W8 centre blanks start at 93 in. Only the Python `sheets` tuples carry the actual cutting coordinates and rotation. W13CT turns 90° on sheet 27. M1–M4 in the skin records mean entrance masks. M1–M2 on the deck pages mean centre modules.
- **Pillars.** Use `pillarPlan` in `model.tpl` for position and handedness. Skin coordinates are unfolded. The face field selects front, side or back. W4/12 turn at two edges, with the setback parallel to the front. Check S04 and F03 before changing face widths.
- **Frame estimate.** `sticks.json` rows are `[wall,kind,length,x0,y0,x1,y1]`. The last four values bound a rectangle on that wall in local inches. A pillar frame key ends in F (front) or S (side or setback). Frame keys and skin IDs are separate. Pack 1½ in. strips separately from full boards, using two rips per board and a ⅛ in. crosscut kerf. Check the 24 in. grid in `sketch` and `Verify.py`. The 96 in. double rail replaces one row of toggles. Check the B02 formers and header elevations at all six curved openings.

## W8 recesses

Edit `recess.py` for the central bay F and side niches N1 and N2. The latter names also identify nose modules on the platform sheets. Each recess box uses `[x, y, d, width, height, depth]` from W8’s left edge and stage level. Here **d increases upstage** from the finished face. Use `Z = US − d` for the near face. In the skin list, `blank`, `sheet`, `sx` and `sy` describe cutting stock.

Sheet 6 gives an 8½ in. gap between the front frame and rear skin. Two 3½ in. frames and two ⅛ in. skins bring total depth to 15¾ in. Check both rear sill rails, six short supports, clear light wells and the return notches at the arch liners. Fit skins in the shop. Hold the proposed rear 36 × 36 in. opening for an access mock-up.

`platformlayout.py` embeds the recess frames and skins under `recess` in `platform.json`. Keep these quantities separate from the flat schedules in `sticks.json` and `skins.json`. Compare **W8 alcoves** under **Frames** and **Skins** with W05–06 after B03.

## Platform and curved skins

`curve3.py` uses two 37 in. side radii and solves the centre radius by tangency. Compare the full trace segments, including their interiors, to the arcs. The current maximum normal discrepancy rounds up to 0.684 in. Keep the traced model outline and stock basis until the template is approved.

Use `platformlayout.py` to regenerate the 64 profiles and 40 proposed leg positions in `platform.json`. The 26 cross-ribs are nominal 2×4s measuring 1½ × 3½ in. on edge. The 38 plywood rims, rails and chords are ¾ × 5¼ in. A 9 in. trial rise puts the deck underside at 8¼ in., the rib bottoms at 4¾ in. and the plywood bottoms at 3 in.

Use the rotated footprints and heights of E01–25. Each spans the full height from floor to deck underside. Set the plywood frame back to meet the 1½ in. depth of the leg where possible. Keep the 3½ in. face against the wrap. J01–15 show interior support positions under the frame. Maintain this distinction in A01, P04–08 and B01. No leg cut length is approved.

Measure `s` along the saved nose trace from the left end of the curve. The left straight return has negative values and the right return begins at `s = L`. The long fascia runs meet at E07, E13 and E19, respectively 28 in. along the curve, at the nose centre and 28 in. from the far end. Move the corresponding leg faces with any seam changes. Verify each footprint against the curved top, inset frame and adjacent legs before updating the stock layout.

For a fitted blank, add one inch to its projected extent and round up to the next quarter inch. Preserve the separate centreline length. Reconcile the plywood schedule on P07 and 2×4 rib schedule on P08 after any change to thickness, profile, material or kerf.

Coordinate the full-height perimeter legs and bent wrap (B01), doorway and niche spandrel formers (B02) and bend stock (B03). Leave the rough crowns at 84¼ and 85 in. respectively. The header undersides are 86¼ and 87 in. to allow a 2 in. band above each crown. A ⅛ in. liner reduces finished clearance. Check the finished template, the model framing and the stock counts together.

### Grain and sheet layout

Keep the four long fascia lengths along the 96 in. direction of sheet 31. Dry-test the bend at the shoulders. The six tight liners run across the 48 in. direction on sheet 35. Check actual face grain before cutting. Preserve the 47¾ in. transverse orientation of the four W8 return blanks on that sheet to leave a 48 × 47½ in. field for the short-grain liners. Cross-check B03 and W06 whenever the kerf or either group of parts changes.

## Rebuild and verify

Use the [PowerShell targets](../README.md#rebuild-on-windows) from the repository root. **Quick** refreshes the HTML using existing generated data. After geometry or print edits use **Study**. **Full** aliases Study. Keep the deliverables to HTML and PDF. Never generate a video.

1. Regenerate `skins.json`, `platform.json` and `layout.json` before building the viewer. The earlier `skinopt.py` experiment uses different W8 pieces and stays out of this build.
2. `build.cjs` embeds Three.js, the template, data and poster. `test.cjs` opens the HTML in Edge, captures stills and writes `sticks.json`. A second build refreshes the poster.
3. The drawing scripts produce the sections. `final.py` uses the helpers before `def head(` in `dispo.py` and assembles the 35-page PDF.
4. Run `python Verify.py` with assertions enabled. Expect 15 walls, four masks and 120.504 sq ft in either deck layout. Reconcile 85 flat blanks on sheets 1–30, four fascia strips on sheet 31 and 13 W8 blanks on sheets 32–35. Count the six short-grain liners on sheet 35 separately. The 522 main frame pieces and 78 recess pieces use 121 and 13 boards respectively, or 134 twelve-foot 1×4s in total.
5. Inspect the PDF at print size and compare it with **Frames** → **Wrap detail**, **Platform** → **Framing** and **Legs**, and **Layout**. Check entrances, the seat view and the actor route. Geometry checks cannot establish capacity, bearing or safe passage.
