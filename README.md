# Liars at a Funeral · Study 08

Theatre NorthWest · Scenic design by Hans Saefkow · Directed by Joshua Beaudry

[Open the walkthrough](https://keyare.github.io/LAAF/) · [Open the 36-page PDF](https://keyare.github.io/LAAF/Liars-Carpentry-Study.pdf)

For offline use, download [the HTML](outputs/Liars-Set-Walkthrough.html) and [the PDF](outputs/Liars-Carpentry-Study.pdf) into the same folder. Open the HTML directly in Edge or Chrome. The PDF uses 17 × 11 in. paper.

| To inspect | In the walkthrough | In the PDF |
| --- | --- | --- |
| Actor route and sightlines | **Walk** with WASD, **Tour**, **Access** and **Seat check**. Enter measured seat coordinates in inches. | A01–02 |
| Six pillar corners, frame joints and skins | **Pillars** → select a wall → **Above**, **Separate** or **96″ joint** | F03, S04 and W04 |
| Wall and platform framing together | **Frames** | W01–04 and F01–07 |
| Deck panels, blue 2×4 ribs and trial supports | **Platform** → **Framing**, **Legs**, **Plan** or **Explode** | P01–08 |
| Three tangent arcs, arch centres and flat angles | **Layout** | P01–03 and G01–04 |
| Bent fascia and full-height perimeter legs | **Frames** or **Platform** → **Wrap detail** | A01, P04–08 and B01 |
| Arch formers, grain direction and skin cuts | **Frames** and **Skins** | B02–03 and W06 |
| Wall, mask and pillar skin cuts | **Skins** | S01–04 |
| W8 central recess, two niches and rear opening | **Frames** or **Skins** → **W8 alcoves** | W05–07, after B03 |

**W8 alcoves** opens on the finished audience side. The ⅛ in. skin covers the front of the rear frames and both inside returns. Compare **Backstage** and **Bare frames** to see the structure. The proposed actor opening remains clear and needs a masking and access check.

The top buttons keep the camera position, direction and zoom when changing layers, including the plan and walking views. Use **Reset** to fit a layer or choose a named view. **Pillars** shows the six frames in place. Pick a number for a close-up. **Dressed** uses the actual open-backed frames behind the painted skin.

W4F and W12F use ¾ × 2 in. stock. Each meets its 1½ in. setback frame directly at 2⅛ in. behind the finished face. The 5½ in. width describes the exposed skin. W4 uses a 9¼ in. setback and W12 shows 9½ in. for review. Hold W12 cuts until sheets 7 and 8 are reconciled.

The W8 centre head has continuous 60 in. skins between 93 and 153 in. Only the wings have a 96 in. joint. Over the centre opening keep the 120 in. row. The four upright spacings are 23¾, 24, 24 and 23¾ in. on centre. W8D, W8E and W8F are 24⅛, 48 and 24⅛ in. wide. See S01, S03 and F02.

Use **Platform** → **Centre joint** for the seam section and **Wrap detail** for the four assembly views. Option B has two 4 × 8 ft risers and two 36 in. wings. Ten 2×4 ribs stand on edge at 24 in. centres inside straight sections only. The 20 standard ¾ × 5¼ in. plywood parts include one diagonal across each shoulder. No rim or ribs follow the curved nose. CL-01 stands 8¼ in. tall under the nose seam from the straight rail to E07. Its ¾ in. width leaves ⅜ in. nominal bearing under each panel when centred. Check both edges and fixings with the structural reviewer.

The ⅛ in. skin follows the curved plywood edge and the narrow 1½ in. post faces. The wrap is air-stapled. No structural capacity is assigned to the skin. F1 through F6 use rough lengths of 65, 38, 73, 73, 38 and 65 in. on sheet 31. Place F2 and F5 across the grain on the shoulders. Keep the straight returns and nose runs along the grain. Joints land at E01, E03, E07, E11 and E13. Dry-test both bends.

Allow **seven ¾ in. plywood sheets** for the five-sheet deck, frame and arch formers, **seven 8 ft 2×4s** for the ribs and trial supports, **35 sheets of ⅛ in. skin** and **128 twelve-foot 1×4s**. Check the P02 and P08 offcuts, kerf and grain before ordering. Allow extra for bracing, blocking, hardware, finish and waste.

Keep 24 in. centres across the field. Only omit a support close to a panel edge if the gap to that edge remains at most 36 in. Keep all seam, sill and opening backing. On 132 in. flats omit the 120 row. On 153 in. flats keep 120 and omit 144. On 96 in. masks retain 24, 48 and 72. The W8 rear panel above the 36 in. access opening and the niche backs and returns above 38¾ in. sills go directly to 72.

**For review.** The original deck trace controls stock and 3D geometry until a full-size template is approved. The framing concept has no load rating. Confirm bearing, connections, wall stability, actor access and sightlines before fabrication.

## Resume or edit

Start with [FAST-RESUME.md](FAST-RESUME.md). The [shop record](docs/PROJECT.md) lists source dimensions, stock and open decisions. The [change guide](docs/CHANGE-GUIDE.md) maps each change to its editable files and checks.

The 12 [final sheets](work/plans/) match the designer’s 16 December 2026 [archive](reference/). Use their written dimensions ahead of scaled measurements. Preserve discrepancies for review. Earlier studies remain in [project history](https://github.com/Keyare/LAAF).

## Rebuild on Windows

Run the chosen target from the repository root in PowerShell. Review local changes first, since successful builds replace generated files.

```powershell
.\Rebuild.ps1 -Target Quick
.\Rebuild.ps1 -Target Study
python Verify.py
```

- **Quick** refreshes the HTML from saved data and the poster using Node.js 20 or newer.
- **Study** rebuilds the data, HTML, stills, schedules and PDF. **Full** is an alias for **Study**.
- **Deliver only the HTML and PDF. Never generate a video.** The interactive tour runs inside the HTML.

Study requires Windows x64, Node.js, npm, Edge, Python 3.12 and Segoe UI, Georgia and Consolas. The first run may cache pinned packages under the system temporary directory. Use `-CacheRoot` to select a different cache. Review the verification results and both outputs before saving a revision.

