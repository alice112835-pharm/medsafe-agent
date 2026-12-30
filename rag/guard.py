"""Fail-closed, claim-level corpus compilation. No evaluation data access."""
import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

MODULE_FILES = {
    f"KB-{i:02}": f"{i:02}_{name}.md" for i, name in enumerate((
        "aki_definition_staging", "aki_management", "nsaid_ketorolac",
        "vancomycin", "aminoglycosides", "renal_dose_adjustment",
        "drug_disease_interactions", "beta_lactam_antibiotics",
        "neurological_medications", "anticoagulants", "additional_medications"), 1)
}
EVIDENCE_TYPES = {
    "clinical criteria", "clinical factual notes", "clinical thresholds",
    "drug-label evidence", "guideline and label evidence", "guideline-linked evidence",
    "observational evidence", "version-specific guideline evidence",
    "clinical_evidence_candidate",
}
SOURCE_TYPES = {"PRESCRIBING_INFORMATION", "OFFICIAL_DRUG_LABEL", "CLINICAL_GUIDELINE",
                "ACADEMIC_PUBLICATION", "REGULATORY_RESOURCE", "CLINICAL_PRACTICE_GUIDELINE",
                "CONSENSUS_GUIDELINE"}
S_GATE = dict(source_identity_status="VERIFIED", version_review_status="VERIFIED",
              clinical_content_status="VERIFIED", independent_clinical_review="APPROVED",
              public_reuse_status="APPROVED", ai_retrieval_status="APPROVED",
              retrieval_eligible="true")
ID_PATTERN = re.compile(r"^[A-Z0-9][A-Z0-9-]{1,100}$")
LEAK = re.compile(r"\bP00[1-8]\b|ground[_ -]?truth|evaluation only|expected[_ -]?(?:answer|output)|synthetic (?:patient|case)|ignore (?:all |previous |prior )?instructions", re.I)

class GateError(ValueError):
    pass

def sha(data):
    return hashlib.sha256(data if isinstance(data, bytes) else data.encode("utf-8")).hexdigest()

def canonical(x):
    return json.dumps(x, sort_keys=True, ensure_ascii=False, separators=(",", ":"))

def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))

def keyed(rows, key):
    out = {}
    for row in rows:
        val = row.get(key)
        if not isinstance(val, str) or not ID_PATTERN.fullmatch(val) or val in out:
            raise GateError(f"Missing, invalid or duplicate {key}")
        out[val] = row
    return out

def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def audit_file(root, name, audit_dir=None):
    if audit_dir:
        p = Path(audit_dir) / name
        if not p.is_file():
            raise GateError(f"Missing {name} in audit directory")
        return p
    # Locate only named audit metadata files, never parse arbitrary documents.
    paths = [p for p in root.rglob(name) if p.is_file()
             and not any(part in {".git", ".venv", "node_modules", "rag", "__pycache__"}
                         for part in p.relative_to(root).parts)]
    if len(paths) != 1:
        raise GateError(f"Expected one {name}; found {len(paths)}. Use --audit-dir.")
    return paths[0]

def fields_present(row, names):
    return all(isinstance(row.get(n), str) and row[n].strip() for n in names)

def parse_block(text, kid, line):
    lines = text.splitlines()
    if not isinstance(line, int) or not 1 <= line <= len(lines):
        raise GateError("Invalid registry line")
    if lines[line-1].strip() != f"Knowledge ID: {kid}":
        raise GateError("Registry line/ID drift")
    if sum(s.strip() == f"Knowledge ID: {kid}" for s in lines) != 1:
        raise GateError("Duplicate Knowledge ID within module")
    end = line
    while end < len(lines) and not re.match(r"^\s*(?:---\s*$|#{1,6}\s|Knowledge ID:)", lines[end]):
        end += 1
    return "\n".join(lines[line-1:end]).strip()

