# CJFR submission candidate — final editorial gate

Canonical source: root manuscript.tex; blinded draft and editor-only title page in this directory. The reviewer source is an intentionally separate derived copy. If the canonical source changes, regenerate the reviewer draft and title page before submission; do not edit independent versions in Overleaf. This folder is not yet an upload-ready package.

## Scientific gate

- v0.2.0-rc1 release tag and recorded DOI 10.5281/zenodo.25268482 confirmed in GitHub release/closeout; public DOI landing page could not be independently opened in this session. Check record creators, title, license, downloadable content and both archive DOIs before submission; add formal data/software bibliography citations using verified archive metadata. Do not guess creators or archive title. The original v0.1.3 remains preserved.
- The final title is deliberately model-specific. No new experiments or changes to the archived campaign. Near-optimality is a conditional model result, not a climate-error tolerance. The 32.7 MtCO2 maximum discrepancy for TSA16 is approximately 53% of the low/high objective contrast, which compares different objective functions, not the ranking of two schedules. The 79.6 MtCO2 TSA24 terminal discrepancy and unknown differential errors remain material. Corrected curves were NOT reoptimized. If authors want precise harvest prescriptions or robustness to alternative carbon representations, this is a scientific blocker requiring more work; otherwise the narrowed conditional sensitivity study can proceed to author review.
- Leskinen et al. (2018), DOI 10.36333/fs07: primary report p. 11 verified (433 estimates from 51 studies, mean 1.2, 95% -0.7 to 5.1, mostly construction, ecosystem carbon omitted). Corrected missing author Tobias Stern. The cited numerical claims were checked against the archived records and coding agent's audit; no independent model rerun in this session.
- AI research and writing disclosures separated. GPT-6.2 used in this final revision; confirm earlier ChatGPT versions, OpenCode model(s), other tools, actual roles, and human verification. Do not claim AI policy compliance until authors verify the full policy and actual usage.

## Build from repository root (dev environment)

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error manuscript.tex
latexmk -pdf -interaction=nonstopmode -halt-on-error -jobname=reviewer submission/reviewer.tex
latexmk -pdf -interaction=nonstopmode -halt-on-error -jobname=title-page submission/title-page.tex
pdfinfo reviewer.pdf
pdftotext -layout reviewer.pdf reviewer.txt
# Inspect all pages, especially map, framework, dense multi-panel figures, tables and equations.
# Check log and bibliography for unresolved citations/refs, overfull boxes and file/version warnings.
# Check reviewer.pdf metadata, figure/map credits/embedded author names, author identifiers, and accidental hyperlinks.
```

Do not upload the repository or the unblinded LaTeX master as the anonymous reviewer file. The generated reviewer source omits the named author block, funding, CRediT and direct study archive URLs. Normal third-person self-citations are retained (CSP publisher guidance: https://blog.cdnsciencepub.com/understanding-double-anonymous-peer-review/). The manuscript's specific review-access and source-file rules still need confirmation at https://cdnsciencepub.com/authors-and-reviewers/submission-process#prepare-double-anon; no fabricated anonymous data link. Provide full identifying metadata and direct archive links privately to the editor. Check whether the journal requires an actual anonymous data-access link, separate supplementary files, or additional title-page fields. Confirm map basemap credits and projection and identify any personal names/logos within figures. If LaTeX sources are required, package only anonymized source and necessary figures/bibliography (inspect bibliography including unused entries and file metadata first), not git history.

## PI approval checklist

- [ ] Confirm corresponding author email, author order, affiliations, CRediT, NSERC grant, competing interests, all AI tools/model versions and roles.
- [ ] Review the narrowed title and inference; explicitly accept that error propagation through the optimization remains unresolved.
- [ ] Verify the two public Zenodo records, archive bibliography citations and reviewer data access under current publisher rules.
- [ ] Run final exact builds above and inspect PDFs. Previous compilation predates integrated findings and new formatting. This session cannot clone GitHub or obtain binary figure files into its local TeX environment; no claim of final compile or visual inspection.
- [ ] Confirm main text <=6000 words, abstract <=200, references normally <=50 using final build; review double spacing and line numbering, figures/tables and full author instructions. Confirm title page/editor-only uploads and cover letter.
- [ ] All authors approve; confirm exclusivity and no undisclosed competing interests. Merge manuscript PR #21 only after approval and then pull into Overleaf. No direct edits to live Overleaf or main were made in this pass.
