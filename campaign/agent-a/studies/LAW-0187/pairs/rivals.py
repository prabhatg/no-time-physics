from pair import *
fmt=lambda *v:' '.join(f'{x:.8f}' for x in v)
zero=np.zeros(3)
for i,q in enumerate([ISO,TILT,*FOUR]):
    e=mode(zero,M,q)[0]
    c=np.sqrt(e/np.sinh(e)*(1+M*M/K)*np.array(q[:3])/q[3])
    print('branch',i,fmt(e,*c))
# Four independent species permuted with the axes.
def eigen(p,q):
    return M*M+K*(1-np.prod(1-np.array(q)*np.sin(p/2)**2))
p=np.array([.31,-.91,.74,.19])
from itertools import permutations
for perm in permutations(range(4)):
    u=p[list(perm)]
    assert np.allclose(sorted(eigen(p,q) for q in FOUR),sorted(eigen(u,q) for q in FOUR))
for L in [4,6,8]:
    for r in RAYS:
        P,k,l=split(L,r)
        fixed=threshold(model(L,r))[0]
        first=mode(P)[0]
        print('mobile',L,ray(r),fmt(*[threshold(model(L,r,m2=m))[0] for m in [M,.3,1.,20.]]))
        # Heavy continuum lore does not apply blindly to the product stencil.
        lim=mode(k)[0]-np.log(np.prod(1-Q*np.sin(l/2)**2,axis=1))
        h=threshold(model(L,r,m2=1e4))[0]-mode(zero,1e4)[0]
        assert abs(h-min(lim))<1e-7
        flat=mode(zero)[0]
        print('heavy',L,ray(r),fmt(min(lim),flat))
        qlist=[TILT,*FOUR]
        vals=[threshold(model(L,r,q1=q,q2=q))[0] for q in qlist]
        mix=sum(matrix(model(L,r,q1=q,q2=q),24,True) for q in FOUR)/4
        _,v,c=basis(mix,4)
        print('mixed',L,ray(r),fmt(fixed,*vals,acosh(c,3),acosh(c,11)))
        if any(r):assert abs(infer(L,r,vals[0])-1.2)<1e-10
        # Periodic holonomy and charge-conjugation kinematics.
        half=threshold(model(L,r,(.5,0,0)))[0]
        xy=threshold(model(L,r,(.5,.5,0)))[0]
        print('twist',L,ray(r),fmt(fixed,half,xy,min(fixed,half)))
        # C* x. The even density is half periodic plus half AP in x.
        # The odd current has half-integer total x momentum.
        if r in RAYS[:2]:
            s=np.array([.5,r[0],0])
            P,k,l=split(L,s)
            F=mode(k)[0]+mode(l)[0]
            W=np.sin((k-l)/2)**2
            print('C-odd',L,fmt(*s,*[min(F[w>1e-12]) for w in W.T],photon(P)))