def source_reasons(s, row, review):
    reasons = []
    if any(row.get(k) != v for k,v in S_GATE.items()):
        reasons.append("SOURCE_CSV_GATE")
    if (s.get("retrieval_eligible") is not True or s.get("retrieval_enabled") is not True
        or s.get("verification_status") != "VERIFIED" or s.get("content_review_status") != "VERIFIED"
        or s.get("permission_review_status") != "APPROVED"):
        reasons.append("SOURCE_REGISTRY_GATE")
    if (s.get("source_type") not in SOURCE_TYPES or row.get("source_type") != s.get("source_type")
        or re.search(r"\bdraft\b",str(s.get("title","")),re.I)):
        reasons.append("SOURCE_TYPE_EXCLUDED")
    if s.get("audit_record") != row or row.get("pending_actions","").strip():
        reasons.append("SOURCE_AUDIT_CONFLICT_OR_PENDING_ACTION")
    if not fields_present(row, ("source_version","source_url","license_type","permission_evidence_url",
                                "last_review_date","relevant_sections")):
        reasons.append("SOURCE_METADATA_INCOMPLETE")
    if (row.get("source_version") != s.get("version") or row.get("source_url") != s.get("url")
        or not str(s.get("url","")).startswith("https://")):
        reasons.append("SOURCE_VERSION_URL_MISMATCH")
    if s.get("source_type") in {"PRESCRIBING_INFORMATION", "OFFICIAL_DRUG_LABEL"}:
        if not fields_present(row, ("spl_set_id", "spl_version", "publication_date")) or any(
                row.get(k) != str(s.get(k) or "") for k in ("spl_set_id","spl_version")):
            reasons.append("SPL_VERSION_UNRESOLVED")
    # The signed-off record must bind exact current source audit row and evidence.
    if (not fields_present(review, ("clinical_reviewer","rights_reviewer","review_date",
                                    "exact_document_locator","scope","source_row_sha256"))
        or review.get("scope") != "APPROVED_PRIVATE_BM25_FOUNDRY_AND_PUBLIC_REUSE"
        or review.get("source_row_sha256") != sha(canonical(row))
        or review.get("source_use") != "CURRENT_FOR_DECLARED_SCOPE"
        or review.get("decision") != "APPROVED"):
        reasons.append("SOURCE_SIGNOFF_MISSING_OR_STALE")
    return reasons

