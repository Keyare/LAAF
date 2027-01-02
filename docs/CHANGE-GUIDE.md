# Editing Study 15 draft

Consult [the shop record](PROJECT.md) for source dimensions and decisions. Keep the original sheets intact and edit the files under `work/`. Recheck related diagrams and viewer text after each change.

## Draft review

Read [Study 15](../review/STUDY-15.md) first. Keep the historical Study 14 register. Work from this branch. After changing platform data run `alternate15.py` before building the viewer. The full Windows build runs viewer tests, collects `connections.json` and `backing.json`, then draws C01–07 before the 53-page assembly. Run the separate audit and viewer checks at the repository root. A failed release gate is expected while holds are open.

## Sources and dependencies

| Edit | Main source | Cross-check |
| --- | --- | --- |
| Floor, joint and bracing markers | `connections.js` | `connections.json`, `connections.py` C01–02. Validate zones against actual timber and stage. |
| BK additions | `backing.js` | `backing.json`, C03–04, `inspect.js`, inventory and edge samples. Keep standard templates unchanged. |
| Q alternate seam concept | `alternate15.py` | `alternate15.json`, C05–06, independent of P04–08. |
| Skin reduction experiment | `nest15.py` | C07 only. Retain S01–04 and 37 sheets. |
| Stage, openings and wall sizes | `model.tpl` definitions `catalogue`, `cutout`, `pillarPlan` and `alcove` | `walls.py`, `skinlayout.py`, `skinpdf.py`, `final.py` and `flatangles.json` |
| Angled wall fit and square pillar returns | `model.tpl` fitRun, `pillarpage.py` and `walls.py` | W09, S01–04, `skinpdf.py`, `skinpages.py`, F01 and B03 |
| W8 recesses, shelves and H01 | `recess.py` via `platformlayout.py` | `alcoves.py` for W05–08, `recessParts` in `model.tpl`, B02, F02, rear access and lighting |
| W8 decorative columns and stepped mantel | `surround.py` and `surroundpage.py` | W10–11, skin sheet N (the 36th sheet), column cutouts from sheets 17 and 13, and **W8 alcoves** |
| Pillar contacts and covered skin edges | `contacts.py` and `model.tpl` | W12, F03, S04, **Bare plan**, **Both walls** and **Fit skins** |
| W8 unit rails | `joinpage.py` and `model.tpl` | W08, F02 and the separate top rails in `sticks.json` |
| Part inspection | `inspect.js` and `model.tpl` | Hold **I** over boards, skins and supports. Verify that closing the inspection preserves the current view. |
| Surface outline and panel cuts | `deck.json` and `dispo.py` | Trace, seams, area, stock, viewer floor and all platform geometry |
| Three tangent arcs | `curve3.py` | `dispo.py` for P01–03 and `layout.py` for G01–02. Keep the original trace until template approval. |
| Arch, niche and flat angles | `layout.py` and `flatangles.json` | G03–04, `model.tpl`, `skinpdf.py` and `walls.py` |
| Platform rise, members and legs | `platformlayout.py` | `platform.py`, `recovery.py`, `model.tpl`, `dispo.py`, `final.py`, fascia, camera height and access |
| Perimeter wrap, arch liners and grain | `bends.py`, `archbacks.py` and `bendstock.py` | B01–03, `platformlayout.py`, G01–03, F02, W05–08 and sheet 35 in `recess.py` |
| Casket, occupancy and sightlines | `model.tpl` definitions `coffin`, `aZone`, `seatCheck` and `map` | Both dressed and cutaway views, A01–02, W03, `test.cjs` and venue review |
| Skin blanks and kerf | `skinlayout.py` | `skinpdf.py` and `skinpages.py` for IDs, offcuts, orientation and S01–04 |
| Flat framing | `model.tpl` function `sketch` | `final.py`, F01–10, stock packing and `Verify.py` |
| Colour, props or tour | `model.tpl` lighting, builders, `views` and `tourList` | Browser views and stills captured by `test.cjs` |
| Reusable 48″ frames | `standards.json` via `platformlayout.py` and `model.tpl` | `final.py` prints F09 and the standalone standard sheet. Check project exceptions and the stock list. |
| W4 and W12 returns | `sightlines.py` and `returnpage.py` | W13, F03, B03, sheets 32, 33 and 35, both sightlines and the 30° scribe |
| Mask joints | `model.tpl` and `returnpage.py` | W14, `test.cjs` and Page 4 dressed plan |

