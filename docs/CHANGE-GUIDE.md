# Editing Study 08

Consult [the shop record](PROJECT.md) for source dimensions and decisions. Keep the original sheets intact and edit the files under `work/`. Recheck related diagrams and viewer text after each change.

## Sources and dependencies

| Edit | Main source | Cross-check |
| --- | --- | --- |
| Stage, openings and wall sizes | `model.tpl` definitions `catalogue`, `cutout`, `pillarPlan` and `alcove` | `walls.py`, `skinlayout.py`, `skinpdf.py`, `final.py` and `flatangles.json` |
| W8 recess and niche boxes | `recess.py` via `platformlayout.py` | `alcoves.py` for W05–07, `recessParts` in `model.tpl`, B02, F02, rear access and lighting |
| Surface outline and panel cuts | `deck.json` and `dispo.py` | Trace, seams, area, stock, viewer floor and all platform geometry |
| Three tangent arcs | `curve3.py` | `dispo.py` for P01–03 and `layout.py` for G01–02. Keep the original trace until template approval. |
| Arch, niche and flat angles | `layout.py` and `flatangles.json` | G03–04, `model.tpl`, `skinpdf.py` and `walls.py` |
| Platform rise, members and legs | `platformlayout.py` | `platform.py`, `recovery.py`, `model.tpl`, `dispo.py`, `final.py`, fascia, camera height and access |
| Perimeter wrap, arch liners and grain | `bends.py`, `archbacks.py` and `bendstock.py` | B01–03, `platformlayout.py`, G01–03, F02, W05–07 and sheet 35 in `recess.py` |
| Casket, occupancy and sightlines | `model.tpl` definitions `coffin`, `aZone`, `seatCheck` and `map` | Both dressed and cutaway views, A01–02, W03, `test.cjs` and venue review |
| Skin blanks and kerf | `skinlayout.py` | `skinpdf.py` and `skinpages.py` for IDs, offcuts, orientation and S01–04 |
| Flat framing | `model.tpl` function `sketch` | `final.py`, F01–07, stock packing and `Verify.py` |
| Colour, props or tour | `model.tpl` lighting, builders, `views` and `tourList` | Browser views and stills captured by `test.cjs` |

## Coordinate systems

- **World in the model.** Inches. The origin is the stage lip at centreline. X is positive to house right (stage left), Y is height above the stage, and Z increases downstage. The upstage wall face uses `US = -232.187` by scale. The centreline nose is therefore about 117.84 in. upstage by the model versus 117¾ in. labelled on sheet 3. Preserve the written reference when setting out.
- **Curve.** `deck.json` contains 63 ordered pairs `[X,D]`. D is depth downstage from the W8 face. Use `Z = US + D`. The straight rear corners `[-84,0]` and `[84,0]` are added by the scripts. For the original sheet 3 only, the saved PDF line endpoints in `dl.json` are in points measured from the upper left. Subtract 1308.3569532 from PDF X and 285.4584936 from downward PDF Y, then divide each result by 3 to get X and D. All 63 saved points match this transform to within 0.000007 in. This precision reflects coordinate rounding only.
- **Walls.** In `catalogue` a row is `[id,width,height,worldX,worldZ,yaw,doorOffset,name]`. Yaw is radians. Local X runs from the viewer’s left across the wall when facing its finished side. The 32 in. arch starts at the door offset. Top-view location keys and trim are partly schematic.
- **Skins.** In `skins.json`, each record gives the wall, blank ID, lower-left installed `x,y`, installed width and height `w,h`, and source sheet number. W7AT means wall 7, strip A, upper blank above the 96 in. seam. Arch heads start at 72¼ in. before shaping. W8 centre blanks start at 93 in. Only the Python `sheets` tuples carry the actual cutting coordinates and rotation. W13CT stays upright on sheet 25. W8CT2 is the fourth upper left blank. Keep the two 8 × 21 patches on sheets 26 and 27. M1–M4 in the skin records mean entrance masks. M1–M2 on the deck pages mean centre modules.
- **Pillars.** Use `pillarPlan` in `model.tpl` for position and handedness. Skin coordinates are unfolded. The face field selects front, side or back. W4/12 turn at two edges, with the setback parallel to the front. Compare the F03 top views and S04 with **Pillars** → **Above** and **Separate**. Keep the 5½ in. setback skin independent of the 9¼ and 9½ in. rear frame widths. If W12 changes, update the width and overlap in the viewer, W04, F03 and Verify.py. Preserve the sheet 7 vs 8 hold until confirmed.
- **Frame estimate.** `sticks.json` rows are `[wall,kind,length,x0,y0,x1,y1]`. The last four values bound a rectangle on that wall in local inches. A pillar frame key ends in F (front) or S (side or setback). Frame keys and skin IDs are separate. Keep three stock groups. `stock08.py` checks the A and C cutting patterns against the frame lengths. Revise the patterns when the lengths change. B uses first fit in `final.py`. Check the 24 in. grid in `sketch` and `Verify.py`. The 96 in. double rail replaces one row of toggles. Check the B02 formers and header elevations at all six curved openings.

