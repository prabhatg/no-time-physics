from run import sprinkle,generator,state,log,np
rng=np.random.default_rng(312662)
for M in [64,128,256,512]:
    rows=[]
    for i in range(8):
        n=rng.poisson(M)
        x=sprinkle(rng,n)
        J=generator(np.vstack(([-1.,0,0,0],x)))
        V,O=state(J,True)
        g=O[:,0].copy()
        assert abs(g[0])<1e-8
        g[0]=0
        assert V[0,0]>0
        eta=(g@J[:,0])**2/(4*V[0,0]*(g@V@g))
        assert abs(1-eta)<1e-7
        a,b=[abs(x[:,0])+np.linalg.norm(x[:,1:]-[u,0,0],axis=1)<.5 for u in [-.125,.125]]
        row=[n,sum(a),sum(b),sum(a&b),eta,V[0,0]]
        log('source',M,i,*row);rows.append(row)
    n,a,b,h,e,c=np.mean(rows,axis=0)
    q=2*h/(a+b)
    lo,hi=0,1
    for _ in range(55):
        u=(lo+hi)/2
        if (1-u)**3*(1+u)>q:lo=u
        else:hi=u
    log('summary M duration overlap inferred_d_over_T eta cost',M,(n/M)**.25,q,u,e,c)