## Coordinate systems

- **World in the model.** Inches. The origin is the stage lip at centreline. X is positive to house right (stage left), Y is height above the stage, and Z increases downstage. The upstage wall face uses `US = -232.187` by scale. The centreline nose is therefore about 117.84 in. upstage by the model versus 117¾ in. labelled on sheet 3. Preserve the written reference when setting out.
- **Curve.** `deck.json` contains 63 ordered pairs `[X,D]`. D is depth downstage from the W8 face. Use `Z = US + D`. The straight rear corners `[-84,0]` and `[84,0]` are added by the scripts. For the original sheet 3 only, the saved PDF line endpoints in `dl.json` are in points measured from the upper left. Subtract 1308.3569532 from PDF X and 285.4584936 from downward PDF Y, then divide each result by 3 to get X and D. All 63 saved points match this transform to within 0.000007 in. This precision reflects coordinate rounding only.
- **Walls.** In `catalogue` a row is `[id,width,height,worldX,worldZ,yaw,doorOffset,name]`. Yaw is radians. Local X runs from the viewer’s left across the wall when facing its finished side. The 32 in. arch starts at the door offset. Top-view location keys and trim are partly schematic.
- **Skins.** In `skins.json`, each record gives the wall, blank ID, lower-left installed `x,y`, gross blank width and height `w,h`, and source sheet number. W7AT means wall 7, strip A, upper blank above the 96 in. seam. Arch heads start at 72¼ in. before shaping. W8 centre blanks start at 93 in. Only the Python `sheets` tuples carry the actual cutting coordinates and rotation. W8CT stays on sheet 37. W8GT and GT2 share a jamb on the right. On the skin sheets M1–M4 mean masks. On the deck sheets M1–M2 mean centre modules.

- **Frame estimate.** `sticks.json` rows are `[wall,kind,length,x0,y0,x1,y1]`. Coordinates are local inches. F is a pillar front and S a side or setback. `stock08.py` checks A, B, C, D and seam patterns. `flat_schedule.py` derives `flat-schedule.json` and the F10 PDF from top rails, excluding pillars. Verify the ten highlights on desktop and mobile in `test.cjs`.

## Model and viewer checks

### Four-sheet platform alternative

