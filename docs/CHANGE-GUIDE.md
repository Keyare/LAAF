# Editing Study 10

Consult [the shop record](PROJECT.md) for source dimensions and decisions. Keep the original sheets intact and edit the files under `work/`. Recheck related diagrams and viewer text after each change.

## Sources and dependencies

| Edit | Main source | Cross-check |
| --- | --- | --- |
| Stage, openings and wall sizes | `model.tpl` definitions `catalogue`, `cutout`, `pillarPlan` and `alcove` | `walls.py`, `skinlayout.py`, `skinpdf.py`, `final.py` and `flatangles.json` |
| Angled wall fit and square pillar returns | `model.tpl` fitRun, `pillarpage.py` and `walls.py` | W09, S01–04, `skinpdf.py`, `skinpages.py`, F01 and B03 |
| W8 recesses, shelves and H01 | `recess.py` via `platformlayout.py` | `alcoves.py` for W05–08, `recessParts` in `model.tpl`, B02, F02, rear access and lighting |
| W8 decorative columns and stepped mantel | `surround.py` and `surroundpage.py` | W10–11, skin sheet N (the 36th sheet), column cutouts from sheets 5 and 6, and **W8 alcoves** |
| Pillar contacts and covered skin edges | `contacts.py` and `model.tpl` | W12, F03, S04, **Both walls** and **Fit skins** |
| W8 unit rails | `joinpage.py` and `model.tpl` | W08, F02 and the separate top rails in `sticks.json` |
| Part inspection | `inspect.js` and `model.tpl` | Hold **I** over boards, skins and supports. Verify that closing the inspection preserves the current view. |
| Surface outline and panel cuts | `deck.json` and `dispo.py` | Trace, seams, area, stock, viewer floor and all platform geometry |
| Three tangent arcs | `curve3.py` | `dispo.py` for P01–03 and `layout.py` for G01–02. Keep the original trace until template approval. |
| Arch, niche and flat angles | `layout.py` and `flatangles.json` | G03–04, `model.tpl`, `skinpdf.py` and `walls.py` |
| Platform rise, members and legs | `platformlayout.py` | `platform.py`, `recovery.py`, `model.tpl`, `dispo.py`, `final.py`, fascia, camera height and access |
| Perimeter wrap, arch liners and grain | `bends.py`, `archbacks.py` and `bendstock.py` | B01–03, `platformlayout.py`, G01–03, F02, W05–08 and sheet 35 in `recess.py` |
| Casket, occupancy and sightlines | `model.tpl` definitions `coffin`, `aZone`, `seatCheck` and `map` | Both dressed and cutaway views, A01–02, W03, `test.cjs` and venue review |
| Skin blanks and kerf | `skinlayout.py` | `skinpdf.py` and `skinpages.py` for IDs, offcuts, orientation and S01–04 |
| Flat framing | `model.tpl` function `sketch` | `final.py`, F01–07, stock packing and `Verify.py` |
| Colour, props or tour | `model.tpl` lighting, builders, `views` and `tourList` | Browser views and stills captured by `test.cjs` |

## Coordinate systems

