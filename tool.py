# Created and owned by Shoukhin.
"""Offline recovery-point freshness gate for backup inventories."""
import argparse,json

def uint(x):
    if type(x) is not int or not 0<=x<=2**63-1:raise ValueError("invalid timestamp or age")
    return x
def ident(x):
    if not isinstance(x,str) or not x.strip() or len(x)>128:raise ValueError("invalid dataset ID")
    return x
def audit(d):
    if not isinstance(d,dict):raise ValueError("object required")
    now=uint(d.get("as_of"));ds=d.get("datasets");bs=d.get("backups")
    if not isinstance(ds,list) or not 1<=len(ds)<=10000 or not isinstance(bs,list) or len(bs)>100000:
        raise ValueError("invalid inventories")
    limits={};latest={};ignored={}
    for x in ds:
        if not isinstance(x,dict):raise ValueError("invalid dataset")
        i=ident(x.get("id"))
        if i in limits:raise ValueError("duplicate dataset")
        limits[i]=uint(x.get("max_age_seconds"));ignored[i]=0
    for x in bs:
        if not isinstance(x,dict):raise ValueError("invalid backup")
        i=ident(x.get("dataset"));a=uint(x.get("captured_at"));b=uint(x.get("completed_at"));v=x.get("verified")
        if i not in limits or a>b or b>now or type(v) is not bool:raise ValueError("invalid backup observation")
        if not v:ignored[i]+=1;continue
        if i not in latest or (a,b)>latest[i]:latest[i]=(a,b)
    rows=[]
    for i,limit in sorted(limits.items()):
        point=latest.get(i);age=now-point[0] if point else None
        rows.append({"id":i,"max_age_seconds":limit,"captured_at":point[0] if point else None,
                     "completed_at":point[1] if point else None,"age_seconds":age,
                     "unverified_observations":ignored[i],"status":"missing" if point is None else "within_objective" if age<=limit else "stale"})
    return {"as_of":now,"datasets":rows,"passed":all(x["status"]=="within_objective" for x in rows)}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("file");a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:r=audit(json.load(f))
        print(json.dumps(r,indent=2));return 0 if r["passed"] else 1
    except (OSError,ValueError):p.error("invalid recovery-point inventory")
if __name__=="__main__":raise SystemExit(main())
