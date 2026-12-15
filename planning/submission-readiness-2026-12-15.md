# CJFR pre-submission revision plan — 2026-12-15

Baseline: merge c497b2a; both original branch tips preserved. Work on a separate branch until Overleaf synchronization is acknowledged. No force pushes, branch deletions, or untracked replacement of results.

## P0 — correctness (submission blockers)
- Rewrite HWP equations with distinct inflow and stock, end-of-period convention, exact decay and one tC→tCO2 conversion; match accounting.py v0.1.3. State HWP initial stock, solid-only credit, 0.425 effective conversion and objective telescoping.
- Define climate optimality as undiscounted cumulative modeled net CO2 over specified horizon, not temperature/radiative forcing. Define decision identifiability conditional on tested model and parameter domain.
- Reconcile even-flow first-period reference with implementation; verify ws3 constraint semantics. Clarify fixed 120-year curve compilation versus variable harvest ages.
- Correct prior literature (Hennigar includes HWP/substitution, Neilson HWP); confirm primary sources and distinguish contribution from precedence. Add relevant contemporary literature only after verification.
- Correct numerical descriptions against archived records: df midpoint relative to observed range, interpolation, broad transition, clipped literature domain, low Canadian basket samples only df=0.5, TSA16 zero/negligible harvest, six configurations including baseline, period-1 versus period-0 stocks; check flux units and stock objective status.
- Explain inventory provenance (2025 instance vs earlier study) only to extent verified; identify missing provenance explicitly.
- Separate accounting identity from external validation; qualify managed-stand residual and no-harvest comparison; do not imply exact underlying carbon curves. State limitations on substitution additionality, market leakage, decarbonization, time horizon, fixed allocation and terminal stock.

## P1 — exposition and evidence
- Move Canadian end-use comparison to Results, include all five units and scenario extrema (not CIs); avoid implying entire empirical parameter interval sampled. Clarify TSA16 zero boundary.
- Retain title argument but avoid formal statistical identifiability claim; use transition rather than flip where appropriate. Revise abstract, intro, discussion and conclusion consistently.
- Copy-edit grammar, acronyms, species nomenclature, references, stray placeholders, citation and figure labels, URLs and units; fix table labels. Confirm CJFR requirements and corresponding author without inventing contact information.
- Synchronize author order and release citation in computational repo README; distinguish archived v0.1.3 and provenance versions; add published ws3 citation after verification. Check supplement readiness and AI disclosure against actual verification.

## P2 — additional computational checks (separate from prose)
- Near-optimal ranges: for each TSA at selected half-lives (30,100) and df (0.5, transition midpoint rounded to grid, 2.2), solve baseline then min/max utilized volume subject to objective within 0.1%, 1%, 5% of |f*|; also report absolute tCO2 tolerance and relative-to-initial-carbon sensitivity. Check exact-optimal degeneracy, solver status, objective consistency, feasible ordering, unchanged constraints, and reproducible provenance. Report no invented results; consider absolute objective tolerance near zero. Implement/test in computational repo separate branch.
- Managed landscape replay: isolate residual by cohort and disturbance timing, verify curve registration, track area and stocks before/after harvest, quantify errors relative to objective differences; test multiple units and scenarios. Do not claim completed validation until independently checked. Decide whether new data release and manuscript update are justified.
- Consider targeted horizon/terminal-stock sensitivity beyond existing six configurations only if needed; no expansion of full grid by default.

## P3 — release gate
- Verify changed source against implementation and archived records; compile final merged source, inspect rendered figures/tables and warnings, audit all citations and journal requirements, verify repository/Zenodo links and supplement.
- Keep manuscript changes in reviewable commits. Merge only after verification and synchronization; no simultaneous independent edits to live Overleaf and GitHub. User to acknowledge Overleaf UI merge recovery where needed.
- Record unresolved tasks honestly; do not present manuscript as submission-ready until blockers addressed.
