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

## CJFR author-guideline audit (verified 2026-12-15)

Source: https://cdnsciencepub.com/journal/cjfr/authors (directly read in browser; general CSP and CJFR-specific sections).

- Research articles: normally 6,000 words from Introduction through Discussion, 50 references, and an abstract no longer than 200 words. Count the revised manuscript after the new experiment is incorporated; journal may return excessive manuscripts before review.
- Single column, double line spacing, letter or A4 paper, page numbers and continuous line numbering. Abstract on second page after title page in ordinary manuscript structure; one paragraph, no citations. Keywords after abstract; Introduction, Materials and methods, Results, Discussion, then statements and references. Verify the review-specific title-page handling below before generating separate files.
- **Double-anonymous peer review applies to submissions after 2026-12-01.** Prepare appropriate blinded reviewer-facing materials and separate identifying information as required by the publisher. Check https://cdnsciencepub.com/authors-and-reviewers/submission-process#prepare-double-anon for precise rules (linked page was behind security verification during this audit). Pay particular attention to repository/Zenodo identifiers, named acknowledgements, CRediT/funding and self-citations; confirm the correct blinding procedure rather than removing evidence or inventing anonymous links.
- AI-assisted work: disclose every tool and model/version at submission. For manuscript language/drafting assistance, describe use in Acknowledgements; for AI use in research design, analysis, code, tables or figures, describe in Methods. Publisher encourages accompanying prompts and outputs as supplement; this is encouragement, not a stated mandate. Authors must verify outputs, attribution and accuracy. Original-data figures can be AI-assisted with disclosure; AI-created/altered photographs and illustrations are prohibited. Full policy linked at https://cdnsciencepub.com/about/policies/ai-policy (not independently retrieved in this audit). Inventory actual coding/research and writing tools, versions, purposes, and human checks with authors/dev agent; do not imply independent validation before it occurs.
- Supply CRediT author contributions, funding and competing-interest declarations, and data-availability statement including persistent identifier, repository, reuse conditions and link. Cite publicly available data in the bibliography as well as in text. Confirm author names, order, affiliations and corresponding email with authors.
- Harvard author–year citations, alphabetized unnumbered bibliography, DOIs and links when available. Confirm same-first-author sorting rules in bibliography output.
- Number displayed equations on the left and define all symbols consistently. Use SI units. Define abbreviations in abstract, body and figure captions independently; tables should be editable (verify LaTeX submission handling) and captions/notes self-contained. Map captions need source credits and applicable coordinate system and projection. Supplementary items numbered separately and cited in text; check supplementary-file designation/footnote requirements.
- Dryad deposit is optional; publisher offers CJFR authors free deposit through end of 2026. Existing Zenodo workflow remains appropriate subject to review anonymization and accurate final archive linkage.
- This verifies journal requirements only: current manuscript compliance, exact word count, full AI policy, double-anonymous packaging instructions, figure specifications and final build remain to be checked.
