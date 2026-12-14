# Judgment Atlas

[Review desk](https://harsh23kashyap.github.io/judgment-atlas/) · [Findings](FINDINGS.md) · [Fixed analysis plan](PROTOCOL.md)

Compare how the same participants judged a change in a security requirement, while keeping blank ratings visible. The application produces a review memo, not a security certificate.

This is a released-data reanalysis of Hibshi, Breaux and Broomell, *Assessment of Risk Perception in Security Requirements Composition*, IEEE RE 2015. It reproduces a bounded part of the analysis and adds missing-cell completion bounds. No new participants were recruited.

## What the released data support

The local additive random-intercept likelihood-ratio statistics are 142.17525 and 20.44022. They round to the paper's 142.2 and 20.4. Six ML/REML fits agree with independent coefficient and likelihood references. The current release still differs from the paper and archived example in row counts and some numerical details; those differences remain in the findings.

For the first survey, the public-versus-employer-network inadequacy contrast is between 41.62 and 44.51 percentage points over all allowed completions of blank ratings. Its direction stays positive in that finite cohort. The second survey's corresponding bounds span −30.17 to 68.10 points and permit either direction. The separate complete-pair bootstrap does not repair missingness; its second-survey [0,0] interval is degenerate.

These are historical perceptions, not measured exploitability or current configuration advice. The 2015 SSL and password wording belongs to the original instrument. The Gaussian numerical-rating model also has limits for ordinal categories.

## Reproduce

Use Python 3.12 and Node 24. The dependency versions are pinned in requirements.txt.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python verify_release.py
node check_browser_math.mjs
python3 -m http.server 4641 --directory site
```

The verifier downloads fresh copies of the two publicly linked CSVs into a temporary workspace and requires their frozen SHA256 hashes. It checks eight frozen source files, reproduces the analyses and runs the independent checks. Counts, finite-cohort bounds and bootstrap intervals must match exactly; numerical model comparisons use a declared 1e-6 portability tolerance. Saved observations remain unchanged.

The original source files are not included in this repository. `acquire.py` can retrieve them for a separate local run. It stops if a source hash changes; it does not silently accept a revised dataset. To regenerate the aggregate application projection after acquiring the same inputs:

```sh
.venv/bin/python acquire.py
.venv/bin/python build_application.py
node check_browser_math.mjs
```

The fixed protocol describes the model and bounds. The first complete outputs are retained separately from later bootstrap checks and the matched-transition application projection. The plan was written after an initial source preview, so no outcome-blind preregistration claim is made.

## Prepare a review

Choose a threat, transaction, historical password wording and timer, then compare a network with the employer-network reference. The desk shows observed category counts, unknown cells, matched responses and the range allowed by those unknowns. Hypothetical endpoint assignments are illustrations, not invented responses. Some compositions have no released participants; the application preserves that gap.

Record your assumptions, save the comparison to a browser-local list and download a Markdown memo or JSON evidence. Notes stay on the device. The memo contains the source hash and interpretation limits. No participant ID or original row is served by the website.

The numerical browser check covers all 48 matched matrices, all 64 cell margins, and all whole-survey bound endpoints. Native UI checks and manual coverage gaps are recorded separately; arithmetic verification does not establish spoken screen-reader usability.

## Sources and terms

[Author-linked study files](https://www.cs.cmu.edu/~hhibshi/RE15Data/) · [Paper](https://www.cs.cmu.edu/~hhibshi/pdf/HBB15.pdf) · [Source notes](SOURCE_NOTES.md)

Authored code and aggregate analysis are released under MIT. Original participant files, the instrument document and the paper are not relicensed or redistributed. The project implies no affiliation or endorsement by the authors.
