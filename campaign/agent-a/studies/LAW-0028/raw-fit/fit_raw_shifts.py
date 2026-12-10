#!/usr/bin/env python3
"""Independent weighted straight-line fits to the raw EMM shift records."""
from collections import defaultdict
import hashlib
import json
import math
import pathlib
import sys

EXPECTED = "82d64470a9f633d5545a62836aab9fda1f158c108c6c9fc793da48068a92404b"

def fit(rows):
    s=sum(1/u**2 for x,y,u in rows)
    sx=sum(x/u**2 for x,y,u in rows)
    sy=sum(y/u**2 for x,y,u in rows)
    sxx=sum(x*x/u**2 for x,y,u in rows)
    sxy=sum(x*y/u**2 for x,y,u in rows)
    det=s*sxx-sx*sx
    b=(sxx*sy-sx*sxy)/det
    m=(s*sxy-sx*sy)/det
    vb=sxx/det; vm=s/det; cb=-sx/det
    root=-b/m
    db=-1/m; dm=b/m**2
    variance=db*db*vb+dm*dm*vm+2*db*dm*cb
    chi2=sum(((y-b-m*x)/u)**2 for x,y,u in rows)
    return root,math.sqrt(variance),m,b,chi2,len(rows)-2

def extract(path):
    raw=pathlib.Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest()!=EXPECTED:
        raise SystemExit("source checksum mismatch")
    groups=defaultdict(list)
    for line in raw.decode().splitlines():
        if not line or line.startswith("#"): continue
        i,x,_,y,u=line.split()
        groups[int(i)].append((float(x),float(y),float(u)))
    out=[]
    for i in range(1,8):
        root,u,m,b,chi2,dof=fit(groups[i])
        out.append({"measurement_id":i,"root_mhz":root,"root_stat_mhz":u,
                    "slope_hz_per_mhz":m,"intercept_hz":b,"chi2":chi2,"dof":dof,
                    "points":len(groups[i])})
    return {"method":"independent WLS of shift_Hz = intercept + slope*drive_MHz",
            "rows":out,"source_sha256":EXPECTED}

if __name__=="__main__":
    print(json.dumps(extract(sys.argv[1]),sort_keys=True,indent=2))
