"""Exploratory spatial transfer with tagged points common to two diamonds."""
import numpy as np,sys
def p(x):return (1-x)**3*(1+x)
def inverse(v):
    lo=0.
    hi=1.
    if v==0 or v==1:return 1-v
    for j in range(56):
        x=(lo+hi)/2
        if p(x)>v:lo=x
        else:hi=x
    return (lo+hi)/2
for m in [128,512,2048]:
    rng=np.random.default_rng(302400+m)
    rows=[]
    for j in range(256):
        n=rng.poisson(m)
        radius=rng.random(n)**.25
        u=rng.standard_normal((n,3))
        u*=((radius*rng.random(n)**(1/3))/np.linalg.norm(u,axis=1))[:,None]
        keep=rng.random(n)<.5
        counts=[n,int(keep.sum())]
        for x in [0,.25,.5,.75,1]:
            mask=np.linalg.norm(u-[2*x,0,0],axis=1)<radius
            counts.extend([int(mask.sum()),int((mask&keep).sum())])
        rows.append(counts)
    data=np.asarray(rows)
    if '--write' in sys.argv:np.savetxt('overlap%d.txt'%m,data,fmt='%d')
    assert np.array_equal(data,np.loadtxt('overlap%d.txt'%m))
    for j,x in enumerate([0,.25,.5,.75,1]):
        for t in [0,1]:
            v=data[:,2+2*j+t]/data[:,t]
            est=np.array(list(map(inverse,v)))
            assert np.all(data[:,t]>0)
            print(m,x,t,'empty, overlap, distance/T, RMS',sum(v==0),'%.6f %.6f %.6f'%(v.mean(),est.mean(),np.mean((est-x)**2)**.5))
