# MedSafe Agent — Source Audit Report
STEP 9-5B-9E | 2026-12-07 | Research prototype

## Executive summary
47 source records, 26 original columns, 672 unique Knowledge IDs across 11 modules. All 47 sources and 672 IDs remain retrieval_eligible=false. Prior 9A–9D findings are carried forward, not re-certified. All independent clinical reviews remain pending. No Azure changes or live GitHub updates performed.

## Rights triage
| Tier | Count | Decision |
|---|---:|---|
| PRIORITY_CANDIDATE | 6 | Review exact passages and rights first |
| EXTERNAL_ONLY | 5 | No ingestion in current corpus |
| RESTRICTED_HOLD | 2 | NC/ND scope unresolved |
| THIRD_PARTY_HOLD | 21 | Manufacturer label rights unresolved |
| RIGHTS_PENDING | 13 | Source-specific permission unresolved |

Prior public reuse statuses: 7 approved (scoped), 4 restricted, 36 pending. AI retrieval: 2 restricted, 45 pending. These are inherited values, not new legal approvals.

## Priority candidates (not an approved corpus)
- FDA-GABAPENTINOID-RESP-2019 — agency-authored safety warning; verify exact passage and clinical scope.
- FDA-RENAL-PK-2024 — agency-authored regulatory guidance; not a bedside dosing guideline.
- NIDDK-EGFR-EQUATIONS-001 — formula applicability; recheck policy and freeze version.
- NIDDK-RENAL-DOSING-001 — CKD dosing context; recheck policy and freeze version.
- GABAPENTIN-MYOCLONUS-2023 — inherited CC BY finding; verify version and attribution; single case, not incidence estimate.
- QH-ANTICOAGULATION-2026 — inherited CC BY 4.0 finding; verify document-specific scope and clinical sections.

External only: FDA recap (derivative explanation), KDIGO draft, two NICE sources (inherited AI restriction), UKKA 2023 (historical version unresolved). Restricted hold: BMJ Triple Whammy and KDIGO CKD 2024. Other 34 sources held for rights verification.

## Knowledge inventory
knowledge_id_review.csv lists all literal ID declarations and source-ID mentions, not verified claim mappings. Three mechanically flagged priority candidates: NEU-GAB-MYOCLONUS-001, NEU-DDI-PD-001, AC-ENOX-UNSTABLE-001. Mixed-source or implicit references require manual review; the shortlist is not exhaustive. Formula and project rules remain outside evidence index. No clinical content exported to the candidate manifest.

## Findings and limitations
FDA general public-domain policy and NLM third-party exceptions checked; CC license terms and Azure data handling checked. NIDDK policy could not be reopened. No source-specific permissions newly approved. Earlier publication and clinical checks not independently repeated. Registry currently incomplete relative to 47 source IDs; reconcile in 9-5C. Public repository existing KB text was not cleared for copyright by this audit; review and remove any unlicensed protected expression. Exact current GitHub HEAD not independently checked. No independent clinician sign-off, legal opinion, or actual cloud configuration verification. Do not infer clinical validation from source audit coverage.

## Release decision
HOLD: zero eligible sources and chunks. Next: reconcile registry, map claims and rights, obtain independent clinical review, freeze approved corpus, then build and test index. See source_review_protocol.md for gates and policy URLs. No additional Azure costs incurred by this offline audit.
