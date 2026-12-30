"""Nonmedical fixture tests use temporary files; no test approvals reach the project."""
import csv, json, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
from rag.guard import (MODULE_FILES, S_GATE, compile_corpus, sha, canonical, parse_block, GateError)
from rag.retrieve import demo,bm25,FIXTURES
from rag.azure import publish,search
from rag.pipeline import validate_output,case_at,run_case

def dump(p,x): p.write_text(json.dumps(x),encoding="utf-8")
def cvs(p,rows):
    with p.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

class GuardTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.root=Path(self.tmp.name);(self.root/"knowledge").mkdir();(self.root/"rag").mkdir()
        self.addCleanup(self.tmp.cleanup)
        self.k=self.root/"knowledge";self.manifest=self.root/"rag"/"approvals.json"
        self.block="Knowledge ID: TEST-001\nSource ID: TEST-SRC\nContent type: Clinical factual notes\n\nFictional blue tokens unlock the fictional astronomy cabinet."
        modules=[]
        for m,f in MODULE_FILES.items():
            text=f"- Module ID: {m}\n- Document version: 1.0.0\n\n"+(self.block+"\n---\n" if m=="KB-01" else "")
            (self.k/f).write_text(text,encoding="utf-8")
            modules.append({"module_id":m,"filename":f,"version":"1.0.0"})
        self.row={**S_GATE,"source_id":"TEST-SRC","source_type":"REGULATORY_RESOURCE","source_version":"test-1",
                  "source_url":"https://example.test/fixture","license_type":"fiction",
                  "permission_evidence_url":"https://example.test/rights","last_review_date":"2000-01-01",
                  "relevant_sections":"1","pending_actions":""}
        self.source={"source_id":"TEST-SRC","title":"Fictional cabinet","source_type":"REGULATORY_RESOURCE",
                     "version":"test-1","url":self.row["source_url"],"retrieval_eligible":True,
                     "retrieval_enabled":True,"verification_status":"VERIFIED","content_review_status":"VERIFIED",
                     "permission_review_status":"APPROVED","audit_record":dict(self.row)}
        self.unit={"knowledge_id":"TEST-001","module_id":"KB-01","filename":MODULE_FILES["KB-01"],
              "module_version":"1.0.0","line_number":4,"declared_type":"Clinical factual notes",
              "retrieval_eligible":True,"mapping_status":"VERIFIED","content_disposition":"APPROVED",
              "local_source_id_mentions":["TEST-SRC"],"block_sha256":"legacy-test-hash"}
        self.kn={"knowledge_id":"TEST-001","module_id":"KB-01","declared_type":self.unit["declared_type"],
                 "retrieval_eligible":"true","mapping_status":"VERIFIED"}
        self.reg={"registry_version":"1.1.0","research_use_only":True,"sources":[self.source],
                  "knowledge_units":[self.unit],"planned_knowledge_modules":modules}
        self.ap={"schema_version":1,"source_approvals":[{"source_id":"TEST-SRC","clinical_reviewer":"fixture",
                   "rights_reviewer":"fixture","review_date":"2000-01-01","exact_document_locator":"fake test document",
                   "scope":"APPROVED_PRIVATE_BM25_FOUNDRY_AND_PUBLIC_REUSE","decision":"APPROVED",
                   "source_use":"CURRENT_FOR_DECLARED_SCOPE","source_row_sha256":sha(canonical(self.row))}],
            "claim_approvals":[{"knowledge_id":"TEST-001","clinical_reviewer":"fixture","rights_reviewer":"fixture",
                   "review_date":"2000-01-01","population":"fiction","indication":"fiction","limitations":"test only",
                   "evidence_type":"test","module_sha256":sha((self.k/MODULE_FILES["KB-01"]).read_bytes()),
                   "chunk_sha256":sha(self.block),"registry_block_sha256":self.unit["block_sha256"],
                   "decision":"APPROVED","module_version":"1.0.0","all_claims_mapped":True,"rights_scope_approved":True,
                   "sources":[{"source_id":"TEST-SRC","source_version":"test-1","section":"1"}]}]}
    def compile(self):
        dump(self.k/"references.json",self.reg);cvs(self.k/"source_review.csv",[self.row])
        cvs(self.k/"knowledge_id_review.csv",[self.kn]);dump(self.manifest,self.ap)
        return compile_corpus(self.root)
    def test_positive_gate_and_bm25(self):
        docs,report=self.compile()
        self.assertEqual(report["approved_chunks"],1)
        self.assertEqual(bm25(docs,"astronomy")[0]["knowledge_id"],"TEST-001")
    def test_unapproved_source(self):
        self.row["ai_retrieval_status"]="PENDING";self.assertFalse(self.compile()[0])
    def test_unknown_source(self):
        self.ap["claim_approvals"][0]["sources"][0]["source_id"]="UNKNOWN";self.assertFalse(self.compile()[0])
    def test_mixed_source(self):
        self.ap["claim_approvals"][0]["sources"].append({"source_id":"UNKNOWN","source_version":"1","section":"2"});self.assertFalse(self.compile()[0])
    def test_stale_version(self):
        self.source["version"]="new";self.assertFalse(self.compile()[0])
    def test_project_rule(self):
        self.unit["declared_type"]=self.kn["declared_type"]="Project rule";self.assertFalse(self.compile()[0])
    def test_duplicate_ids(self):
        self.reg["knowledge_units"].append(self.unit)
        with self.assertRaises(GateError):self.compile()
    def test_draft(self):
        self.source["source_type"]=self.row["source_type"]="PUBLIC_REVIEW_DRAFT";self.assertFalse(self.compile()[0])
    def test_drift(self):
        p=self.k/MODULE_FILES["KB-01"];p.write_text(p.read_text().replace("blue","pink"));self.assertFalse(self.compile()[0])
    def test_eval_leak(self):
        p=self.k/MODULE_FILES["KB-01"];p.write_text(p.read_text().replace("blue","P003"))
        a=self.ap["claim_approvals"][0];a["module_sha256"]=sha(p.read_bytes());a["chunk_sha256"]=sha(self.block.replace("blue","P003"))
        self.assertFalse(self.compile()[0])
    def test_empty_upload_no_network(self):
        with patch("rag.azure.request_json") as net:
            with self.assertRaises(GateError):publish([])
            net.assert_not_called()
    def test_fixture_cannot_upload(self):
        with self.assertRaises(GateError):publish(FIXTURES)
    def test_fiction_demo(self):
        self.assertEqual(demo()["retrieved"][0]["id"],"fixture-1")
    def test_unknown_citation(self):
        with self.assertRaises(GateError):validate_output({"observations":[],"claims":[{"text":"x","evidence_status":"RETRIEVED_PENDING_ENTAILMENT","knowledge_ids":["UNKNOWN"]}],"limitations":[]},[],"C")
    def test_azure_payload_and_tamper(self):
        docs,_=self.compile()
        with patch("rag.azure.endpoint",return_value="https://example.search.windows.net"),patch("rag.azure.secret",return_value="fake"),patch("rag.azure.request_json",return_value={"value":[{**docs[0],"@search.score":2}]}) as mock:
            self.assertEqual(search(docs,"astronomy")[0]["id"],docs[0]["id"])
            self.assertIn("retrieval_eligible eq true",mock.call_args.args[-1]["filter"])
            mock.return_value={"value":[{**docs[0],"content":"tampered","@search.score":2}]}
            with self.assertRaises(GateError):search(docs,"astronomy")

class RepositoryTests(unittest.TestCase):
    root=Path.cwd()
    @unittest.skipUnless((root/"data"/"synthetic_cases.json").is_file(),"requires project data")
    def test_cutoff(self):
        view=case_at(self.root,"P003",24)
        for field,t in [("lab_results","hour"),("vital_signs","hour"),("fluid_balance","end_hour"),("tdm_records","sample_hour"),("clinical_notes","hour")]:
            self.assertTrue(all(x[t]<=24 for x in view[field]))
        self.assertEqual(len(case_at(self.root,"P003",48,"A")["lab_results"]),1)
    @unittest.skipUnless((root/"knowledge"/"references.json").is_file(),"requires registry")
    def test_empty_case_no_model(self):
        docs,_=compile_corpus(self.root)
        if docs:self.skipTest("approval state changed")
        with patch("rag.azure.generate") as model,patch("rag.azure.search") as searcher:
            out=run_case(self.root,"P003",48,"C","azure",True)
            self.assertEqual(out["reason"],"BLOCKED_EMPTY_ALLOWLIST")
            model.assert_not_called();searcher.assert_not_called()

if __name__=="__main__": unittest.main()
