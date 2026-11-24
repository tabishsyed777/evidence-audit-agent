"""Evidence Audit Agent domain retrieval and answer rules."""
NAME = '12-evidence-audit-agent'

import re
from common import norm,require
FIELDS=("topic","revision","value")

def validate(rows):
    for r in rows:
        require(re.fullmatch(r"[a-zA-Z0-9._-]+",r["revision"]),"invalid revision")
        require(all(c not in r["topic"]+r["value"] for c in "@="),"reserved claim delimiter")

def solve(rows,q):
    m=re.fullmatch(r"audit ([^=@]+?) = ([^=@]+?) @ ([a-z0-9._-]+)",q)
    if not m: return
    topic,claim,revision=m.groups()
    ev=sorted((r for r in rows if norm(r["topic"])==topic and norm(r["revision"])==revision),key=lambda r:r["id"])
    if not ev: return
    values={norm(r["value"]) for r in ev}
    if len(values)>1: verdict="conflicting evidence"
    elif claim in values: verdict="supported"
    else: verdict="contradicted"
    return verdict,ev,"revision-scoped evidence audit"
