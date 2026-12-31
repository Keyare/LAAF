# Liars at a Funeral · Study 04

Resume [Keyare/LAAF](https://github.com/Keyare/LAAF) from current main. Check local changes and recent shop decisions. Read the [shop record](docs/PROJECT.md) and [change guide](docs/CHANGE-GUIDE.md). Reuse the saved geometry. Reopen the original drawings for disputed details or revised sheets.

1. Open the [offline walkthrough](outputs/Liars-Set-Walkthrough.html). **Frames** shows the platform with the flats. Use **Platform** → **Framing** and **Legs** to isolate the support study. Use **Layout** for G01–04.
2. Review the [35-page PDF](outputs/Liars-Carpentry-Study.pdf). The five-sheet top has 38 plywood members and 26 blue nominal 2×4 ribs on edge. Their tops meet the deck underside. Rib bottoms sit 1¾ in. above plywood bottoms. P07–08 allow six plywood sheets including tops if P02 strips are usable, plus ten 8 ft 2×4s for the ribs. Allow separately for legs and an extra sheet for the arch formers. The four-sheet top has no framing plan.
3. Keep the 63-point sheet 3 trace in `work/deck.json` for the model and stock. The three tangent arcs on P01–03 and G01–02 differ by up to 0.684 in. Use them for template review only until approved.
4. Keep 24 in. maximum horizontal support spacing on every flat, including the masks and six pillars. Review all 26 proposed leg locations against the plywood, particularly J18/J23 and J20/J25.
5. Read B01–03 for nose backing, curved formers and bend stock. Preserve rough door and niche peaks at 84¼ and 85 in. Their header undersides move to 86¼ and 87 in. Check clearance after the ⅛ in. liner.
6. After B03, compare W05–06 with **W8 alcoves** under **Frames** and **Skins**. Check the 8½ in. gap on sheet 6, fit the recess skins in the shop and hold the rear 36 × 36 in. opening for review. The 78 extra frame pieces and 13 skin blanks bring the totals to 134 twelve-foot 1×4s and 35 sheets of ⅛ in. skin.
7. Edit the sources and run the [rebuild](README.md#rebuild-on-windows) followed by `python Verify.py`. **Quick** refreshes HTML. **Study** refreshes HTML and PDF. **Full** aliases Study. Never generate a video.

**Outstanding review.** The 9 in. rise is inferred. The 3 in. below the plywood frame is a clearance, with leg lengths and connections still open. Check five actors up to 320 lb each, the 300 lb casket, movement, concentrated loads, stage bearing, wall stability and concealed entry and exit with the venue and structural reviewer. No load rating is established.

