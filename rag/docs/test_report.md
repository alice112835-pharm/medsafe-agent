# Engineering verification (2026-12-30)

Scope: repository archive commit 48e999bf5a8bba14d7d4824ce853722b2eb3a26f plus saved cumulative audit files and references.json v1.1.0. Not current live checkout. No source rights or clinical judgments changed.

- 17/17 Python unittest tests passed on reconstructed repository.
- 47 source entries and 672 Knowledge IDs matched both registries and the module index; 11 knowledge modules checked.
- Zero source gates passed; 0 approved clinical chunks, 672 blocked.
- Eight synthetic case C runs returned INSUFFICIENT_EVIDENCE / BLOCKED_EMPTY_ALLOWLIST with no model call.
- Fictional Orion library BM25 test returned matching fictional chunk first; never Azure-indexable.
- Local HTTP dashboard and /audit, /case, /demo endpoints returned status 200. Browser layout not independently rendered here.
- Azure response matching and upload blocking tested with mocked calls. Actual Search resource, Foundry deployment, live token billing, remote index/query and generated clinical response were not tested.
- No real patient data, evaluation or ground-truth content was used for inference or indexing.
- Tests do not establish clinical correctness, data licensing, actual clinical RAG efficacy or external generalization.

Reproduce from repo root: python -m unittest discover -s rag/tests -v
