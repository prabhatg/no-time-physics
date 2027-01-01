"""Apply frozen comparisons. Reduced fluxes in survey units. No selection on flux."""
import json, numpy as np
from scipy.stats import t,nct,norm
from math import log,sqrt
R=[json.loads(s) for s in open('plates.jsonl')]
assert len({p for typ,i,p,*rest in R})==len(R)
cap=log(1.56/1.33)
print('conservative floor %.8f'%cap)
print('galaxies eligible-low eligible-high selected-line fits',*np.sum([v[3] for v in R],axis=0))
print('plate nlo nhi measured predicted raw-window contrast')
parts=[[],[]]
for typ,i,p,cnt,gs,L in R:
    if typ!='boss': continue
    if any(g[0]==0 or min(g[2],g[5],g[8])<=0 for g in gs):
        print('unusable',p)
        continue
    def result(g):
        nn,z,b,sb,b0,r,sr,r0,q=g
        return np.array([log(b/r),log(q/r),log(b0/r0)])
    row=result(gs[1])-result(gs[0])
    print(p,gs[0][0],gs[1][0],*['%.7f'%v for v in row])
    parts[i%2].append(row)
for name,rows in zip(['development','validation'],parts):
    m=len(rows)
    if m<4:
        print('underpowered',name,m)
        continue
    a,b,u=np.array(rows).T
    cut=t.ppf(.995,m-1)
    for tag,v in [('step',a),('residual',a-b),('window',u)]:
        s=v.std(ddof=1)/sqrt(m)
        mu=v.mean()
        print(name,tag,'mean SE CI99 %.7f %.7f %.7f %.7f'%(mu,s,mu-cut*s,mu+cut*s))
        if tag=='step':
            print('target %.7f to %.7f mean %.7f'%(min(b),max(b),b.mean()))
            print('floor two-sided p %.7g plug-in power %.7g'%(2*t.sf(abs(mu-cap)/s,m-1),nct.cdf(-cut,m-1,-cap/s)+nct.sf(cut,m-1,-cap/s)))
            print('log differential needed at upper CI %.7f'%(cap-mu-cut*s))
            loo=[np.delete(v,j).mean() for j in range(m)]
            print('leave one out %.7f %.7f'%(min(loo),max(loo)))
print('line sums by edge: number, weak, strong, weak SE, strong SE, null pull, step pull, step power at fitted null amplitude')
o,O,n,N=4960.295,5008.239,6549.86,6585.27
x=8208/sqrt(N/n)
for tag,rr in [('primary',[v for v in R if v[0]=='boss' and v[1]%2]),('pooled diagnostic',R)]:
    print(tag)
    if not rr:continue
    for k,(num,A,B,V,C,W) in enumerate(np.sum([v[5] for v in rr],axis=0)):
        if not num:
            print(k,'missing')
            continue
        f=[2.98,3.049,3.049,2.98][k]
        r=f/[x/o,1,x/n,1][k]
        def sd(y):return sqrt(W+V*y*y-2*y*C)
        def pull(y):return (B-y*A)/sd(y)
        amp=(A*(W-f*C)+B*(V*f-C))/sd(f)**2
        d=abs(amp*(r-f))/sd(r)
        q=norm.ppf(.995)
        print(k,int(num),*['%.5f'%v for v in [A,B,sqrt(V),sqrt(W),pull(f),pull(r),norm.cdf(-q+d)+norm.sf(q+d)]])