In **Platform → 4 sheets → Plan**, C1 stays a full 4′ × 8′ riser with its short end against W8. Cut the curved centre of the nose from a 48″ × 18½″ D3 blank. Reuse a matching C1 and only three new sheets are needed for the deck. [P03, page 6](../outputs/Liars-Carpentry-Study.pdf#page=6) shows the cuts. P04–P08 cover the five-sheet frame only. See **Seam supports** and C05–06 for the separate trial. Review the tips, posts, restraint and capacity before use.

Edit `four_sheet` in `work/platformlayout.py` and rebuild `work/platform.json`. P03 and the walkthrough share these clipping limits. Keep the sheet D nest in `work/dispo.py`, inspection dimensions in `work/inspect.js` and checks in `Verify.py` and `work/test.cjs` in sync.

### Bare pillar joints

In **Pillars**, select any corner and choose **Bare plan** to look straight down at both adjoining walls. **Both walls** gives an oblique view. **Fit skins** shows the covering. See [W09 on page 31](../outputs/Liars-Carpentry-Study.pdf#page=31) and [W12–13 on pages 34–35](../outputs/Liars-Carpentry-Study.pdf#page=34).

- W6S and W10S meet bare W7 and W9. Rip all return parts to 2¼″, including the 3⅝″ seam blocks. The front stays full depth. Stop each entrance skin 4⅜″ from the pillar end and ⅛″ at W8. The 72 7/16″ frame and 32″ opening stay unchanged.
- W4 and W12 use 30° bevels scribed to the bare W5 and W11 frames. Keep the reveal skin on the finished plane. Use the full-size joint to mark the outer wall skins at about 45¾″. Retain both 48″ frames.
- W2 and W14 retain the existing 1½″ rips. Check the three pairs on the floor before cutting skins. Confirm backing at trimmed edges, attachments and restraint separately.

The return depths come from `contacts.py`. In `sightlines.py`, the bevelled post reaches ⅛″ farther normal to the angled wall than the reveal skin. Use `skin_edge` for the skin and `edge[1:]` for the timber. `test.cjs` checks the transformed timber planes, post seats, seams and visible skins. Keep these checks for both hands.

### Shared pillar corners and standard flats

Press **F** or tap **Standards** beside Reset to turn pink highlighting on and off. The current view stays in place. Turn **Masking** on to include the four entrance masks. **Frames** shows the actual boards. **Skins** and **Dressed** show the exposed areas. The plan also marks the standard frames.

[See F10, page 46](../outputs/Liars-Carpentry-Study.pdf#page=46) for the 10 standard and 15 custom wall and masking frames. Fourteen customs start at floor level and one spans the W8 opening. Count each entrance under its continuous rail as one frame. The six pillars and the alcove interiors and trim are separate. No remaining opening accepts an unchanged upright standard. Rotating a 4′ × 8′ flat into the head would require a 12″ extension, a ¼″ width adjustment and revised skin and mantel backing.

[W12 on page 34](../outputs/Liars-Carpentry-Study.pdf#page=34) shows each corner at the skin seam. The cyan upright in the viewer serves both faces. The return uses its rear upright and the shared front post. Keep the original end stiles on the adjoining flats. The rails meet the bare flats before any skin goes on. The yellow infill stacks are gone. The angled flats still meet the triangular blocks and a solid backing post.

Keep top and bottom rails. Fit one 2×4 piece centred at 96″ on each pillar front and one on the return or setback. Leave a 1½″ stapling face, ripping the depth only where needed. F03 shows the staggered 36″ and 108″ joints and 16″ backers proposed for the tall pillars. The narrow pillar faces omit intermediate toggles. Keep the 24″ grid on the flats.

**Inspect a part.** Hold **I** and point to an individual board, skin or support in the walkthrough. Release **I** or press **Escape** to close the inspection and keep your viewpoint. Test both ways of closing it while looking at a wall and the platform. Check that position, direction and zoom stay fixed.

The top buttons keep the camera position, direction and zoom when changing layers, including the plan and walking views. Use **Reset** to fit a layer or choose a named view. **Pillars** shows the six frames in place. Pick a number for a close-up. **Dressed** uses the actual open-backed frames behind the painted skin. The top buttons call `showMode` with the camera held. Explicit views still use `go`. The Edge tests compare camera transforms in orbit, plan and walk on desktop and phone, then test W8 from both directions.

W4F and W12F use 2″ front rails, a 3½″ shared post and a profiled post. The setback starts behind the reveal. The 5½ in. width describes the exposed skin. The model uses 9¼″ at W4 and W12. The source also shows 9½″ at W12. Hold cuts on pillar W12 until source sheets 7 and 8 are reconciled.

## Mask joints from the dressed plan

Use **Liars at a Funeral Pg 4 Plan View Dressed** for the four masking flats. The designer’s top view is on [W14, page 45](../outputs/Liars-Carpentry-Study.pdf#page=45). The joint dimensions and fittings are shop proposals. In the walkthrough, choose **Frames → Mask joints**. Select M1 through M4 and toggle **Fit skins** to see the covered edges.

- M1 runs behind W3 and ends against the W4 setback. M4 mirrors it behind W13 to W12. Each 71″ frame leaves 3⅝″ of bare face for the entrance wall to meet. The upper setback continues behind the wall above the 96″ mask.
- M2 and M3 are 55¾″ masks that butt against the backs of W7 and W9. Check the timber contacts at 24″, 48″ and 72″. Keep the rough openings at 32″. Check 31¾″ lined at the spring against required clearances.
- W8 runs 3⅝″ behind each of W7 and W9. Its frame spans 259¼″ with 252″ visible. The frames meet directly at the corners. The old twelve corner blocks have been removed.

The model checks timber contact. The venue still needs to review fasteners, restraint, floor anchorage, bracing, actor routes and stability before construction or use.

The retained vector crop is `work/plan4-detail.pdf`. Run `python work/plan4crop.py` from the root only if the designer revises Page 4. Check the sheet size, crop and overlay registration after any revision. The Study target uses the saved crop. The original sheet remains unchanged. The wall elevations show source sizes. The fitted geometry is explained on W09 and W12–14.

**Hold for a full-size fit.** The trial lengths of W7 and W9 are both 72 7/16″, with 67 15/16″ fitted faces. W5 and W11 are both 64⅛″ in the trial. Keep the gross blanks. Resolve the 9¼″ versus 9½″ W12 setback from sheets 7 and 8. Check the 30° scribe on the new W4 and W12 returns before cutting.

**W8 on W08 and F02.** Five frames have individual continuous top rails measuring 48″, 34⅛″, 96¼″, 32⅞″ and 48″ from audience left. Taking the visible left edge as zero, they span −3⅝″ to 255⅝″. W8D, E and F are 60″ high over the centre opening from 93″ to 153″. Keep rows at 120″ and 144″ and uprights at sheet edges. The wings have 96″ seams. W8CT is one piece on sheet 37. Split GT and GT2 over the niche jamb at 189⅞″. W3, W7, W9 and W13 each have a single top rail.

## W12 · Pillar connections

**Pillars → Both walls** shows a selected corner joined to both neighbouring flats before skinning. Choose **Fit skins** to check the cover. Start with the gross skin blanks and trim only where the pillar covers a flat. Drawing W12 shows timber contact at all six corners. It does not specify hardware or establish structural capacity.

Relative to Study 09, shift W2 and W14 each ½″ outward and ½″ upstage. Move W1 and W15 each ⅜″ outward. Keep W3 and W13 at their Study 09 positions. The inside edges of W6 and W10 now sit 123¾″ either side of centreline. The W5 and W11 trial width stays 64⅛″.

| Corner pair | Framing on drawing W12 | Where it meets the adjoining wall |
| --- | --- | --- |
| W2 and W14 | Shared front corner and one rear post | At the return ends beside the end stiles of W3 and W13 |
| W4 and W12 | 2″ backing at wedge and a full shared corner | Inside the fronts behind the angled blocks. The upper setback overlaps each entrance wall. |
| W6 and W10 | Full-depth 1×4 front frames | Direct contact with W7 and W9 |

**W12 and W13 details, pages 34–35.** Fit the pillars against both bare wall frames before skinning. W2 and W14 keep 1½″ rips. W6 and W10 use full-depth 1×4 fronts in contact with W7 and W9, with 4⅜″ return frames ripped to 2¼″ deep. W4 and W12 have 2″ front rips and a full-height profiled 1×4 at the exposed edge. Each supports 3¼″ wide return blanks at 96″ and 36″ high. Use sheets 32, 33 and 35. Scribe to W5 and W11 and check from both extreme audience seats.

Use `contacts.py` for all twelve pillar face lists. Each cut uses local face dimensions and its actual depth. `platformlayout.py` embeds these in `platform.json`. The renderer emits one stick per part. Keep the 16 triangular blocks separate on B03. See `contactpage.py` for the drawing and compare both handed assemblies before fitting skins.

## W09 · Angled wall fit

**Pillars → W10 → Wall joint** shows the inner end of W11. Choose **Joint 3D** or **Lift blocks** to inspect the square ends. Select W12 for the outer end. W5 mirrors these joints at W6 and W4. See W09. Template both flats against the actual bare pillars before any cuts. Allow for the ⅛″ skins at the exposed faces.

The elevations give 69¼″ for W5 and 69″ for W11. Both gross skin layouts allow 69¼″. The trial frames are 64⅛″. Scribe each skin to about 61⅞″ overall. Keep the 48″ outer frame. Trial the outer skin at about 45¾″. The proposed inner bay at W6 or W10 is 16⅛″ for W5B, W11A and both tops, leaving 5⅛″ for fitting from each 21¼″ blank.

Keep the gross widths in `skinlayout.py` and `skins.json`. In the viewer, `fitRun` controls the trial span. In `skinpdf.py`, `fits` controls the dashed cut lines. Use `fitRun - 48` for the inner bay and `48 - sightlines.trim` for the outer skin. Locate W5B and W11A on 16 and 28. Both upper blanks are on 24.

Check W09 in `pillarpage.py`, W01–04 in `walls.py` and both handed assemblies in the viewer. Keep square flat ends. Check W13 at the exposed pillar returns. Check four blocks per joint at centres 12″, 48″, 84″ and 114″ above stage. The 30° triangle has a 3⅝″ hypotenuse and legs of 1 13/16″ and approximately 3⅛″. Blocks are 1½″ thick. Recheck all 16 against the remainder of 2×4 board 09 after H01 on B03. Keep the earlier ⅛″ upstage shift of W3 and W13. Check their contact against W1 and W15.

## W8 recesses

Edit `recess.py` for the central bay F and side niches N1 and N2. The latter names also identify nose modules on the platform sheets. Each recess box uses `[x, y, d, width, height, depth]` from W8’s left edge and stage level. Here **d increases upstage** from the finished face. Use `Z = US − d` for the near face. In the skin list, `blank`, `sheet`, `sx` and `sy` describe cutting stock.

Sheet 6 gives an 8½″ gap between the front frame and rear skin. The finished assembly includes two ⅛″ skins, a 3½″ front frame and a 1½″ rear frame. The rear frame ends at 13¾″. Check the light wells, return notches and clear opening.

- **Bare frames.** W8 uses one shared upright at each of six rear corners. Keep the rear skin on the audience side of the frame, between 12⅛″ and 12¼″ behind the finished face. The inside returns lap the posts. Compare with **Backstage** and **Skins only**.
- **Pot shelf.** Use one full-width 1×4 for six 16″ planks flat under the returns. The front rail backs the first 3½″. Each shelf then uses widths of 3½″, 3½″ and 3⅛″. Preserve the 47¼″ offcut for F07. Check actual pot loads, connections and bracing without assigning structural capacity to the skins.
- **Door head.** H01 is a proposed 36″ 2×4 on edge for a top hinge. Its bottom is 36″ above stage level and its top is 39½″. Preserve the 36″ × 36″ rear opening for the access mock-up. In `recess.py`, H01 has `rip=None` so it stays outside both 1×4 groups. The 56 narrow pieces use 12 strips from six boards. The six planks use one more board.

`platformlayout.py` embeds frames, skins and liners under `recess` in `platform.json`. Keep these quantities separate from the flat schedules in `sticks.json` and `skins.json`. Compare **W8 alcoves** under **Frames** and **Skins** with W05–08 after B03. The audience and **Access** views include the linings. The Edge test checks which surface is visible along sample rays and counts the components for all six pillar pairs.

## W10–11 · W8 surround

**W8 alcoves → Surround** shows the bare frames of two decorative columns and two stepped mantel boxes. Choose **Finished surround** to see the skins. Drawings W10–11 cover these four assemblies on wall W8. Reserve the two 9¼″ × 84″ column cutouts from W8C and W8G on sheets 17 and 13 for the four 3½″ × 75″ upper column returns.

Keep the four `cutouts` in `surround.py` confined to the W8 face skin. Match the two columns and stepped boxes to the timber behind them. Check the 54 framing pieces against the eight additional boards. Reconcile the 24 skin blanks with sheet N (the 36th sheet) and the actual column cutouts from sheets 17 and 13. Compare `surroundpage.py` with both viewer states. Confirm that the recess frame, the light wells and the actor route remain clear.

## Platform and curved skins

`curve3.py` uses two 37″ shoulder radii and solves the nose radius by tangency. Keep the calculations at full precision. Use the inch mark and round to 1/16″ only when formatting dimensions. In P01–03 and G01–02, check that the dotted lines and arrows land at the actual measuring points.

For example, the right centre is 47″ right of centreline and 62 15/16″ toward the audience from W8. Mirror it for the left shoulder. The third centre is on centreline 6 7/16″ behind W8, or 102 7/16″ behind the 96″ nose seam. Its radius is 120 13/16″. Compare the full trace segments, including their interiors, with the arcs. The maximum normal difference rounds to 11/16″. Keep the traced model outline and stock basis until template approval.

Option B has two 4 × 8 ft risers and two 36 in. wings. Ten 2×4 ribs stand on edge at 24 in. centres inside straight sections only. The 20 standard ¾ × 5¼ in. plywood parts include one diagonal across each shoulder. No rim or ribs follow the curved nose. The two ¾″ × 8¼″ webs CL-01 and CL-02 run to E07, one under each side of the nose seam. Each provides ¾″ of nominal width before tolerances. Check both edges and fixings with the structural reviewer.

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

3. `final.py` assembles the 53-page study, including F09, W14 and F10. F09 is also a standalone PDF.
4. Run `python Verify.py` with assertions enabled. Check the ten standard flats, stock counts and offcut allocations below.
5. Inspect W08, W09, W12–14 and F01–10 at print size. Compare all five rails, the four mask contacts, pillar corners, arch liners and sightline returns in the viewer. Recheck desktop and mobile inspection, the platform leg and wrap views and the actor route.

**Provisional stock.** Allow seven 4′ × 8′ sheets of ¾″ plywood, 37 sheets of ⅛″ skin, 138 twelve-foot 1×4s and 15 eight-foot 2×4s. Eight 2×4s cover the platform, one covers H01 and the angled blocks and six cover 21 wall seams. Include 12 pillar seams using drops on F07. The counts assume usable drops as drawn. Check kerf, grain, end trim and recovery. Allow separately for restraint, bracing, hardware, finish and waste.

The 391 frame parts include 142 toggles, 23 backers and 33 seam pieces. The 358 scheduled 1×4 pieces for the walls, masks and pillars take 113 boards. Use 101 full-width boards for A, four for B, six for C and two for D. Follow F07 to recover eight short full-width A pieces, two 5⅝″ B rails and two 35¼″ lower stiles for D. Take the 18 arch ties from the W11 upper mantel strips. Reserve the four C02 offcuts, the W06 shelf drop and the two W11 mantel cap drops before ripping. Add seven boards for the recesses, eight for the surround and ten for the removable BK pieces. Total 138 boards, including the additional backing on C04.

F07 allocates the 29″ remainder of 2×4 board 08 and 25¾″ of board 15 to the twelve pillar seams. Cut two full-depth W6/W10 fronts and two 2″ deep W4/W12 fronts from 08. From 15 cut two 3⅝″ return blocks for W6S and W10S and rip them to 2¼″ deep. Use a 17¼″ section for the other six blocks, three per 1½″ strip. Check kerf and usable length. Replace any missing drops separately.
