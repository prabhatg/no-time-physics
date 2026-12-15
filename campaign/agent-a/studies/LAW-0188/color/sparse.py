from su import *
rng=np.random.default_rng(188097)
totals=np.zeros(128);number=0
for r in range(12):
    _,R=get(4,128,r)
    E,F,_,sel,_,S,H=build(R,np.random.default_rng([1885,4,128,r]))
    for i in range(len(totals)):
        J=haar(rng,len(E))
        J[S[:,1]]=wilson(rng,len(S))
        q=nested(evolve(S,J),S)
        totals[i]+=q.sum()
        if i==0:number+=len(q)
assert number==130
totals/=number
print('nested fixed-selector resample, count, replicates, pooled mean ± independent error, exact')
print(number,len(totals),'%.9g %.8g %.9g'%(totals.mean(),totals.std(ddof=1)/np.sqrt(len(totals)),a*a))