## Model and viewer checks

The top buttons keep the camera position, direction and zoom when changing layers, including the plan and walking views. Use **Reset** to fit a layer or choose a named view. **Pillars** shows the six frames in place. Pick a number for a close-up. **Dressed** uses the actual open-backed frames behind the painted skin. The top buttons call `showMode` with the camera held. Explicit views still use `go`. The Edge tests compare camera transforms in orbit, plan and walk on desktop and phone, then test W8 from both directions.

W4F and W12F use ¾ × 2 in. stock. Each meets its 1½ in. setback frame directly at 2⅛ in. behind the finished face. The 5½ in. width describes the exposed skin. W4 uses a 9¼ in. setback and W12 shows 9½ in. for review. Hold W12 cuts until sheets 7 and 8 are reconciled.

Stock A uses 99 full-width 1×4s. Stock B uses 12 boards ripped into 24 strips at 1½ in. Stock C uses four boards ripped to 2 in. and the 93 in. W8 offcut from W06. Cut four 7⅞ in. rails and two 6⅜ in. toggles from that offcut. The rest of the 1×4 allowance is 13 boards for the W8 recesses. Check end trim, kerf and usable length before cutting. Some A patterns leave only ⅛ in.

The W8 centre head has continuous 60 in. skins between 93 and 153 in. Only the wings have a 96 in. joint. Over the centre opening keep the 120 in. row. The four upright spacings are 23¾, 24, 24 and 23¾ in. on centre. W8D, W8E and W8F are 24⅛, 48 and 24⅛ in. wide. See S01, S03 and F02.

## W8 recesses

Edit `recess.py` for the central bay F and side niches N1 and N2. The latter names also identify nose modules on the platform sheets. Each recess box uses `[x, y, d, width, height, depth]` from W8’s left edge and stage level. Here **d increases upstage** from the finished face. Use `Z = US − d` for the near face. In the skin list, `blank`, `sheet`, `sx` and `sy` describe cutting stock.

Sheet 6 gives an 8½ in. gap between the front frame and rear skin. Two 3½ in. frames and two ⅛ in. skins bring total depth to 15¾ in. Check both rear sill rails, six short supports, clear light wells and the return notches at the arch liners. Fit skins in the shop. Hold the proposed rear 36 × 36 in. opening for an access mock-up.

`platformlayout.py` embeds the recess frames and skins under `recess` in `platform.json`. Keep these quantities separate from the flat schedules in `sticks.json` and `skins.json`. Compare **W8 alcoves** under **Frames** and **Skins** with W05–07 after B03. The rear skin runs from d = 12⅛ to 12¼ in., touching the front of the rear frame. Keep the inside returns against it. The audience and **Access** views include these skins. Use **Bare frames** to inspect the structure. The Edge test checks which surface is visible along sample rays and checks the component counts for all six pillar pairs.

## Platform and curved skins