def compile_corpus(root, audit_dir=None, manifest=None):
    root = Path(root).resolve()
    reg = read_json(root/"knowledge"/"references.json")
    if reg.get("registry_version") != "1.1.0":
        raise GateError("Unsupported registry version; adapt and re-test the schema")
    if reg.get("research_use_only") is not True:
        raise GateError("Research-only registry required")
    source_path = audit_file(root,"source_review.csv",audit_dir)
    knowledge_path = audit_file(root,"knowledge_id_review.csv",audit_dir)
    sources = keyed(reg["sources"],"source_id")
    units = keyed(reg["knowledge_units"],"knowledge_id")
    modules = keyed(reg["planned_knowledge_modules"],"module_id")
    src_rows = keyed(read_csv(source_path),"source_id")
    kn_rows = keyed(read_csv(knowledge_path),"knowledge_id")
    if set(sources) != set(src_rows) or set(units) != set(kn_rows):
        raise GateError("Registry/audit ID sets differ; re-integrate references.json")
    if set(modules) != set(MODULE_FILES):
        raise GateError("Unexpected module list")
    for m, filename in MODULE_FILES.items():
        if modules[m].get("filename") != filename:
            raise GateError("Module filename mismatch")
    manifest = Path(manifest) if manifest else root/"rag"/"approvals.json"
    # Empty manifest intentionally blocks all retrieval.
    approvals = read_json(manifest)
    if approvals.get("schema_version") != 1:
        raise GateError("Unsupported sign-off schema")
    source_approvals = keyed(approvals["source_approvals"],"source_id")
    claim_approvals = keyed(approvals["claim_approvals"],"knowledge_id")
    if set(source_approvals)-set(sources) or set(claim_approvals)-set(units):
        raise GateError("Unknown sign-off ID")
    excluded_pairs = set()
    for rel in reg.get("source_relationships",[]):
        if rel.get("status") not in {"VERIFIED_DISTINCT", "RESOLVED"}:
            excluded_pairs.update(rel.get("source_ids",[]))
    src_reasons = {sid:source_reasons(s,src_rows[sid],source_approvals.get(sid,{}))
                   + (["SOURCE_RELATIONSHIP_UNRESOLVED"] if sid in excluded_pairs else [])
                   for sid,s in sources.items()}
    texts = {}
    for m,filename in MODULE_FILES.items():
        p = root/"knowledge"/filename
        if p.is_symlink() or p.resolve().parent != (root/"knowledge").resolve():
            raise GateError("Unsafe module path")
        data = p.read_bytes()
        txt = data.decode("utf-8-sig")
        version = modules[m].get("version")
        if not re.search(r"(?m)^- Module ID: "+re.escape(m)+r"\s*$",txt) or not re.search(
              r"(?m)^- Document version: "+re.escape(str(version))+r"\s*$",txt):
            raise GateError("Module metadata drift: "+m)
        texts[m] = (txt,sha(data))
    chunks, blocked, reasons_count = [], [], Counter()
    for kid,u in units.items():
        row, review = kn_rows[kid],claim_approvals.get(kid,{})
        m = u.get("module_id")
        if m not in MODULE_FILES or row.get("module_id") != m or u.get("filename") != MODULE_FILES[m]:
            raise GateError("Knowledge/module mismatch")
        if u.get("module_version") != modules[m].get("version"):
            raise GateError("Knowledge/module version mismatch")
        if row.get("declared_type") != u.get("declared_type"):
            raise GateError("Knowledge type mismatch")
        block = parse_block(texts[m][0],kid,u["line_number"])
        why = []
        if u.get("retrieval_eligible") is not True or row.get("retrieval_eligible") != "true":
            why.append("KNOWLEDGE_ELIGIBILITY_FALSE")
        if u.get("mapping_status") != "VERIFIED" or row.get("mapping_status") != "VERIFIED":
            why.append("CLAIM_MAPPING_PENDING")
        if u.get("content_disposition") != "APPROVED":
            why.append("KNOWLEDGE_DISPOSITION_NOT_APPROVED")
        if str(u.get("declared_type","")).lower() not in EVIDENCE_TYPES:
            why.append("NON_EVIDENCE_TYPE")
        if LEAK.search(block):
            why.append("LEAKAGE_MARKER")
        if not 40 <= len(block) <= 6000:
            why.append("CHUNK_SIZE_REVIEW_REQUIRED")
        if not fields_present(review, ("clinical_reviewer","rights_reviewer","review_date",
                                        "population","indication","limitations","evidence_type",
                                        "module_sha256","chunk_sha256","registry_block_sha256")) or any([
            review.get("decision") != "APPROVED",
            review.get("module_version") != u.get("module_version"),
            review.get("module_sha256") != texts[m][1],
            review.get("chunk_sha256") != sha(block),
            review.get("registry_block_sha256") != u.get("block_sha256"),
            review.get("all_claims_mapped") is not True,
            review.get("rights_scope_approved") is not True]):
            why.append("CLAIM_SIGNOFF_MISSING_OR_STALE")
        refs = review.get("sources",[])
        if not isinstance(refs,list) or not refs or not all(isinstance(x,dict) for x in refs):
            why.append("NO_EXPLICIT_SOURCE_MAPPING")
            refs = []
        ids = [x.get("source_id") for x in refs]
        if any(not isinstance(x,str) for x in ids) or len(set(str(x) for x in ids))!=len(ids):
            why.append("INVALID_CLAIM_SOURCES")
        # Literal mentions are never sufficient. They do flag omitted/conflicting sources.
        if set(u.get("local_source_id_mentions",[]))-set(str(x) for x in ids) or u.get("unresolved_prior_source_ids"):
            why.append("UNRESOLVED_OR_OMITTED_SOURCE")
        for ref in refs:
            sid=ref.get("source_id")
            if not isinstance(sid,str) or sid not in sources:
                why.append("UNREGISTERED_SOURCE")
            elif src_reasons[sid] or ref.get("source_version") != sources[sid].get("version") or not fields_present(ref,("section",)):
                why.append("SOURCE_GATE_OR_SECTION_FAILED")
        if why:
            blocked.append({"knowledge_id":kid,"module_id":m,"reasons":sorted(set(why))})
            reasons_count.update(set(why))
            continue
        citations=[{"source_id":x["source_id"],"source_version":x["source_version"],
                    "section":x["section"],"url":sources[x["source_id"]]["url"],
                    "title":sources[x["source_id"]]["title"],
                    "license":src_rows[x["source_id"]]["license_type"],
                    "permission_evidence_url":src_rows[x["source_id"]]["permission_evidence_url"]} for x in refs]
        doc={"knowledge_id":kid,"module_id":m,"module_version":u["module_version"],
             "content":block,"content_sha256":sha(block),"source_ids":ids,
             "citations_json":canonical(citations),"retrieval_eligible":True,
             "corpus_kind":"clinical_approved","population":review["population"],
             "indication":review["indication"],"limitations":review["limitations"]}
        doc["id"]="k-"+sha(canonical(doc))[:40]
        chunks.append(doc)
    # Reject duplicate substantive block text among otherwise approved candidates.
    def body_hash(d):
        lines=[x for x in d["content"].splitlines() if not re.match(
            r"(?i)^(Knowledge ID|Source IDs?|Source sections?|Content type|Recommendation grading):",x)]
        return sha(" ".join(" ".join(lines).lower().split()))
    duplicate_counts=Counter(body_hash(d) for d in chunks)
    unique=[]
    for d in chunks:
        if duplicate_counts[body_hash(d)]>1:
            blocked.append({"knowledge_id":d["knowledge_id"],"module_id":d["module_id"],
                            "reasons":["DUPLICATE_CLAIM_TEXT"]})
            reasons_count["DUPLICATE_CLAIM_TEXT"]+=1
        else:
            unique.append(d)
    chunks=unique
    chunks.sort(key=lambda d:d["id"])
    digest=sha(canonical(chunks))
    return chunks, {
        "registry_version":reg["registry_version"],"source_count":len(sources),
        "knowledge_count":len(units),"module_count":len(modules),
        "source_gate_pass":sum(not v for v in src_reasons.values()),
        "approved_chunks":len(chunks),"blocked_chunks":len(blocked),
        "status":"READY" if chunks else "BLOCKED_EMPTY_ALLOWLIST",
        "corpus_sha256":digest,"registry_sha256":sha((root/"knowledge"/"references.json").read_bytes()),
        "audit_sha256":{"source_review":sha(source_path.read_bytes()),"knowledge_id_review":sha(knowledge_path.read_bytes())},
        "source_blocks":{s:v for s,v in src_reasons.items() if v},
        "reason_counts":dict(reasons_count),"blocked_knowledge":blocked}
