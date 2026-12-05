# Konsekvensutredning

**A report generator for Norwegian planning impact assessments.**

In Norwegian planning, a *konsekvensutredning* (KU) is the impact assessment that has to
accompany a proposal for new development. The report has a fixed structure: fifteen themes,
each assessed for *Konsekvenser* (consequences) and *Vurdering* (assessment). Producing one
means re-typing the same fifteen sections per case, pulling facts from maps and reports, and
keeping the formatting identical between cases.

This tool separates the three things that actually change:

- **state** - the case facts and the submitted proposal: journal post number, gårds- og
  bruksnummer, current land use and purpose, applicable plans
- **analyses** - one function per theme, each returning consequences and an assessment
- **document** - Word output assembled from the state and the analyses

![The generated document: the case overview table and the fifteen-theme assessment table](docs/generated-report.png)

*What `python main.py` produces today: the structure, the heading, both tables and their
formatting. Every assessment cell reads "Ikke vurdert" because the analyses are still
stubs - that is the seam the repo is about.*

## Status

Honest about where it is:

| Part | State |
|---|---|
| `state/init_state.py` | implemented — the fifteen themes in report order, as data |
| `word/` | implemented — document, headings, key/value table, the main table, cell shading |
| `analyses/` | **stubs** — fifteen modules, each `pass` |

So today it generates a correctly structured, empty report. The point of the repo is the
seam: replace a stub with a real analysis and the document fills itself in.

## Structure

```
main.py                        init state -> (analyses) -> document
constants.py                   input/output paths, output filename
state/init_state.py            the fifteen themes, in report order
analyses/<theme>.py            one function per theme
analyses/run_analyses.py       runs all of them, tolerates per-theme failure
word/word_utils.py             docx primitives: headings, tables, shading
word/create_filled_word_file.py  assembles and saves the document
```

## Design notes

- **One definition per theme.** The report order and titles live in exactly one place; adding
  a theme is one module and one line in the runner.
- **Failures are per theme.** `run_analyses` catches each analysis separately, prints which
  one failed, and continues. One broken analysis cannot take the whole report down.
- **The document layer has no GIS dependency.** Analyses may use PyQGIS or geopandas; the
  Word layer never does, so formatting can be tested on a machine without QGIS.
- **Data stays out of the repo.** `input/` and `output/` are paths in `constants.py`, not
  committed files.

## Run

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py
```

Output: `output/<case>_konsekvensutredning.docx`

## Next

- Implement the analyses against open data (Kartverket / Geonorge WFS layers)
- Per-municipality templates: heading styles and required sections differ
- Tests around the document layer — the table shape is the contract

## Tech

Python · python-docx

Norwegian terms are kept as-is: the report structure is statutory, so the vocabulary is the
specification.
