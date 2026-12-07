# STEP 9-5D — Clinical coverage audit

Research use only. EVALUATION ONLY — NEVER INDEX.

## Provenance

Repository ZIP 48e999bf5a8bba14d7d4824ce853722b2eb3a26f plus 9E and 9C artifacts; not a live checkout. Ground truth read only for evaluation scope; no expected answer codes copied. No external source verification or independent clinical review.

## Method

Manual topic selection against existing KB IDs, with programmatic ID and local source mention checks. PRESENT means topic-level content exists, not clinically correct or sufficient for individual dosing. PARTIAL means a material limitation identified. Candidate sources are proposed associations, not verified citations. Local mentions are literal strings within a block, not entailment. Drug rows count medication records; clinical denominator excludes drug rows. Equal weight per requirement; no performance metric.

## Case summary

| Case | Drug | Clinical present | Partial | Local source mentions / all rows | Verified / ready |
|---|---:|---:|---:|---:|---:|
| P001 | 2/2 | 5/7 | 2 | 6/9 | 0 / 0 |
| P002 | 2/2 | 7/7 | 0 | 6/9 | 0 / 0 |
| P003 | 3/3 | 9/9 | 0 | 6/12 | 0 / 0 |
| P004 | 1/1 | 5/5 | 0 | 2/6 | 0 / 0 |
| P005 | 2/2 | 5/7 | 2 | 6/9 | 0 / 0 |
| P006 | 2/2 | 7/7 | 0 | 8/9 | 0 / 0 |
| P007 | 4/4 | 8/11 | 3 | 9/15 | 0 / 0 |
| P008 | 2/2 | 6/7 | 1 | 8/9 | 0 / 0 |

## Priority gaps

P0: all source and knowledge gates remain closed; resolve exact versions, permissions, claim mapping and independent review. P0: validate deterministic AKI calculations, urine interval resolution, sampling timestamps and nonsteady-state renal estimates outside RAG. P1: indication-specific endocarditis synergy and ampicillin dosing; acute HF congestion/perfusion and hyperkalemia guidance; anticoagulation indication and morphine formulation. P1: cefepime/gabapentin overlapping neurotoxicity and vancomycin AUC limitations. P2: broaden drug coverage only after current cases are reviewed.

## Leakage controls

Store these three files under evaluation/coverage/ (not knowledge/). Never index case IDs, audit matrices, ground truth, case-specific conclusions or evaluation outputs. Do not tune on these eight development cases and claim external validation. No changes to source files, registry, prompt or Azure.

## Limitations

This is a topic-level audit, not exhaustive claim-by-claim mapping or a clinical safety validation. Candidate source relationships need human verification. No new external evidence was retrieved. Missing data are not necessarily missing knowledge. Exact patient-specific doses are not established.
