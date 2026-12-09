"""Evaluate predeclared optical-network cycle closures and the path-error alternative."""
import csv
import json
from collections import defaultdict, deque
from decimal import Decimal as D, getcontext
from pathlib import Path

import numpy as np
from scipy.stats import chi2

getcontext().prec=65
def table(name):
    with Path(name).open() as f:
        return list(csv.DictReader(f))

rows=table("ratios.csv")
m=len(rows)
u=np.array([float(r["fractional_u"])*1e18 for r in rows])
exact=[D(r["ratio"]) for r in rows]
logs=[v.ln() for v in exact]
quant=np.array([float(D(10)**v.as_tuple().exponent/(2*v))*1e18 for v in exact])
rho=np.eye(m)
for r in table("correlation.csv"):
    i,j=int(r["left"])-1,int(r["right"])-1
    rho[i,j]=rho[j,i]=float(r["rho"])
cov=rho*np.outer(u,u)
bounded=np.full((m,m),0.0005)
# Cross-technique entries omitted by the paper have reported magnitude <0.01.
bounded[:12,12:]=0.01;bounded[12:,:12]=0.01;np.fill_diagonal(bounded,0)
adj=defaultdict(list);trees=[];hold=[];cycles=[]
for i,r in enumerate(rows):
    source,dest=r['numerator'],r['denominator']
    # An edge pointing from numerator to denominator represents log(numerator / denominator).
    q=deque([(source,[])])
    seen={source}
    route=None
    while q:
        node,trail=q.popleft()
        if node==dest:
            route=trail
            break
        for other,e,sign in adj[node]:
            if other not in seen:
                q.append((other,trail+[(e,sign)]));seen.add(other)
    if route is None:
        trees.append(i)
        adj[source].append((dest,i,1));adj[dest].append((source,i,-1))
    else:
        c=np.zeros(m,dtype=int);c[i]=1
        for e,sign in route: c[e]=-sign
        cycles.append(c);hold.append(i)
C=np.stack(cycles)
def closure(coeff):
    signed_log=sum(int(c)*v for c,v in zip(coeff,logs))
    product=D(1)
    for c,v in zip(coeff,exact):
        if c: product*=v**int(c)
    assert abs(signed_log-product.ln())<D('1e-60')
    return float(signed_log*D('1e18'))
y=np.array([closure(c) for c in C]);V=C@cov@C.T;diag=np.diag(V)**.5
def statistic(residual,v):
    lam=np.linalg.eigvalsh(v)
    if np.min(lam)<=0: return {"min_eigenvalue":float(min(lam)),"status":"nonpositive"}
    q=float(residual@np.linalg.solve(v,residual))
    return dict(chi2=q,df=len(residual),p=float(chi2.sf(q,len(residual))),min_eigenvalue=float(lam[0]),condition=float(lam[-1]/lam[0]))
fault=np.zeros(len(y));fault[0]=1000.
fields=['heldout','tree_forecast_edges','observed_log_closure_1e18','candidate','rival','shared_1sigma','diagonal_1sigma','signed_z_observed_minus_candidate','published_ratio_rounding_bound','sigma_upper_rho_rounding']
with open("cycles.csv","w") as f:
    out=csv.DictWriter(f,fieldnames=fields,lineterminator="\n");out.writeheader()
    for i,c,d,s,alt in zip(hold,C,y,diag,fault):
        w=abs(c)*u
        out.writerow(dict(zip(fields,(i+1,' '.join(f'{-c[e]*(e+1):+d}' for e in trees if c[e]),f'{d:.9f}',0,alt,f'{s:.9f}',f'{np.linalg.norm(w):.9f}',f'{d/s:.9f}',f'{abs(c)@quant:.9f}',f'{(s*s+w@bounded@w)**.5:.9f}'))))
# Diagnostic GLS fits independent nodal log frequencies; evaluate with a decimal baseline
# per node supplied by the training tree so double precision only handles small residuals.
vertices=sorted(adj); A=np.zeros((m,len(vertices)))
for i,r in enumerate(rows):
    A[i,vertices.index(r['numerator'])]=1;A[i,vertices.index(r['denominator'])]=-1
assert np.all(C@A==0)
raw=np.zeros(m);raw[hold]=y
def gls(r):
    L=np.linalg.cholesky(cov);a=np.linalg.solve(L,A[:,1:]);d=np.linalg.solve(L,r)
    beta=np.linalg.lstsq(a,d,rcond=None)[0];res=d-a@beta
    return float(res@res)
primary=statistic(y,V)
if "chi2" in primary: assert abs(primary['chi2']-gls(raw))<1e-6
# Post-scoring diagnostics flag laboratories/routes identified by the source authors.
pairs=[]
for i in range(m):
    for j in range(i):
        a,b=rows[i],rows[j]
        if (a['numerator'],a['denominator'])!=(b['numerator'],b['denominator']):continue
        c=np.zeros(m,dtype=int);c[i]=1;c[j]=-1
        d=closure(c);s=float((c@cov@c)**.5)
        pairs.append(dict(rows=[j+1,i+1],closure=d,sigma=s,z=d/s))
data=dict(clocks=len(vertices),measurements=m,tree=[i+1 for i in trees],holdouts=len(hold),rank=int(np.linalg.matrix_rank(C)),model=primary,rival=statistic(y-fault,V),diagonal=statistic(y,C@np.diag(u*u)@C.T),gls=gls(raw),pair_diagnostics=pairs,max_abs_z=float(np.max(np.abs(y/diag))),marginals_over_two=int(sum(abs(y/diag)>2)),largest_heldout=1+hold[int(np.argmax(abs(y/diag)))],unit="1e-18 log-frequency ratio")
Path("result.json").write_text(json.dumps(data,indent=2,sort_keys=True)+"\n")
print(json.dumps(data))
alt_u=np.array([float(D(int(r["uncertainty_last_digits"]))*D(10)**v.as_tuple().exponent/v*D('1e18')) for r,v in zip(rows,exact)])
data["parentheses_uncertainty_sensitivity"]=statistic(y,C@(rho*np.outer(alt_u,alt_u))@C.T)
data["max_abs_difference_q_parentheses"]=abs(primary["chi2"]-data["parentheses_uncertainty_sensitivity"]["chi2"])
data["min_eigenvalue_of_published_rho"]=float(np.linalg.eigvalsh(rho)[0])
Path("result.json").write_text(json.dumps(data,indent=2,sort_keys=True)+"\n")
