"""Local reference BM25 and isolated nonmedical engineering fixture."""
import math
import re
from collections import Counter

def tokens(text):
    return re.findall(r"[a-z0-9]+|[\u3400-\u9fff]",text.lower())

def bm25(chunks, query, top=5):
    q=set(tokens(query))
    if not q or not chunks:
        return []
    docs=[Counter(tokens(d["content"])) for d in chunks]
    n=len(docs)
    avg=sum(sum(d.values()) for d in docs)/n or 1
    df={t:sum(t in d for d in docs) for t in q}
    ranks=[]
    for chunk,doc in zip(chunks,docs):
        score=0
        size=sum(doc.values())
        for t in q:
            f=doc[t]
            if f:
                score+=math.log(1+(n-df[t]+0.5)/(df[t]+0.5))*f*2.2/(f+1.2*(0.25+0.75*size/avg))
        if score>0:
            ranks.append((score,chunk))
    return [{**d,"score":round(s,6)} for s,d in sorted(ranks,key=lambda x:(-x[0],x[1]["id"]))[:top]]

# Hand-authored toy facts. Never a clinical corpus, never sent to Azure.
FIXTURES=[
    {"id":"fixture-1","content":"In the fictional Orion library, blue tokens unlock the astronomy cabinet.","source_id":"FICTION-1"},
    {"id":"fixture-2","content":"In the fictional Orion library, green tokens unlock the botany cabinet.","source_id":"FICTION-2"},
    {"id":"fixture-3","content":"The fictional Orion library closes at seven on Thursdays.","source_id":"FICTION-3"}
]
def demo():
    query="blue tokens astronomy cabinet"
    hits=bm25(FIXTURES,query,2)
    return {"status":"NONCLINICAL_FIXTURE_ONLY","query":query,
            "retrieved":hits,
            "extractive_demo":hits[0]["content"] if hits else None,
            "generator":"deterministic extractive fixture, NOT an LLM",
            "azure_upload_allowed":False}