`curve3.py` uses two 37 in. side radii and solves the centre radius by tangency. Compare the full trace segments, including their interiors, to the arcs. The current maximum normal discrepancy rounds up to 0.684 in. Keep the traced model outline and stock basis until the template is approved.

Option B has two 4 × 8 ft risers and two 36 in. wings. Ten 2×4 ribs stand on edge at 24 in. centres inside straight sections only. The 20 standard ¾ × 5¼ in. plywood parts include one diagonal across each shoulder. No rim or ribs follow the curved nose. CL-01 stands 8¼ in. tall under the nose seam from the straight rail to E07. Its ¾ in. width leaves ⅜ in. nominal bearing under each panel when centred. Check both edges and fixings with the structural reviewer.

E01–13 at the edge and D01–04 inside the curved sections reach the underside of the deck. Attach to the frame wherever possible. J01–19 mark trial positions below the straight frame. A 9 in. trial rise puts the deck underside at 8¼ in., the rib bottoms at 4¾ in. and the standard plywood bottoms at 3 in. All locations and connections are pending structural review.

Measure the station along the trace from the left end of the curve. The joints occur at 0, 36, L/2, L−36 and L in. The ⅛ in. skin follows the curved plywood edge and the narrow 1½ in. post faces. The wrap is air-stapled. No structural capacity is assigned to the skin. F1 through F6 use rough lengths of 65, 38, 73, 73, 38 and 65 in. on sheet 31. Place F2 and F5 across the grain on the shoulders. Keep the straight returns and nose runs along the grain. Joints land at E01, E03, E07, E11 and E13. Dry-test both bends.

For a fitted blank, add one inch to its projected extent and round up to the next quarter inch. Preserve the separate centreline length. Reconcile the plywood schedule on P07 and 2×4 rib schedule on P08 after any change to thickness, profile, material or kerf.

Coordinate the full-height perimeter legs and bent wrap (B01), doorway and niche spandrel formers (B02) and bend stock (B03). Leave the rough crowns at 84¼ and 85 in. respectively. The header undersides are 86¼ and 87 in. to allow a 2 in. band above each crown. A ⅛ in. liner reduces finished clearance. Check the finished template, the model framing and the stock counts together.

### Grain and sheet layout

Keep four long-grain runs and two cross-grain shoulder runs on sheet 31. The six tight liners run across the 48 in. direction on sheet 35 in the drop from the W8 returns. Compare B03 and W06 before changing either layout.

## Rebuild and verify

Use the [PowerShell targets](../README.md#rebuild-on-windows) from the repository root. **Quick** refreshes the HTML using existing generated data. After geometry or print edits use **Study**. **Full** aliases Study. Keep the deliverables to HTML and PDF. Never generate a video.

1. Regenerate `skins.json`, `platform.json` and `layout.json` before building the viewer. The earlier `skinopt.py` experiment uses different W8 pieces and stays out of this build.
2. `build.cjs` embeds Three.js, the template, data and poster. `test.cjs` opens the HTML in Edge, captures stills and writes `sticks.json`. A second build refreshes the poster.
3. The drawing scripts produce the sections. `final.py` uses the helpers before `def head(` in `dispo.py` and assembles the 36-page PDF.
4. Run `python Verify.py` with assertions enabled. Check 467 main frame pieces and 71 W8 pieces on 115 plus 13 boards. Verify 86 flat blanks on sheets 1–30 and 13 W8 blanks on sheets 32–35. Keep 24 in. centres across the field. Only omit a support close to a panel edge if the gap to that edge remains at most 36 in. Keep all seam, sill and opening backing. On 132 in. flats omit the 120 row. On 153 in. flats keep 120 and omit 144. On 96 in. masks retain 24, 48 and 72. The W8 rear panel above the 36 in. access opening and the niche backs and returns above 38¾ in. sills go directly to 72.
5. Inspect the PDF at print size and compare it with **Frames** → **Wrap detail**, **Platform** → **Framing** and **Legs**, and **Layout**. Check entrances, the seat view and the actor route. Geometry checks cannot establish capacity, bearing or safe passage.
