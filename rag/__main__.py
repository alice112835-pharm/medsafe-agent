import argparse,json,sys
from pathlib import Path
from .guard import GateError,compile_corpus,read_json,read_csv,audit_file,parse_block,sha,canonical,MODULE_FILES
from .pipeline import run_case
from .retrieve import demo
from .azure import publish,schema

def main():
    p=argparse.ArgumentParser(description="MedSafe research RAG; defaults to offline")
    p.add_argument("--root",type=Path,default=Path.cwd(),help="Repository root")
    p.add_argument("--audit-dir",type=Path,help="Folder containing both audit CSV files")
    p.add_argument("--manifest",type=Path,help="Human sign-off manifest (default rag/approvals.json)")
    sub=p.add_subparsers(dest="command",required=True)
    audit=sub.add_parser("audit");audit.add_argument("--details",action="store_true")
    sub.add_parser("demo")
    sub.add_parser("schema")
    review=sub.add_parser("review-hashes",help="Print current hashes for human review; does NOT approve anything")
    review.add_argument("--knowledge-id",required=True)
    for name in ["case","batch"]:
        a=sub.add_parser(name)
        if name=="case": a.add_argument("--case",default="P003")
        a.add_argument("--hour",type=int,default=48)
        a.add_argument("--mode",choices=["A","B","C"],default="C")
        a.add_argument("--backend",choices=["local","azure"],default="local")
        a.add_argument("--llm",action="store_true",help="Explicitly call paid/usage-metered Foundry deployment")
        a.add_argument("--allow-cloud",action="store_true",help="Confirm cloud transfer and possible charges")
    a=sub.add_parser("publish");a.add_argument("--allow-cloud",action="store_true")
    u=sub.add_parser("ui");u.add_argument("--port",type=int,default=8765)
    args=p.parse_args()
    if args.command=="demo": result=demo()
    elif args.command=="schema": result=schema("medsafe-index-example")
    elif args.command=="review-hashes":
        reg=read_json(args.root/"knowledge"/"references.json")
        candidates=[u for u in reg["knowledge_units"] if u["knowledge_id"]==args.knowledge_id]
        if len(candidates)!=1: raise GateError("Knowledge ID not found or duplicate")
        u=candidates[0]
        if u["filename"]!=MODULE_FILES[u["module_id"]]: raise GateError("Module mismatch")
        path=args.root/"knowledge"/u["filename"]
        block=parse_block(path.read_text(encoding="utf-8-sig"),u["knowledge_id"],u["line_number"])
        rows=read_csv(audit_file(args.root,"source_review.csv",args.audit_dir))
        result={"knowledge_id":u["knowledge_id"],"module_id":u["module_id"],"module_version":u["module_version"],
                "module_sha256":sha(path.read_bytes()),"chunk_sha256":sha(block),
                "registry_block_sha256":u["block_sha256"],"literal_mentions_not_verified_mapping":u.get("local_source_id_mentions",[]),
                "source_row_sha256":{r["source_id"]:sha(canonical(r)) for r in rows},
                "status":"HASHES_ONLY_NOT_APPROVAL"}
    elif args.command=="audit":
        _,result=compile_corpus(args.root,args.audit_dir,args.manifest)
        if not args.details:
            result.pop("blocked_knowledge");result.pop("source_blocks")
    elif args.command=="ui":
        from .ui import serve
        serve(args.root,args.audit_dir,args.manifest,args.port);return
    elif args.command=="publish":
        if not args.allow_cloud: raise GateError("Use --allow-cloud only after Azure scope/cost approval")
        chunks,_=compile_corpus(args.root,args.audit_dir,args.manifest)
        result=publish(chunks)
    else:
        if (args.backend=="azure" or args.llm) and not args.allow_cloud:
            raise GateError("Explicit --allow-cloud required for network calls")
        ids=[args.case] if args.command=="case" else [f"P{i:03d}" for i in range(1,9)]
        runs=[run_case(args.root,x,args.hour,args.mode,args.backend,args.llm,args.audit_dir,args.manifest) for x in ids]
        result=runs[0] if args.command=="case" else {"research_only":True,"mode":args.mode,"runs":runs,
                    "clinical_performance_scored":False,"ground_truth_loaded":False}
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=="__main__":
    try: main()
    except (GateError,FileNotFoundError,KeyError,ValueError) as e:
        print("BLOCKED: "+str(e),file=sys.stderr)
        sys.exit(2)