- **World in the model.** Inches. The origin is the stage lip at centreline. X is positive to house right (stage left), Y is height above the stage, and Z increases downstage. The upstage wall face uses `US = -232.187` by scale. The centreline nose is therefore about 117.84 in. upstage by the model versus 117¾ in. labelled on sheet 3. Preserve the written reference when setting out.
- **Curve.** `deck.json` contains 63 ordered pairs `[X,D]`. D is depth downstage from the W8 face. Use `Z = US + D`. The straight rear corners `[-84,0]` and `[84,0]` are added by the scripts. For the original sheet 3 only, the saved PDF line endpoints in `dl.json` are in points measured from the upper left. Subtract 1308.3569532 from PDF X and 285.4584936 from downward PDF Y, then divide each result by 3 to get X and D. All 63 saved points match this transform to within 0.000007 in. This precision reflects coordinate rounding only.
- **Walls.** In `catalogue` a row is `[id,width,height,worldX,worldZ,yaw,doorOffset,name]`. Yaw is radians. Local X runs from the viewer’s left across the wall when facing its finished side. The 32 in. arch starts at the door offset. Top-view location keys and trim are partly schematic.
- **Skins.** In `skins.json`, each record gives the wall, blank ID, lower-left installed `x,y`, gross blank width and height `w,h`, and source sheet number. W7AT means wall 7, strip A, upper blank above the 96 in. seam. Arch heads start at 72¼ in. before shaping. W8 centre blanks start at 93 in. Only the Python `sheets` tuples carry the actual cutting coordinates and rotation. W13CT stays upright on sheet 25. W8CT2 is the fourth upper left blank. Keep the two 8 × 21 patches on sheets 26 and 27. M1–M4 in the skin records mean entrance masks. M1–M2 on the deck pages mean centre modules.
- **Pillars.** Use `pillarPlan` in `model.tpl` for position and handedness. Skin coordinates are unfolded. The face field selects front, side or back. W4/12 turn at two edges, with the setback parallel to the front. Compare the F03 top views and S04 with **Pillars** → **Above** and **Separate**. Keep the 5½ in. setback skin independent of the 9¼ and 9½ in. rear frame widths. If W12 changes, update the width and overlap in the viewer, W04, F03 and Verify.py. Preserve the sheet 7 vs 8 hold until confirmed.
- **Frame estimate.** `sticks.json` rows are `[wall,kind,length,x0,y0,x1,y1]`. The last four values bound a rectangle on that wall in local inches. A pillar frame key ends in F (front) or S (side or setback). Frame keys and skin IDs are separate. Keep three stock groups. `stock08.py` checks the A and C cutting patterns against the frame lengths. Revise the patterns when the lengths change. B uses first fit in `final.py`. Check the 24 in. grid in `sketch` and `Verify.py`. The 96 in. double rail replaces one row of toggles. Check the B02 formers and header elevations at all six curved openings.

## Model and viewer checks

**Inspect a part.** Hold **I** and point to an individual board, skin or support in the walkthrough. Release **I** or press **Escape** to close the inspection and keep your viewpoint. Test both ways of closing it while looking at a wall and the platform. Check that position, direction and zoom stay fixed.

The top buttons keep the camera position, direction and zoom when changing layers, including the plan and walking views. Use **Reset** to fit a layer or choose a named view. **Pillars** shows the six frames in place. Pick a number for a close-up. **Dressed** uses the actual open-backed frames behind the painted skin. The top buttons call `showMode` with the camera held. Explicit views still use `go`. The Edge tests compare camera transforms in orbit, plan and walk on desktop and phone, then test W8 from both directions.

W4F and W12F use ¾ × 2 in. stock. Each meets its 1½ in. setback frame directly at 2⅛ in. behind the finished face. The 5½ in. width describes the exposed skin. W4 uses a 9¼ in. setback and W12 shows 9½ in. for review. Hold cuts on pillar W12 until source sheets 7 and 8 are reconciled.

Stock A uses 99 full-width 1×4s. Stock B uses 12 boards ripped into 24 strips at 1½″. Stock C uses four boards ripped to 2″ plus the shelf offcut from W06. For C02 on F07, rip that 47¼″ offcut to 2″ and cut four 7⅞″ rails and two 6⅜″ toggles. With six ⅛″ kerfs they take 45″, leaving 2¼″. The seven recess boards are separate from the eight surround boards and six pillar connection boards. Check end trim, kerf and usable length before cutting. Some A patterns leave only ⅛″.

The W8 centre head has continuous 60 in. skins between 93 and 153 in. Only the wings have a 96 in. joint. Over the centre opening keep the 120 in. row. The four upright spacings are 23¾, 24, 24 and 23¾ in. on centre. W8D, W8E and W8F are 24⅛, 48 and 24⅛ in. wide. See S01, S03 and F02.

## W12 · Pillar connections

**Pillars → Both walls** shows a selected corner joined to both neighbouring flats before skinning. Choose **Fit skins** to check the cover. Start with the gross skin blanks and trim only where the pillar covers a flat. Drawing W12 shows timber contact at all six corners. It does not specify hardware or establish structural capacity.

