"""Explicit opt-in Azure REST clients. No SDK or embedding requirement."""
import json
import os
import re
from urllib.parse import urlsplit
from urllib.request import Request, build_opener, HTTPRedirectHandler
from urllib.error import HTTPError, URLError
from .guard import GateError, canonical, sha
from .retrieve import tokens

API="2025-09-01"

def endpoint(var,suffixes):
    value=os.environ.get(var,"").rstrip("/")
    u=urlsplit(value)
    if u.scheme!="https" or not u.hostname or not any(u.hostname.endswith(s) for s in suffixes) or u.path or u.query or u.fragment or u.username or u.password or u.port:
        raise GateError(f"Configure {var} as a resource HTTPS endpoint")
    return value

def secret(var):
    v=os.environ.get(var,"")
    if not v:
        raise GateError(f"Set {var} locally, never commit it")
    return v

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        return None

def request_json(method,url,key,body=None):
    payload=None if body is None else canonical(body).encode()
    req=Request(url,data=payload,method=method,headers={"api-key":key,"Content-Type":"application/json"})
    try:
        with build_opener(NoRedirect()).open(req,timeout=45) as response:
            return json.loads(response.read().decode())
    except HTTPError as e:
        raise GateError(f"Azure HTTP {e.code}; inspect resource/permissions/API version in portal (response body suppressed)") from None
    except (URLError,TimeoutError,ValueError):
        raise GateError("Azure request failed; no fallback to unapproved content") from None

def index_name(chunks):
    return "medsafe-"+sha(canonical(chunks))[:20]

def schema(name):
    fields=[]
    for key,typ,searchable,filterable in [
        ("id","Edm.String",False,True),("knowledge_id","Edm.String",False,True),
        ("module_id","Edm.String",False,True),("module_version","Edm.String",False,True),
        ("content","Edm.String",True,False),("content_sha256","Edm.String",False,True),
        ("source_ids","Collection(Edm.String)",False,True),("citations_json","Edm.String",False,False),
        ("retrieval_eligible","Edm.Boolean",False,True),("corpus_kind","Edm.String",False,True),
        ("population","Edm.String",False,False),("indication","Edm.String",False,False),
        ("limitations","Edm.String",False,False)]:
        d={"name":key,"type":typ,"searchable":searchable,"filterable":filterable,"retrievable":True}
        if key=="id": d["key"]=True
        if key=="content": d["analyzer"]="standard.lucene"
        fields.append(d)
    return {"name":name,"fields":fields,"similarity":{"@odata.type":"#Microsoft.Azure.Search.BM25Similarity"}}

def check_chunks(chunks):
    if not chunks:
        raise GateError("BLOCKED_EMPTY_ALLOWLIST: no Azure call")
    if any(d.get("corpus_kind")!="clinical_approved" or d.get("retrieval_eligible") is not True for d in chunks):
        raise GateError("Nonclinical or unapproved content refused")

def publish(chunks):
    check_chunks(chunks)
    base=endpoint("AZURE_SEARCH_ENDPOINT",(".search.windows.net",))
    key=secret("AZURE_SEARCH_ADMIN_KEY")
    name=index_name(chunks)
    # Create only; no overwrite or deletion of an existing index.
    request_json("POST",f"{base}/indexes?api-version={API}",key,schema(name))
    for start in range(0,len(chunks),100):
        batch=[{"@search.action":"upload",**d} for d in chunks[start:start+100]]
        result=request_json("POST",f"{base}/indexes/{name}/docs/index?api-version={API}",key,{"value":batch})
        receipts=result.get("value",[])
        if {r.get("key") for r in receipts} != {r["id"] for r in batch} or not all(r.get("status") is True for r in receipts):
            raise GateError("Partial upload: do not use this index; inspect/remove manually")
    return {"index_name":name,"uploaded":len(chunks),"corpus_sha256":sha(canonical(chunks)),
            "status":"UPLOAD_ACKNOWLEDGED_VERIFY_QUERY_AFTER_INDEXING"}

def search(chunks,query,top=5):
    check_chunks(chunks)
    q=" ".join(dict.fromkeys(tokens(query)))
    if not q: return []
    base=endpoint("AZURE_SEARCH_ENDPOINT",(".search.windows.net",))
    key=secret("AZURE_SEARCH_QUERY_KEY")
    name=index_name(chunks)
    body={"search":q,"searchFields":"content","queryType":"simple","top":top,
          "filter":"retrieval_eligible eq true and corpus_kind eq 'clinical_approved'"}
    response=request_json("POST",f"{base}/indexes/{name}/docs/search?api-version={API}",key,body)
    local={d["id"]:d for d in chunks}
    hits=[]
    for d in response.get("value",[]):
        original=local.get(d.get("id"))
        # Never pass the remote text into the model unless the full record matches.
        if original is None or any(d.get(k)!=v for k,v in original.items()):
            raise GateError("Azure hit differs from current local allowlist; stop and reconcile")
        if float(d.get("@search.score",0))>0:
            hits.append({**original,"score":float(d["@search.score"])})
    return hits

def generate(messages):
    base=endpoint("AZURE_OPENAI_ENDPOINT",(".openai.azure.com",".services.ai.azure.com",".cognitiveservices.azure.com"))
    key=secret("AZURE_OPENAI_API_KEY")
    deployment=secret("AZURE_OPENAI_DEPLOYMENT")
    r=request_json("POST",base+"/openai/v1/chat/completions",key,
        {"model":deployment,"messages":messages,"max_completion_tokens":1500,
         "response_format":{"type":"json_object"}})
    try:
        c=r["choices"][0]
        if c.get("finish_reason")!="stop":
            raise ValueError
        return json.loads(c["message"]["content"]),r.get("model",deployment)
    except (KeyError,IndexError,TypeError,ValueError):
        raise GateError("Model did not return a complete JSON object") from None
