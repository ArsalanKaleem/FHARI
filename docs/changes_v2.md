# Manuscript v2: changes log

v1 (`docs/paper/NatHaz_manuscript.docx`, Natural Hazards format) is kept unchanged. v2 targets the
**European Journal of Geography (EJG, EUROGEO)**, using the researcher's template
`EJG Template 2026_1.docx` (2026-10-23). Every change below records what changed, why, and old and new
values. No number is changed in the text without regenerating it with `32_audit_numbers.py`.

## Step 1: integrity checks (2026-10-23, before any text edit)

| # | Item | Finding | Action for v2 |
|---|---|---|---|
| 1 | Table 3: coverage and isolation rows identical for x_B (0.020, 0.020 to 0.021) and achievable gain (63,536) | **Genuine, not a copy error.** For x_B, x_ens and all 50 draw optima, the coverage-optimised and isolation-optimised greedy select the same 20 links, and on every draw the 60-min coverage gain equals the isolation reduction (e.g. x_A cov60-optimised: 33,890 = 33,890 people). All achievable coverage gain therefore comes from reconnecting isolated villages; no candidate link moves a delayed village across 60 min. Objectives diverge only for x_A (8 of 20 links differ): under layer A, inflated times put villages just beyond 60 min, and coverage targeting spends links on them. | Keep both rows; add a table note and one explanatory paragraph (mechanism of the 0.469 vs 0.088 difference). |
| 2 | 29,646 / 63,536 = 0.467 vs headline 0.469 | **Different population weights, not rounding.** Headline share (pre-registered) uses 2 km buffer weights: 0.4691. Absolute counts use deduplicated weights; their ratio is 0.4666. | State that the share uses buffer weights and absolute counts use deduplicated people; do not juxtapose them as a division. |
| 3 | Section 4.4: isolation ratio "1.09 to 1.64" across closure rules vs base 1.06 and 2025 1.00 | **Wrong measure quoted.** 1.09 to 1.64 is the A7 K=0 ratio of all isolated people, including villages isolated even on normal roads. The H2 definition (newly isolated, 1 km rule, `a2_masks_h1h2.csv`) gives **1.00 to 1.41** across 2 events x 9 closure rules. | Replace with 1.00 to 1.41 (new audit key), naming the measure. |
| 4 | 741 villages with no mapped road vs 741 unlocated facilities | **Confirmed coincidence.** 741 villages have snap distance > 1 km (share 0.1436 of 5,159 = 741.0, matching `check4_snapping.csv`); separately 1,357 register facilities - 616 geocoded = 741 unlocated. | Note in audit log; no text change. |

## Published RHAI paper (read 2026-10-23)

Kaleem A (2026) International Journal of Advanced Research 3(5):1606-1624, published 8 September 2026,
DOI https://doi.org/10.5281/zenodo.22828857 (DOI printed in the PDF; not shown on the article web page).
- **No conflict with Paper A.** The paper reports 17 villages (0.3 %) with marginally longer times under
  Scenario B and attributes them to "non-deterministic OpenStreetMap graph retrieval between runs rather than
  to the facility layer". Paper A's shared-graph rerun reduces these to 0, which confirms that explanation.
- Nuance for Paper A (not RHAI): on the shared graph, layer-A times change in 443 villages; for the 14-village
  Dadu cluster the 2026 Geofabrik check indicates RHAI's published A times are closer to reality. No
  correction note for RHAI appears necessary; the researcher decides.
- Headline numbers in the published paper (2,725 / 3,308 facilities; median 14.3 vs 7.1 min; 2.01x; 6.95 M vs
  0.68 M beyond 30 min; 84 % satellite consistency) match Paper A's A0 reproduction.

## Step 2: post hoc robustness (2026-10-23) - deviations from the pre-registration

Each item is **post hoc, not pre-registered**, and must appear in the manuscript's deviation table. Numbers are
audit keys `posthoc.*` (`results/tables/a7_posthoc_robustness.csv`). Headline for comparison: regret of x_A
(cov60, K = 20) 0.469 (0.464 to 0.474); x_B 0.020; EVPI 24.6 people.

| Deviation | Why | Result | Headline changed? |
|---|---|---|---|
| D-PH1 Split-sample regret and EVPI (choose ensemble allocation on one half of the draws, evaluate on the other) | Check that EVPI is not an in-sample artefact | x_A 0.466 / 0.472; x_B 0.021 / 0.020; same 20 links chosen from either half; out-of-sample EVPI = in-sample (49.1 / 0.0) | No |
| D-PH2 No-match odds x0.5 and x2: regret and EVPI (ensembles existed; A7 not previously run on them) | Sensitivity of H5 to the unvalidated P(no match) | x_A 0.469 / 0.462; x_B 0.020 / 0.020; EVPI 0 / 0 | No |
| D-PH3 Desert-margin closures (Khairpur, Sukkur, Ghotki) treated as open | Radar false detections there (Dynamic World check) | Identical to base; no chosen link lies in these districts | No |
| On hold | Adversarial ensembles (uniform placement; no no-match mass); leave-one-district-out | Not run (researcher's decision) | - |

Text implication (not yet applied): EVPI should be described as resting on one of 50 draws, with the ensemble
allocation stable across halves of the draws.

## Step 3: manuscript v2 built (2026-10-23)

Files: `docs/paper_v2/manuscript_v2.docx` / `.pdf` (14 pages, 7,152 words by Word, including tables and
references), `docs/paper_v2/supplement_v2.docx` / `.pdf` (3 pages). Text: `38_paper_text_ejg.py` (audit keys only);
layout: `39_build_ejg_docx.py`, which fills the researcher's EJG template file (styles, page setup, header and
footer from the journal file; template reviewer comments removed). v1 files unchanged.