Relative to Study 09, shift W2 and W14 each ½″ outward and ½″ upstage. Move W1 and W15 each ⅜″ outward. Keep W3 and W13 at their Study 09 positions. The inside edges of W6 and W10 now sit 123¾″ either side of centreline. The W5 and W11 trial width stays 64⅛″.

| Corner pair | Added timber on drawing W12 | Where it meets the adjoining wall |
| --- | --- | --- |
| W2 and W14 | Ten 1½″ infills | At the return ends beside the end stiles of W3 and W13 |
| W4 and W12 | Two 132″ cleats, ¾″ × 1½″, plus ten 2″ infills | Cleats behind W3 and W13. Infills between toggles back the triangular blocks at W5 and W11. |
| W6 and W10 | Four full-width 1×4 battens, 96″ and 57″ at each pillar | Against the end stiles of W7 and W9 |

The contact boxes in `contacts.py` start at minimum world X, bottom height and distance upstage from the stage lip. The wall-based W8 boxes use the finished W8 face as their depth reference. Keep the 26 contact pieces in `contacts.py` separate from the original pillar frames and the 16 triangular 2×4 blocks on W09. Verify the contact faces before fitting skins. Check the gross blanks in `skinlayout.py` and `skins.json` against the original stock schedule. Apply the local trim only to the fitted faces where another piece covers them.

## W09 · Angled wall fit

**Pillars → W10 → Wall joint** shows the inner end of W11. Choose **Joint 3D** or **Lift blocks** to inspect the square ends. Select W12 for the outer end. W5 mirrors these joints at W6 and W4. See W09. Template both flats against the actual bare pillars before any cuts. Allow for the ⅛″ skins at the exposed faces.

The elevations give 69¼″ for W5 and 69″ for W11. Both gross skin layouts allow 69¼″. The trial frame and fitted face are 64⅛″ on each wall. Keep the 48″ outer bay. The proposed inner bay at W6 or W10 is 16⅛″ for W5B, W11A and both tops, leaving 5⅛″ for fitting from each 21¼″ blank.

Keep the gross widths in `skinlayout.py` and `skins.json`. In the viewer, `fitRun` controls the trial span. In `skinpdf.py`, `fit_width` controls the dashed lines on the four inner skin blanks. Match it to `fitRun - 48`. S02 sheets 16 and 17 carry W5B and W11A. S03 sheets 26 and 27 carry W5BT and W11AT, rotated 90°. Keep both 48″ outer tops. W02 retains the actual elevations, so W11 differs from that drawing by 4⅞″ even though its gross skin allowance is 5⅛″.

Check W09 in `pillarpage.py`, W01–04 in `walls.py` and both handed assemblies in the viewer. Keep square pillar returns and square flat ends. Check four blocks per joint at centres 12″, 48″, 84″ and 114″ above stage. The 30° triangle has a 3⅝″ hypotenuse and legs of 1 13/16″ and approximately 3⅛″. Blocks are 1½″ thick. Recheck all 16 against the remainder of 2×4 board 09 after H01 on B03. Keep the earlier ⅛″ upstage shift of W3 and W13. Check their contact against W1 and W15.

## W8 recesses

Edit `recess.py` for the central bay F and side niches N1 and N2. The latter names also identify nose modules on the platform sheets. Each recess box uses `[x, y, d, width, height, depth]` from W8’s left edge and stage level. Here **d increases upstage** from the finished face. Use `Z = US − d` for the near face. In the skin list, `blank`, `sheet`, `sx` and `sy` describe cutting stock.

Sheet 6 gives an 8½″ gap between the front frame and rear skin. The finished assembly includes two ⅛″ skins, a 3½″ front frame and a 1½″ rear frame. The rear frame ends at 13¾″. Check the light wells, return notches and clear opening.

