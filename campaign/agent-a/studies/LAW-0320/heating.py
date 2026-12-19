"""Measurement backreaction as a length and spectral probe."""
from field import *
from scipy.stats import sem
rng=np.random.default_rng(320680)
shots=100000
def read(a,m):
    H,X,d=make(a,m)
    e,v=eigh(H,driver='evd');psi=v[:,0]
    R=np.outer(psi,psi);Z=(d[:,None]-d)**2
    i,j,b=setup(len(a)+1)[2:]
    def signal(S):return np.bincount(b,weights=S[i,j])
    base=signal(R)
    kinetic=-np.bincount(b,weights=R[i,j]*H[i,j])
    active=np.bincount(b,weights=psi[i]**2)
    assert min(base)>0 and min(kinetic)>0 and min(active-base)>-1e-12
    G=-R*Z;P=v[:,:20]@v[:,:20].T
    gap=e[1:]-e[0];w=(v[:,1:].T@(d*psi))**2
    W=(H*G).sum();loss=-(P*G).sum();S=-2*(R*G).sum()
    assert abs(W-2*w@gap)<1e-8 and abs(W-kinetic@(a*a))<1e-8
    assert abs(S-4*w.sum())<1e-8 and abs(loss-2*w[19:].sum())<1e-8
    missed=W-2*w[:19]@gap[:19]
    chi=2*w[19:]@(1/gap[19:])
    assert missed*chi>=loss**2-1e-12 and missed>0
    draws=[];heat=[]
    for s in (0,1,4):
        R1=R*np.exp(-s*Z);t=signal(R1)
        assert np.max(abs(t-base*np.exp(-s*a*a)))<1e-10
        heat.append(np.sum(H*(R1-R)))
        assert abs(heat[-1]-kinetic@(1-np.exp(-s*a*a)))<1e-8
        if s==1:
            assert np.max(abs(np.sqrt(-np.log(t/base))-a))<1e-8
            shifted=signal(R*np.exp(-1.21*Z))
            assert max(abs(np.sqrt(-np.log(shifted/base))/a-1.1))<1e-8
        # T^2 projects onto flippable configurations.
        draws.append(np.array([rng.multinomial(shots,[max(0,(p+t0)/2),max(0,(p-t0)/2),max(0,1-p)]) for p,t0 in zip(active,t)]))
    data=np.array(draws)
    r=(data[:,:,0]-data[:,:,1])/shots
    ratio=r[1]/np.where(r[0]>0,r[0],1)
    bad=(r[0]<=0)|(ratio>1)|(ratio<=0)
    ratio=np.where(r[0]>0,ratio,0)
    ah=np.sqrt(-np.log(np.clip(ratio,1e-8,1)))
    test=np.abs(r[0]*np.exp(-4*ah**2)-r[2])
    return [W,loss,S,missed,chi,loss**2/(missed*chi),*heat[1:],bad.sum(),
            np.mean((ah-a)**2)**.5,abs(ah[4]/a[4]-1),abs(ah[[0,-1]]/a[[0,-1]]-1).mean(),test.mean()],ah,data
rows=[]
for b,j,num,ac,exact in labs(320679):
    if not b:continue
    a=split(ac[:-1],10)
    for m in [.02,1]:
        s,ah,data=read(a,m)
        rows.append([b,j,num,m,*s,np.mean((ah-split(exact[:-1],10))**2)**.5,*a,*ah,*data.ravel()])
save('heating.dat',rows)
A=np.array(rows)
for m in [.02,1]:
    y=A[A[:,3]==m]
    print('m N range invalid',m,len(y),min(y[:,2]),max(y[:,2]),sum(y[:,12]))
    for i,key in enumerate('work loss entropy missed chi fraction heat1 heat4 invalid rms short_rel ends_rel heldout hidden_rms'.split(),4):
        z=y[:,i]
        print(key,'mean SE median max','%.9g %.9g %.9g %.9g'%(z.mean(),sem(z),np.median(z),max(z)))
