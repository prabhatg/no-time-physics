import numpy as np
rng=np.random.default_rng(172)
t=np.array([10,14,20,28,34,40])
l=np.log(t)
a=np.loadtxt('data.txt')
assert len(a)==1728
def scores(s):
    return np.concatenate([np.std(s[...,3],axis=-1,ddof=1)[...,None],np.mean(s[...,4:7]**2,axis=-2)**.5],axis=-1)
S=[]
out=lambda row:' '.join('%.5f'%x for x in row)
print('T n <N> <H>/T sd(H), RMS r early late priority, early/late x mismatch')
for T,n in zip(t,[512,512,384,192,96,32]):
    q=a[a[:,0]==T]
    assert np.array_equal(q[:,1],np.arange(n))
    print(T,n,out([q[:,2].mean(),q[:,3].mean()/T,*scores(q),(q[:,7]!=q[:,8]).mean()]))
    boot=np.array_split(rng.integers(n,size=(4096,n)),32)
    S.append(np.vstack([scores(q)]+[scores(q[b]) for b in boot]))
S=np.log(np.stack(S,axis=1))
for start in (0,2):
    d=l[start:]-l[start:].mean()
    p=(S[:,start:,:]*d[None,:,None]).sum(axis=1)/(d@d)
    m=S[:,start:,:].mean(axis=1)-p*l[start:].mean()
    v=np.column_stack([p,1-p[:,0],p[:,0]+1-2*p[:,-1],p[:,1]-p[:,2]])
    print('fit from',t[start],': chi, zeta x3, alpha, chi+1-2zeta_priority, zeta_e-zeta_l')
    print('estimate',out(v[0]))
    print('bootstrap sd',out(v[1:].std(axis=0,ddof=1)))
    for r in np.quantile(v[1:],[.025,.975],axis=0):print('percentile',out(r))
    if not start:
        ell=8.10377743097e-35
        y=ell*np.exp(m+p*np.log(299792458/ell))
        phase=2e9*y[:,1:]/np.sqrt(3)
        print('one second uncalibrated clock scatter x ell, radius x3 m',*['%.6g'%x for x in y[0]])
        print('phase rms rad, estimates and bootstrap quantiles (no extrapolation control)')
        for r in [phase[0],*np.quantile(phase[1:],[.025,.975],axis=0)]: print(*['%.6g'%x for x in r])
print('successive slopes')
for r in np.diff(S[0],axis=0)/np.diff(l)[:,None]:print(out(r))