- **Bare frames.** W8 uses one shared upright at each of six rear corners. Keep the rear skin on the audience side of the frame, between 12⅛″ and 12¼″ behind the finished face. The inside returns lap the posts. Compare with **Backstage** and **Skins only**.
- **Pot shelf.** Use one full-width 1×4 for six 16″ planks flat under the returns. The front rail backs the first 3½″. Each shelf then uses widths of 3½″, 3½″ and 3⅛″. Preserve the 47¼″ offcut for C02. Check actual pot loads, connections and bracing without assigning structural capacity to the skins.
- **Door head.** H01 is a proposed 36″ 2×4 on edge for a top hinge. Its bottom is 36″ above stage level and its top is 39½″. Preserve the 36″ × 36″ rear opening for the access mock-up. In `recess.py`, H01 has `rip=None` so it stays outside both 1×4 groups. The 56 narrow pieces use 12 strips from six boards. The six planks use one more board.

**W08 · W8 top rails.** Each of the three units has its own top rail. From the audience’s left they measure 78½″, 96¼″ and 77¼″, for a total of 252″. The joints at 78½″ and 174¾″ are ordinary unit boundaries. Only a single continuous 1×4 longer than 12′ calls for a splice. W3, W7, W9 and W13 each use one continuous upper rail. Combining three short rails into one at each entrance removes eight pieces. The longest scheduled 1×4 parts are the 132″ cleats behind W4 and W12. All fit the 144″ stock. When editing the schedule, check the longest individual piece against 144″. Keep the combined length of adjoining units separate from that check.

`platformlayout.py` embeds frames, skins and liners under `recess` in `platform.json`. Keep these quantities separate from the flat schedules in `sticks.json` and `skins.json`. Compare **W8 alcoves** under **Frames** and **Skins** with W05–08 after B03. The audience and **Access** views include the linings. The Edge test checks which surface is visible along sample rays and counts the components for all six pillar pairs.

## W10–11 · W8 surround

**W8 alcoves → Surround** shows the bare frames of two decorative columns and two stepped mantel boxes. Choose **Finished surround** to see the skins. Drawings W10–11 cover these four assemblies on wall W8. Reserve the two 9¼″ × 84″ column cutouts from W8C and W8G on sheets 5 and 6 for the four 3½″ × 84″ column returns.

Keep the four `cutouts` in `surround.py` confined to the W8 face skin. Match the two columns and stepped boxes to the timber behind them. Check the 54 framing pieces against the eight additional boards. Reconcile the 20 skin blanks with sheet N (the 36th sheet) and the actual column cutouts from sheets 5 and 6. Compare `surroundpage.py` with both viewer states. Confirm that the recess frame, the light wells and the actor route remain clear.

## Platform and curved skins

`curve3.py` uses two 37″ shoulder radii and solves the nose radius by tangency. Keep the calculations at full precision. Use the inch mark and round to 1/16″ only when formatting dimensions. In P01–03 and G01–02, check that the dotted lines and arrows land at the actual measuring points.

For example, the right centre is 47″ right of centreline and 62 15/16″ toward the audience from W8. Mirror it for the left shoulder. The third centre is on centreline 6 7/16″ behind W8, or 102 7/16″ behind the 96″ nose seam. Its radius is 120 13/16″. Compare the full trace segments, including their interiors, with the arcs. The maximum normal difference rounds to 11/16″. Keep the traced model outline and stock basis until template approval.

Option B has two 4 × 8 ft risers and two 36 in. wings. Ten 2×4 ribs stand on edge at 24 in. centres inside straight sections only. The 20 standard ¾ × 5¼ in. plywood parts include one diagonal across each shoulder. No rim or ribs follow the curved nose. CL-01 stands 8¼ in. tall under the nose seam from the straight rail to E07. Its ¾ in. width leaves ⅜ in. nominal bearing under each panel when centred. Check both edges and fixings with the structural reviewer.

All **36 platform legs** are 8¼″ 2×4s from the stage floor to the underside of the ¾″ deck at a trial 9″ rise. Fit J01–19 inside the frame corners against both adjoining members. E01–13 follow the edge and D01–04 sit inside the curves. Attach the edge and inner posts to the frame wherever possible. The straight plywood frame bottoms are 3″ above the floor and the rib bottoms are 4¾″ above it. Confirm the rise, locations and connections before cutting.

