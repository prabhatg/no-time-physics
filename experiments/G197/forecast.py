"""Topological propagation from public port instructions and observable short records."""
from collections import defaultdict
import cmath,json
from shared import *
def sensor(cal):
    # Sum the discrete convolution of two geometric waiting laws; return nonfiring pointer stocks.
    u,v=cal['advance0'],cal['advance1']
    def po(k):return sum((1-u)**j*u*(1-v)**(k-1-j) for j in range(k))
    return [(0 if age<1 else v*po(age-1),(1-u)**age,po(age)) for age in range(N+1)]
def propagate(n,cal,model):
    # Weighted sufficient states. At each collision transport joint Fourier moments and ledgers.
    # Key includes previous pad for visits, although repeated H is impossible on these routings.
    blank=np.zeros(len(COMP),complex);blank[:5]=1
    states={(1,2,init_gates(n),-1,0):blank}
    buckets=[];q=cal['swap']
    for t in range(1,N+1):
        fresh=defaultdict(lambda:np.zeros(len(COMP),complex))
        sums=defaultdict(lambda:np.zeros(len(COMP),complex))
        for (i,p,store,r,latch),v in states.items():
            other=store[i]
            for swap,prob in ((False,1-q),(True,q)):
                if swap:
                    new=other
                    buf=list(store);buf[i]=p
                    gates=tuple(buf) if model!='replenished' else store
                else:new=p;gates=store
                j=(i+new)%n;dp=abs(new-p);dE=(new**2-p**2)/2
                rr=t if r<0 and j==0 else r
                ll=latch or int(i==0 and dp>=3)
                a=cal['angle']+cal['per_impulse']*dp
                b=2*a+(.44 if model=='shift' and dp>=3 else 0)
                f=prob*v.copy();m=f[0]
                for idx,x in enumerate((a,b,b-a,b-2*a),1):f[idx]*=cmath.exp(1j*x)
                f[5]+=m*(j==0);f[6]=m*(rr>0);f[7]=m*ll
                for idx,x in ((8,max(dE,0)),(9,max(-dE,0)),(10,dE),(11,dE if model=='replenished' else 0),(12,dp>=3)):f[idx]+=m*x
                fresh[j,new,gates,rr,ll]+=f
                pad='H' if j==0 else ('B' if j==n//2 else 'D')
                sums[rr,pad,ll]+=f
        states=fresh;buckets.append(sums)
    return buckets
def run():
    from math import atan2
    rec=json.loads(Path('short-records.json').read_text())
    c={k:rec[k]['hits']/rec[k]['attempts'] for k in ('swap','eff','advance0','advance1')}
    def arg(tag):return atan2(rec[tag]['a_y'],rec[tag]['a_x'])
    c.update(angle=arg('rest'),per_impulse=arg('unit_kick')-arg('rest'))
    Path('fit.json').write_text(json.dumps(c,indent=2,sort_keys=True)+'\n')
    id=Path('id.txt').read_text().strip()
    rows=[]
    for case in setup(id)[1]:
        for route,n in ROUTES.items():
            spans=[n//2,1 if case=='braced' else n//2]
            rows+=readout(propagate(n,c,case),route,case,c,sensor(c),spans)
    dump('forecast.csv.gz',rows)
if __name__=='__main__':run()
