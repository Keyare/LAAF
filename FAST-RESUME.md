# Liars at a Funeral · Theatre NorthWest

Resume from the latest main of [Keyare/LAAF](https://github.com/Keyare/LAAF). Study 03 adds the platform framing study and the curve and angle layouts. The original drawings and the earlier studies remain in history.

1. Read [shop decisions and open items](docs/PROJECT.md) and the [change guide](docs/CHANGE-GUIDE.md). Check the worktree and recent changes. For ordinary revisions, use the saved data below. Reopen an original drawing only to settle a specific question or incorporate a revised sheet.
2. Open the [30-page study](outputs/Liars-Carpentry-Study.pdf). The [offline HTML](outputs/Liars-Set-Walkthrough.html) has Layout for G01–04 and Platform for Framing, Legs, Plan and Explode. Use the local file in a browser.
3. Edit sources and rerun the appropriate [rebuild target](README.md). Review regenerated outputs and run `python Verify.py`. Keep the rendered MP4 local. The camera source and stills remain tracked.

## Saved work

- P01–08 use the 63 points in `work/deck.json` and sheet 3 linework in `work/dl.json`. The two 96 × 48 centre tops, two wings and two nose halves are the five-sheet option. The P03 alternative has no framing plan.
- `work/platformlayout.py` generates `work/platform.json`. The PDF, HTML and stock estimates share the profiles. P04–07 come from `work/platform.py` and P08 from `work/recovery.py`. Check the P02 and P08 recovery assumptions before using seven sheets as a budget.
- `work/layout.py` builds G01–04 in both formats using the trace and `work/flatangles.json`. The fitted deck arcs approximate the drawn curve. Preserve the source points. Confirm the two W8 recesses before choosing the printed or traced radii.
- Skin supports at 24 in. intervals apply to every flat, including masks and the six pillars. `work/model.tpl` generates the frame rectangles. `work/skinlayout.py` controls blank placement.

## Unresolved before fabrication

The shop uses 5¼ in. deep plywood frames, ¾ in. tops and nominal 2×4 legs. The 9 in. rise is inferred. The 3 in. difference below the frame is not a leg cut. The 16 in. rib grid and 26 bearing locations are trial geometry. Review the 300 lb casket and five actors up to 320 lb each, including movement, concentrated loads, entry, attachment, stability and floor bearing with the venue and structural reviewer. No structural rating or hardware schedule has been approved.

