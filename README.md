# Liars at a Funeral

Theatre NorthWest · Scenic design by Hans Saefkow · Directed by Joshua Beaudry

**Open [the walkthrough](outputs/Liars-Set-Walkthrough.html) in Edge or Chrome.** It runs offline. Use **Walk** and WASD, or choose **Tour**. **Skins** shows which blank goes where. **Platform** compares the two surface layouts. **Seat check** takes measured coordinates in inches. The sample seat is illustrative.

- [Printable carpentry study](outputs/Liars-Carpentry-Study.pdf) · 15 pages at 17 × 11 inches
- [Guided walk](outputs/Liars-Guided-Walk.mp4) · 49 seconds
- [Project notes](docs/PROJECT.md) · dimensions, shop practice, discrepancies, unresolved decisions and review limits
- [Change guide](docs/CHANGE-GUIDE.md) · exact source files, coordinate conventions, dependencies and checks

## Resume work

Open this directory in your editor. For a new chat, use the following prompt.

> Continue the Theatre NorthWest LAAF set in this local Git repository. Read README.md, docs/PROJECT.md and docs/CHANGE-GUIDE.md. Check git status, the latest revision and any new shop decisions. Use the saved model, deck curve, skin layouts and frame data. Revisit only affected source drawings. Keep confirmed dimensions distinct from scaled assumptions. Rebuild and test the affected files. Keep the project local.

The tag `laaf-study-01` preserves the original study. The 12 final PDFs in [work/plans](work/plans/) match the original Dec 16 archive in [reference](reference/) byte for byte. The two earlier drawings are retained there for context. Use final-sheet dimensions when the versions differ.

## What is editable

| Path | Purpose |
| --- | --- |
| `work/model.tpl` | 3D model, walls, props, lighting, controls and sightlines |
| `work/deck.json`, `work/dl.json` | Traced 63-point curve and source linework from sheet 3 |
| `work/skinlayout.py`, `work/skins.json` | Blank positions, cutting coordinates, sheet numbers and kerf tests |
| `work/sticks.json`, `work/final.py` | Frame rectangles and 12 ft stock patterns |
| `work/dispo.py`, `work/walls.py`, `work/skinpdf.py`, `work/skinpages.py` | Platform, elevation and skin diagrams |
| `work/build.cjs`, `work/test.cjs`, `work/movie.cjs` | Offline viewer builder, model checks, stills and guided camera sequence |
| `reference/` | Preliminary drawings, final ZIP, original renders, enlarged details and initial proof images |
| `work/*.pdf`, `work/*.jpg` | Intermediate print sections and rendered views |
| `vendor/three/` | Viewer dependency and licence for a local build |
| `outputs/` | The three usable deliverables |

Measurements occur in several scripts. Check the change guide before changing a dimension. The HTML and study are generated. Make lasting edits in their source files.

## Rebuild on Windows

Use PowerShell from this repository. Run only the target you need. These commands leave the original plans alone. A successful rebuild updates the corresponding outputs and generated data, so review local changes first.

```powershell
.\Rebuild.ps1 -Target Quick
.\Rebuild.ps1 -Target Study
.\Rebuild.ps1 -Target Full
```

- **Quick** regenerates HTML offline from the existing JSON and poster with Node.js 20 or newer.
- **Study** regenerates the skin data, HTML, camera views, stick list and PDF. It requires Windows x64, Node.js, npm, Microsoft Edge, Python 3.12 and the Windows fonts Segoe UI, Georgia and Consolas.
- **Full** adds video encoding and a complete decode check of the MP4.

Study and Full use pinned versions in `work/package-lock.json` and `requirements.txt`. Their first run may download packages into a private build cache under the system temporary folder. Use `-CacheRoot` for a different local cache. No project drawings are sent to the package registries. The earlier solver experiment has optional requirements in `requirements-optimizer.txt` and is separate from the active design.

## Preserve a revision

Run `python Verify.py` for the study 01 baseline checks. Use `git status` and `git diff` to review changes. Commit the affected source files, notes and regenerated deliverables together. If the design changes, reconcile the checks in Verify.py and the printed quantities against the revised design. The tag retains the first version.

The working folder is on Google Drive. Let sync finish before switching computers. Work from one checkout at a time and keep a separate backup of the history. No GitHub remote is configured by this project.

**Review status.** The framing and cut layouts are planning studies. The rise, support design, connections, wall stability, concealed access and actual seat sightlines remain open. The model does not certify load capacity.

