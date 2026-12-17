"""Post-design arrow-of-time audit. Reuse the common histories."""
from meters import *
for d in [2,4]:
    for n in [128,512,2048]:
        delta=[];matched=0
        for rep in range(24):
            _,R=sample(d,n,rep)
            B=R.T[::-1,::-1]
            assert orderstats(R)==orderstats(B)
            delta.append(int((~R.any(axis=0)).sum())-int((~R.any(axis=1)).sum()))
            rng=np.random.default_rng([d,n,rep,185603])
            lab=rng.permutation(len(R))
            j=0
            while j<64:
                a,b=lab[rng.choice(len(R),2,replace=False)]
                if R[a,b] or R[b,a]:continue
                m=len(R)-1
                forward=read(d,m-1,*incidence(R,a,b))
                reverse=read(d,m-1,*incidence(B,m-a,m-b))
                assert np.array_equal(forward,[reverse[0],reverse[2],reverse[1]],equal_nan=True)
                j+=1;matched+=1
        mean,se=avg(np.array(delta))
        print(d,n,'equal scores incl abstention',matched,'mean minima-maxima SE z',fmt(mean,se,mean/se))
