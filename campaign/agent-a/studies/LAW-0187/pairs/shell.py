"""Independent full relative-space operator with two predicted trial partitions."""
from pair import *
print('L ray selected-k T target periodic continuous J8 fitted-speed')
errors=[]
for L in [4,6,8]:
    for r in RAYS[1:]:
        P,k,l=split(L,r)
        d=points(L)
        A=model(L,r)
        for m in [np.zeros(3,dtype=int),np.array(r)//2]:
            pair=np.unique(np.array([m,(r-m)%L]),axis=0)
            # Via relative-coordinate discrete Fourier transform.
            alpha=(2*np.pi*m/L-P/2)
            source=len(pair)**.5*np.cos(d@alpha)
            f=np.fft.ifftn((source*np.exp(-.5j*d@P)).reshape((L,)*3)).ravel()
            assert abs(sum(abs(f)**2)-1)<1e-10
            ids=np.ravel_multi_index(pair.T,(L,)*3)
            assert np.max(abs(f[ids]-len(pair)**(-.5)))<1e-10
            target=(A[0]+A[1])[ids[0]]
            for T in [12,24]:
                t=T//2-1
                w=abs(f)**2
                seq=np.array([[
                    (w@weight(A,T,t0)),(w@weight(A,T,t0,True)),(w@roots(A,T,t0,8)).real]
                    for t0 in [t-1,t,t+1]])
                en=acosh(seq,1)
                assert abs(target-en[1])<1e-10
                if target<threshold(A)[0]+1e-10:
                    c=infer(L,r,en[2])
                    errors.append(abs(c-1))
                else:c=np.nan
                print(L,ray(r),ray(m),T,*[f'{x:.10f}' for x in [target,*en,c]])
            if not any(np.array(r)//2):break
print('threshold matches',len(errors),'max absolute speed error',f'{max(errors):.3g}')
assert len(errors)==24 and max(errors)<1e-5
