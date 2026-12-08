from math import exp
import numpy as np
from scipy.linalg import expm
from counter import GATE, generator,plot,rates,require,save


def counted(n,d):
    # Given a fixed number of rate-one attempts, resolve actual accepted exchanges.
    cap=164
    dp=np.zeros((n+1,cap+1))
    dp[0,0]=1
    weight=exp(-d)
    first=np.zeros(cap+1)
    for j in range(1,cap+1):
        nxt=np.zeros_like(dp)
        nxt[-1]=dp[-1]
        for x in range(n):
            up,down=rates(x)
            nxt[x]+=dp[x]*(1-up-down)
            nxt[x+1,1:]+=dp[x,:-1]*up
            if x:
                nxt[x-1,1:]+=dp[x,:-1]*down
        dp=nxt
        weight*=d/j
        first+=weight*dp[-1]
    return first


def run():
    rows=[]
    for n in (1,4,6):
        for d in (8,16,32):
            first=counted(n,d)
            capture=sum(first)
            j=np.arange(len(first))
            for s in (1.,.8,0.):
                weighted=expm(d*generator(n,s))[-1,0]
                contrast=weighted/capture
                rows.append(dict(n=n,deadline=d,overlap=s,capture=capture,
                    visibility=contrast,net_only_visibility=s**n,mean_hops_given_capture=first@j/capture,
                    backtracking_given_capture=sum(first[n+2:])/capture,coherence_per_launch=GATE*weighted,
                    bright_mass_per_launch=GATE*(capture+weighted)/2,
                    counted_residual=abs(first@(s**j)-weighted),
                    capture_residual=abs(expm(d*generator(n))[-1,0]-capture)))
    save(rows)
    held=[r for r in rows if r['n']==4 and r['overlap']==.8]
    plot([r['deadline'] for r in held],{'All local jumps':[r['visibility'] for r in held],
        'Only net transfer':[r['net_only_visibility'] for r in held]},
        'Deadline (inverse attempt rate)','Witness visibility per capture','Backtracking leaves a coherence record')
    require(max(max(r['capture_residual'],r['counted_residual']) for r in rows)<1e-10,'independent accepted-jump enumeration')
    require(all(abs(r['visibility']-r['net_only_visibility'])<1e-10 for r in rows if r['n']==1 or r['overlap'] in (0,1)),'no backtrack and pointer controls')
    require(held[1]['net_only_visibility']-held[1]['visibility']>.025,'held witness')


if __name__=='__main__':
    run()
