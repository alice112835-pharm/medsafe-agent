# Human review and approval — never auto-approve

The empty approvals.json is deliberate. This workflow is an engineering gate, not a legal opinion or clinical certification. Keep personally identifying reviewer details in a private review ledger; use authorized reviewer identifiers in public project records. The gate checks record consistency rather than authenticating identity.

1. Independently review exact source version and clinical claims, rights for public reuse and private Azure BM25 processing followed by Foundry prompt transfer, retention/logging and output. Resolve duplicates/draft or historical versions; archive version locator privately. Respect existing protocol.
2. After real approval, update the exact CSV source row: identity/version/content VERIFIED; independent_clinical_review/public_reuse_status/ai_retrieval_status APPROVED; retrieval_eligible true; exact version and HTTPS URL, sections, license evidence, review date, no pending_actions. Product label additionally requires SPL Set ID, SPL version and date. Update references.json source with matching version/url/spl, verification_status VERIFIED, content_review_status VERIFIED, permission_review_status APPROVED, retrieval_enabled/retrieval_eligible true, and exact audit_record copy of CSV row. Resolve pending source_relationships with actual reviewed metadata (not just a status flip). Excluded sources never pass.
3. For each genuinely approved Knowledge ID, match every material claim to exact verified source section, population, indication, limits, evidence type and permission. No project rule, example, formula, governance or source metadata. Update that ID's review CSV and references.json with mapping_status VERIFIED, retrieval_eligible true (CSV string / JSON bool), and registry content_disposition APPROVED. Do not renumber or rewrite original IDs. Include required source mapping; literal mentions alone are not enough.
4. Run `python -m rag review-hashes --knowledge-id YOUR-ID` after the final edits. It prints current fingerprints, **not approval**. The current module hash changes after any modification; re-review affected chunk(s) before publishing.
5. Complete the matching objects in approvals.json only after independent approval. Source and claim objects have the following shape (placeholders below are documentation, not records to paste as approvals).

Source keys:
- source_id, clinical_reviewer, rights_reviewer, review_date, exact_document_locator
- source_row_sha256 (from review-hashes, matching current CSV row)
- decision: APPROVED; source_use: CURRENT_FOR_DECLARED_SCOPE
- scope: APPROVED_PRIVATE_BM25_FOUNDRY_AND_PUBLIC_REUSE

Claim keys:
- knowledge_id, clinical_reviewer, rights_reviewer, review_date
- module_version, module_sha256, chunk_sha256, registry_block_sha256
- population, indication, limitations, evidence_type
- decision: APPROVED; all_claims_mapped: true; rights_scope_approved: true
- sources: array of objects each with source_id, source_version and section

6. Run full audit and tests. Use `audit --details` only locally for blocked IDs. When approved_chunks >0, inspect selected chunks in a local case (no model), then explicitly authorize the cloud workflow when all policy gates are met. Clinical validation remains separate. Retain Git version, hashes and review dates. Removing a sign-off immediately excludes the chunk from the rebuilt allowlist; revoke/delete old Azure indexes separately.

Do not edit source protocol or eligibility to satisfy a test. All tests construct isolated fictitious temporary records and never modify these files.
