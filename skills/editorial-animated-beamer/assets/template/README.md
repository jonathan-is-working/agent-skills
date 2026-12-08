# Editorial Animated Slides

Self-contained 16:9 LaTeX Beamer starter with a warm paper, violet, and charcoal palette, vector TikZ diagrams, and click-by-click overlay reveals.

Copy the source files from this directory into your presentation folder, omitting `build/` (auxiliary LaTeX files can contain local machine paths). Edit `metadata.tex` for deck metadata and `content.tex` for slides. Palette tokens, margins, and shared styles live in `beamerthemeEditorial.sty`.

Compilation uses pdfLaTeX and Latin Modern. Install TeX Live with Beamer, TikZ, Booktabs, Latin Modern, and `latexmk`. Verification commands also require Poppler (`pdfinfo`, `pdftoppm`) and GNU Make.

```sh
make check
```

Open `build/main-animated.pdf` to present and `build/main.pdf` to share the static handout. In the animated PDF, advancing one page reveals the next overlay stage. The handout keeps one page per slide showing the final state.

For Overleaf, upload an archive of the `.tex` and `.sty` files at the root without `build/`, select `pdfLaTeX`, and set `main-animated.tex` or `main.tex` as the main document.

When adding reveals, keep layout geometry frozen using `overlayarea`, fixed-size boxes, or an explicit TikZ bounding box. Use `\uncover<2->{...}` for cumulative additions. For mutually exclusive states, specify the handout state explicitly (for example `\only<1|handout:0>{...}` followed by `\only<2|handout:1>{...}`).

Every reveal should match an oral step. Visually inspect both the animated PDF and the final handout after editing: `make check` rejects `Overfull` boxes, but visual inspection catches overlapping labels or clipped diagrams.

All sample metadata and measurements are fictional. Attribute sources and rights for any real visuals you add.
