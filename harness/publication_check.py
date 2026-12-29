#!/usr/bin/env python3
"""Check the publication snapshot without pretending historical commits are accessible."""
import hashlib, json, pathlib, sys
import book, inquiry, consequence, synthesis, dialectic

ROOT=book.ROOT

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def check():
    provenance=book.load("archive/publication-provenance.json")
    transforms={x["destination"]:x for x in provenance["transformations"]}
    errors=[]
    if not book.check(): errors.append("G1 failed")
    g=inquiry.graph()
    seen=set()
    latest={}
    historical_baselines=set()
    for r in inquiry.records():
        errors.extend(f"{r['id']}: {e}" for e in inquiry.validate(r,g,seen))
        seen.add(r["id"])
        historical_baselines.add(r["baseline_commit"])
        latest.update(r["changes"])
    for rel,old in latest.items():
        p=ROOT/rel
        if not p.is_file():
            errors.append("missing historical integration path: "+rel)
            continue
        actual=sha(p)
        if actual==old: continue
        t=transforms.get(rel)
        if not t or t["source_sha256"]!=old or t["candidate_sha256"]!=actual:
            errors.append("unexplained publication transformation: "+rel)
    for rel,t in transforms.items():
        p=ROOT/rel
        if not p.is_file() or sha(p)!=t["candidate_sha256"]:
            errors.append("publication transformation changed since export: "+rel)
    for name,module in (("consequence",consequence),("synthesis",synthesis)):
        overlay_ids=set()
        for p in sorted((ROOT/name/"cycles").glob("*.json")):
            r=json.loads(p.read_text())
            cid=r.get("cycle")
            if cid in overlay_ids or cid not in seen:
                errors.append(f"{name}: duplicate or missing inherited cycle {cid}")
            overlay_ids.add(cid)
            errors.extend(f"{name}/{cid}: {e}" for e in module.validate(r,g,book.read))
            historical_baselines.add(r["baseline_commit"])
        if not overlay_ids: errors.append("no "+name+" records")
    if not dialectic.check(): errors.append("dialectic checks failed")
    for message in errors: print("ERROR:",message)
    print(f"Public snapshot record checks: {'FAIL' if errors else 'PASS'} ({len(seen)} inquiry records)")
    print(f"{len(historical_baselines)} historical baseline identifiers preserved; their private Git objects are NOT independently verified by this check.")
    print("No semantic, novelty, historical provenance, agent independence, integration or release gate certified.")
    return not errors

if __name__=="__main__": sys.exit(0 if check() else 1)
