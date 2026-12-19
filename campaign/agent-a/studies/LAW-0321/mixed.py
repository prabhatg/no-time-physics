from ensemble import *
def ell(h):return logsumexp(-2*np.linalg.eigvalsh(h))
def interaction(w,q,sign,m=1):
    hs=[chain(w,(a*q,0,b*q*sign),m) for a,b in ((0,0),(1,0),(0,1),(1,1))]
    z=np.array([ell(h) for h in hs])
    if m==1:
        r=switch(hs[0],hs[2])[0];s=switch(hs[1],hs[3])[0]
        assert abs(s-r-(z[0]+z[3]-z[1]-z[2]))<1e-10
    return z
def logR(z):
    return z[:,3]+z[:,0]-z[:,1]-z[:,2]
def probs(z):
    return softmax(np.log(P0)[:,None]+z-z[:,[0]],axis=0)
def contrast(z):
    a=logR(np.log(probs(z)))
    return a-a[ref]
rows=[]
for q,sign in product((1,.5),(1,-1)):
    z=np.array([interaction(w,q,sign) for w in W])
    log=logR(z)
    # Arbitrary geometry-dependent, additive source costs
    L=2*q*q*W[:,0];R=-2*q*q*W[:,2]
    zc=z+np.column_stack([0*L,L,R,L+R])
    nu=probs(z)
    assert np.max(abs(logR(zc)-log))<1e-10
    assert np.max(abs(contrast(zc)-log+log[ref]))<1e-10
    zero=z.copy();zero[:,3]=z[:,1]+z[:,2]-z[:,0]
    assert max(abs(contrast(zero)))<1e-10
    # Coarse center-bin measurements can correlate independent arms.
    binp=np.array([probs(zero)[counts[:,1]==i].sum(0) for i in range(3,8)])
    fake=logR(np.log(binp))
    # Delta method for 4 independent, equal-size histograms with a common reference bin.
    variance=(1/nu+1/nu[ref]).sum(1)
    need=25*variance/np.maximum(1e-40,contrast(z)**2)
    i=np.argmin(need)
    print('q sign',q,sign,'ref min max wmean std',fmt([log[ref],min(log),max(log),*describe(log)]))
    print('best bin',*counts[i],'contrast N5 per arm',fmt([contrast(z)[i],need[i]]),'coarse null span',fmt([np.ptp(fake)]))
    fine=[]
    for n in (3,5,7):
        f=interaction(np.ones(3)*n/5,q,sign,3)
        fine.append(f[0]+f[3]-f[1]-f[2])
    print('thirds diagonal',fmt(fine))
    for k,n in enumerate(counts):rows.append([*n,q,sign,*z[k],log[k],contrast(z)[k],*nu[k],*probs(zc)[k],0 if k==ref else need[k]])
save('mixed.dat',rows)
