from pair import *
fmt=lambda *v:' '.join(f'{x:.8f}' for x in v)
print('columns after box and channel: rank1,4,7 E1,4,7 ground-fraction4 thermal-fraction4 c4')
stats={'raw':[],'equal':[]}; below=0
for L in [4,6,8]:
    for r in RAYS:
        A=model(L,r)
        E,n,gap=threshold(A)
        P,k,l=split(L,r)
        cnaive=speed(E,threshold(model(L,RAYS[0]))[0],P) if any(r) else np.nan
        print('threshold',L,ray(r),n,fmt(E,gap,photon(P),cnaive))
        for T in [12,24]:
            for projected in [False,True]:
                C=matrix(A,T,projected)
                assert np.allclose(C,C.transpose(0,2,1))
                assert np.linalg.eigvalsh(C).min()>-1e-11
                system=[basis(C,n) for n in [1,4,7]]
                ranks=[a[0] for a in system]
                for t in (3,T//2-1):
                    energy=np.array([acosh(u,t) for rank,v,u in system])
                    assert np.isfinite(energy).all()
                    if projected:assert min(energy)>E-1e-8
                    ratio,thermal=composition(A,T,t,system[1][1],projected)
                    c=infer(L,r,energy[1]) if any(r) else np.nan
                    name='equal' if projected else 'raw'
                    if r in RAYS[-2:]:
                        stats[name].append(c)
                        if not projected and energy[1]<E-.01:below+=1
                    print(L,T,ray(r),t,name,*ranks,fmt(*energy,ratio,thermal,c))
print('raw-primary-below-by-.01',below)
for k,v in stats.items():
    print('within-.01',k,sum(abs(x-1)<=.01 for x in v),'of',len(v))