| Change | Why | Old | New |
|---|---|---|---|
| Journal format | Target is EJG | Natural Hazards: decimal headings, author-year Springer style, "Fig. n" | EJG template styles; Introduction / Literature Review / Materials and Methods / Results / Discussion / Conclusions; APA 7; "Figure n."; highlights; back matter; Appendix A |
| Abstract | Prompt section 3; EJG limit | 220 words, base value first | 237 words; closure-rule range 0.045 to 0.631 before base 0.469; "assigns probabilistic locations to"; "under our ensemble"; interval described as variation across ensemble draws |
| RHAI citation | Published 2026-09-08 | "unpublished work by the authors" | Kaleem (2026), Int J Adv Res 3(5), 1606-1624, DOI 10.5281/zenodo.22828857 |
| Overlap statement | Prompt section 3 | none | Section 3.3: layers and 2.01 factor from Kaleem (2026), no figures or tables reproduced, new contribution is the flood-conditioned decision analysis |
| 17 slower villages | RHAI read | "artefact of the two snapshots" | Kaleem (2026) attribution to non-deterministic retrieval quoted; common snapshot confirms it |
| Table 3 identical rows | Integrity check 1 | no explanation | Paragraph and table note: same links for both objectives under x_B, x_ens and all 50 draw optima; 8 of 20 links differ for x_A |
| Weights wording | Integrity check 2 | "29,646 of 63,536 people" next to 0.469 | Shares use buffer weights; absolute values use people counted once and do not divide into the share |
| Isolation ratio range | Integrity check 3 | 1.09 to 1.64 (wrong measure) | 1.00 to 1.41 (newly isolated, 1 km rule, both events, nine rules; new keys `h2.rangeH2_*`) |
| Unplaced per draw | Prompt section 2 | not stated | about 514 of 741 unplaced per draw (`a4.unplaced_per_draw`) |
| Post hoc robustness | Prompt section 2 | none | Section 3.8, Section 4.6, Table 5, Appendix A Table A1; labelled post hoc |
| H4 | Prompt section 3 | Main hypothesis, contribution, Table 5, Fig. 5 | Exploratory; one paragraph in Section 4.7 with wide interval and dominant population feature; full methods, Table S1 and Figure S1 in the supplement; removed from contributions |
| Matcher | Prompt section 3 | Brier given as an improvement | "modest component"; top-1 no better than rule; Brier 0.218 vs 0.326 leaves much uncertainty |
| Petricola sentence | Prompt section 3; reference check | "changed flood access estimates ... by about 300,000 people" | "differed by about 300,000 inhabitants losing access ..., a discrepancy the authors linked to incomplete road mapping" |
| Khan sentence | Reference check | "left most facilities ... beyond 5 km of a district centre" | abstract figures: 0.6 % of segments, 84.8 % of Sindh facilities at 5 km |
| Peeta et al. (2010) | Reference check (Crossref) | cited as "Salman et al. 2010" | first author Peeta; volume, issue, pages added |
| DRR implications | Prompt section 3 | none | Section 5.4: data governance, where to resolve the rest (per-district ranking left to future work: approximation failed), when open data suffice |
| Conclusions | Prompt section 3 | direct claims | hedged ("in our setting", "under our ensemble", caveat sentence) |
| Pre-registration timing | Prompt section 5; honesty | "pre-registered before any result" | adds hash and states there is no third-party time stamp before the analysis (first public commit 2026-10-22) |
| Literature search table | Prompt section 3 | none | Supplementary Table S2; the ten logged queries re-run on 2026-10-23 |
| AI statement | Prompt section 6 | in Methods | back matter "Use of Generative AI", marked as draft pending EUROGEO policy check |

## Items the author must confirm before submission

1. Author block (name, affiliation, ORCID, e-mail) copied from Kaleem (2026); the template's author icons still need
   your ORCID / Google Scholar links (template reviewer comment).
2. Funding, Acknowledgments, Conflicts of Interest statements (placeholders in back matter).
3. AI-use statement: check against EUROGEO's current policy (their site blocked automated access); edit as needed.
4. Data sharing: whether any register-derived facility names/coordinates may be released (currently: not released).
5. Pre-registration deposit: upload `docs/prereg_A7_2026-10-20.md` with the commit hash to OSF or Zenodo and add the
   DOI; the text already states there is no third-party time stamp from before the analysis.
6. Zenodo DOI for data and code.
7. EJG guidelines (unverified: word limit 5,000-10,000 incl. everything per search summaries, older page 7,500;
   keywords 3-6 vs template 3-10; fees). Manuscript: 7,155 words by Word; 6 keywords.
8. "European dimension" fit (encouraged, not required); cover letter has a placeholder.
9. Voice: the paper is single-authored but uses "we"; change to "I" if you prefer.
10. Suggested reviewers and submission metadata.
