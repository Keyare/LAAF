# Liars at a Funeral · Study 05

Theatre NorthWest · Scenic design by Hans Saefkow · Directed by Joshua Beaudry

Download [the walkthrough](outputs/Liars-Set-Walkthrough.html) and open it in Edge or Chrome. It runs offline. The [carpentry study](outputs/Liars-Carpentry-Study.pdf) contains 35 pages formatted for 17 × 11 in. paper.

| To inspect | In the walkthrough | In the PDF |
| --- | --- | --- |
| Actor route and sightlines | **Walk** with WASD, **Tour**, **Access** and **Seat check**. Enter measured seat coordinates in inches. | A01–02 |
| Wall and platform framing together | **Frames** | W01–04 and F01–07 |
| Deck panels, blue 2×4 ribs and trial supports | **Platform** → **Framing**, **Legs**, **Plan** or **Explode** | P01–08 |
| Three tangent arcs, arch centres and flat angles | **Layout** | P01–03 and G01–04 |
| Bent fascia and full-height perimeter legs | **Frames** or **Platform** → **Wrap detail** | A01, P04–08 and B01 |
| Arch formers, grain direction and skin cuts | **Frames** and **Skins** | B02–03 and W06 |
| Wall, mask and pillar skin cuts | **Skins** | S01–04 |
| W8 central recess, two niches and rear opening | **Frames** or **Skins** → **W8 alcoves** | W05–06, after B03 |

Use **Wrap detail** to step through **Frame**, **Deck**, **Edge legs** and **Wrap skin**. The perimeter 2×4s reach from the floor to the underside of the curved plywood. Their wide faces back the long strips of bent skin. Use sheet 31 for the long-grain fascia and reserve the short-grain section of sheet 35 for the four entrance liners and two niche liners.

For the five-sheet top option, allow **seven sheets of ¾ in. plywood** including the arch formers, and **twelve 8 ft 2×4s** for ribs and perimeter legs. This assumes the P02 and P08 offcuts are usable. Interior support stock remains open.

The estimate includes **35 sheets of ⅛ in. skin and 134 twelve-foot 1×4s**, including the W8 recesses. Hold the proposed 36 × 36 in. rear opening for an access mock-up.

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

