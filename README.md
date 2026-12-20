# MACI Project Report

This repository contains the LaTeX final-year project report for **Multi Agentic Collaborative Infrastructure for LLM Based Code Generation, Verification, Bug Detection, Repair and Optimization**. It is the report source, not the application source code. The application repository is [Code-Gen-Verf-Opt](https://github.com/immad-khan/Code-Gen-Verf-Opt).

## Build the report

### Prerequisites

- TeX Live (including `latexmk`, `pdflatex`, TikZ/PGF, `texlive-latex-extra`, and `texlive-bibtex-extra`)
- Biber
- The files in `figures/` and the root-level `CS_FYP_Template__Research.pdf`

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
- `figures/`: report illustrations and screenshots.

## Evidence and review counts

The report's review chapter records 1,578 full-text reports sought and 48 included studies. Its PRISMA flow assumes all sought reports were retrieved and assessed; the 1,530 excluded count is derived from that assumption. A reason-by-reason full-text exclusion tally was not available. Do not interpret the derived totals as independently audited screening data. The report also explicitly distinguishes verification calibration and prototype functionality from live-model effectiveness results.

## Which documentation is authoritative?

This repository is authoritative for the **report text and its LaTeX build**. For implementation, runtime configuration, tests, and benchmark execution, use the application repository's `README`/`readme1.md`, `PROJECT_STRUCTURE.md`, and `BENCHMARKS.md`; `BENCHMARKS.md` is the canonical benchmark procedure. Those documents describe the application and must not be treated as build instructions for this report repository.
