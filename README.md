# MACI Project Report

This repository contains the LaTeX final-year project report for **Multi Agentic Collaborative Infrastructure for LLM Based Code Generation, Verification, Bug Detection, Repair and Optimization**. It is the report source, not the application source code. The application repository is [Code-Gen-Verf-Opt](https://github.com/immad-khan/Code-Gen-Verf-Opt).

## Build the report

### Prerequisites

- TeX Live (including `latexmk`, `pdflatex`, TikZ/PGF, `texlive-latex-extra`, and `texlive-bibtex-extra`)
- Biber
- The files referenced under `figures/`

On Debian/Ubuntu, the main dependencies can be installed with:

```sh
sudo apt-get update
sudo apt-get install -y latexmk biber texlive-latex-recommended \
  texlive-latex-extra texlive-bibtex-extra
```

Build from the repository root:

```sh
latexmk -pdf -use-biber -halt-on-error -file-line-error main.tex
```

The output is `main.pdf`. Re-run the same command after edits; `latexmk` runs LaTeX and Biber as needed to update cross-references and citations. Remove generated files with `latexmk -C`.

## Source map

- `main.tex`: document assembly, PRISMA flow values, and shared report settings.
- `preamble.tex`: packages, typography, bibliography configuration, and reusable LaTeX commands.
- `frontmatter/`: title page, approval, declaration, acknowledgements, and executive summary.
- `chapters/chapter1.tex`–`chapter6.tex`: report chapters.
- `chapters/01_converted_from_docx.tex`: supplementary manually formatted references; it is **not** a second Chapter 1.
- `appendix/appendix.tex`: appendix content.
- `references.bib`: BibLaTeX entries used by the report.
- `figures/`: university logo, original project schedule, and report diagrams. `figures/chapter4/` stores each generated diagram as an SVG source, vector PDF for LaTeX, and PNG preview.
- `scripts/render_report_diagrams.py`: source for the report's architecture, sequence, workflow, and data diagrams.
- `scripts/render_diagram_exports.mjs` and `scripts/diagram_renderer/`: pinned PDF / PNG export toolchain.

## Report diagrams

The architecture, system-sequence, workflow, and persistence diagrams were redrawn against `immad-khan/Code-Gen-Verf-Opt` (reviewed at revision `19dda3e`). Their component and data labels were checked against `Backend/Program.cs`, `Backend/Data/Entities/`, `Backend/Data/AppDbContext.cs`, `Maci.ExperimentRunner/Storage/SqliteExperimentStorage.cs`, `src/`, and `tivr/`. The diagrams use white backgrounds and a consistent monochrome style; the workflow remains black and white.

Regenerate the SVG sources and exports from the repository root:

```sh
python scripts/render_report_diagrams.py
npm ci --prefix scripts/diagram_renderer
node scripts/render_diagram_exports.mjs
```

Unrelated restaurant, school, e-commerce, and generic sample-system diagrams are excluded from the report. The UI chapter is text-only because no verifiable UI screenshots were supplied; it does not present mockups as real screenshots.

## Evidence and review counts

The report's review chapter records 1,578 full-text reports sought and 48 included studies. Its PRISMA flow assumes all sought reports were retrieved and assessed; the 1,530 excluded count is derived from that assumption. A reason-by-reason full-text exclusion tally was not available. Do not interpret the derived totals as independently audited screening data. The report also explicitly distinguishes verification calibration and prototype functionality from live-model effectiveness results.

## Which documentation is authoritative?

This repository is authoritative for the **report text and its LaTeX build**. For implementation, runtime configuration, tests, and benchmark execution, use the application repository's `README`/`readme1.md`, `PROJECT_STRUCTURE.md`, and `BENCHMARKS.md`; `BENCHMARKS.md` is the canonical benchmark procedure. Those documents describe the application and must not be treated as build instructions for this report repository.
