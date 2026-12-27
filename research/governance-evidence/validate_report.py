#!/usr/bin/env python3
"""Stdlib-only validator for GOV-02 governance evidence reports. No network."""
import json, re, sys, copy
CLASSES={"VERIFIED_CLAIM","SCOPED_PROOF","DOCUMENTED","UNVERIFIED_ASSERTION","FICTIONAL_FIXTURE","UNKNOWN"}
def validate(r):
    errs=[]
    for k in ("report_id","slot","generated","sources","entries","limitations"):
        if k not in r: errs.append(f"missing {k}")
    if r.get("slot")!="GOV-02": errs.append("slot must be GOV-02")
    if not r.get("limitations"): errs.append("limitations must be non-empty")
    for e in r.get("entries",[]):
        cid=e.get("claim_id","?")
        if not re.fullmatch(r"GOV02-[0-9]{3}",cid or ""): errs.append(f"{cid}: bad claim_id")
        if e.get("class") not in CLASSES: errs.append(f"{cid}: bad class")
        if not (e.get("does_not_establish") or "").strip(): errs.append(f"{cid}: empty does_not_establish")
        ev=e.get("evidence") or {}
        if e.get("class")=="UNVERIFIED_ASSERTION" and e.get("status")=="passed" and not (ev.get("detail") or "").strip():
            errs.append(f"{cid}: unverified assertion cannot pass without evidence")
        if e.get("class") in ("VERIFIED_CLAIM","SCOPED_PROOF") and e.get("status")=="passed" and not (ev.get("detail") or "").strip():
            errs.append(f"{cid}: passed {e.get('class')} needs evidence detail")
        if e.get("class")=="SCOPED_PROOF" and not ev.get("assumptions"):
            errs.append(f"{cid}: SCOPED_PROOF needs assumptions")
    return errs
def self_test():
    base=json.load(open("example-report.json"))
    assert not validate(base), validate(base)
    print("positive: example-report.json PASS")
    cases=[]
    c=copy.deepcopy(base); c["entries"][2]["status"]="passed"; c["entries"][2]["evidence"]["detail"]=""; cases.append(("unverified-passed-no-evidence",c))
    c=copy.deepcopy(base); c["entries"].append({"claim_id":"GOV02-005","statement":"x","class":"SCOPED_PROOF","evidence":{"kind":"proof","detail":"checker ok"},"does_not_establish":"y","status":"passed"}); cases.append(("scoped-proof-no-assumptions",c))
    c=copy.deepcopy(base); c["entries"][0]["does_not_establish"]=""; cases.append(("empty-does-not-establish",c))
    for name,c in cases:
        errs=validate(c)
        assert errs, name+" was NOT rejected"
        print(f"negative control {name}: correctly rejected ({errs[0]})")
    print("SELF-TEST PASS")
if __name__=="__main__":
    if len(sys.argv)>1 and sys.argv[1]=="--self-test": self_test()
    elif len(sys.argv)>1:
        errs=validate(json.load(open(sys.argv[1])))
        print("PASS" if not errs else "\n".join(errs)); sys.exit(1 if errs else 0)
    else: print(__doc__); sys.exit(2)