Check `corner()` in `platformlayout.py` and each J record’s `corner` pair. The leg must meet both adjoining member faces without overlapping either member or a neighbouring post. Compare P06 with **Platform → Legs** and verify the cut recovery on P08. Eight 8 ft boards cover 10 ribs and 36 legs. Boards 04 and 05 yield three legs each from rib offcuts. Boards 06–08 supply the other 30 legs. Allow a separate ninth board for H01 and the 16 triangular blocks on W09.

Measure the station along the trace from the left end of the curve. The joints occur at 0, 36, L/2, L−36 and L in. The ⅛ in. skin follows the curved plywood edge and the narrow 1½ in. post faces. The wrap is air-stapled. No structural capacity is assigned to the skin. F1 through F6 use rough lengths of 65, 38, 73, 73, 38 and 65 in. on sheet 31. Place F2 and F5 across the grain on the shoulders. Keep the straight returns and nose runs along the grain. Joints land at E01, E03, E07, E11 and E13. Dry-test both bends.

For a fitted blank, add one inch to its projected extent and round up to the next quarter inch. Preserve the separate centreline length. Reconcile the plywood schedule on P07 and 2×4 rib schedule on P08 after any change to thickness, profile, material or kerf.

Coordinate the full-height perimeter legs and bent wrap (B01), doorway and niche spandrel formers (B02) and bend stock (B03). Leave the rough crowns at 84¼ and 85 in. respectively. The header undersides are 86¼ and 87 in. to allow a 2 in. band above each crown. A ⅛ in. liner reduces finished clearance. Check the finished template, the model framing and the stock counts together.

### Grain and sheet layout

Keep four long-grain runs and two cross-grain shoulder runs on sheet 31. The six tight liners run across the 48 in. direction on sheet 35 in the drop from the W8 returns. Compare B03 and W06 before changing either layout.

## Rebuild and verify

Use the [PowerShell targets](../README.md#rebuild-on-windows) from the repository root. **Quick** refreshes the HTML using existing generated data. After geometry or print edits use **Study**. **Full** aliases Study. Keep the deliverables to HTML and PDF. Never generate a video.

1. Regenerate `skins.json`, `platform.json` and `layout.json` before building the viewer. The earlier `skinopt.py` experiment uses different W8 pieces and stays out of this build.
2. `build.cjs` embeds Three.js, the template, data and poster. `test.cjs` opens the HTML in Edge, captures stills and writes `sticks.json`. A second build refreshes the poster.
3. The drawing scripts produce the sections. `final.py` uses the helpers before `def head(` in `dispo.py` and assembles the 41-page PDF.
4. Run `python Verify.py` with assertions enabled. Check 459 main 1×4 pieces and 62 W8 1×4 pieces on 115 plus seven boards. The 122 base boards split into 100 full and 22 ripped. The 521 base pieces include 203 toggles, 19 in the recesses. Add 54 surround and 26 pillar contact pieces for 613 scheduled pieces on 136 boards. H01 brings the W8 recess count to 63. Verify 86 flat blanks on sheets 1–30, 13 W8 recess blanks on sheets 32–35 and 20 surround blanks on sheet N (the 36th sheet) plus the saved cutouts from sheets 5 and 6. Keep 24 in. centres across the field. Only omit a support close to a panel edge if the gap to that edge remains at most 36 in. Keep all seam, sill and opening backing. On 132 in. flats omit the 120 row. On 153 in. flats keep 120 and omit 144. On 96 in. masks retain 24, 48 and 72. The W8 rear panel above H01 and the niche backs and returns above the 38¾″ sills go directly to the 72″ row.
5. Inspect the PDF at print size and compare it with **Frames** → **Wrap detail**, **Platform** → **Framing** and **Legs**, **W8 alcoves** and **Layout**. Compare the three W08 rail dimensions with the individual parts in **Frames**. Check entrances, the seat view and the actor route. Geometry checks cannot establish capacity, bearing or safe passage.

**Rear corners at W8.** RC01–12 are twelve additional 4″ blocks already included in the 613 parts. Use the full-width ends of A02, A19, A25 and A26. Fit six at each perpendicular return before skinning. See F01 and F05. Check fasteners, anchorage and bracing.
