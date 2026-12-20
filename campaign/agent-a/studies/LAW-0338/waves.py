from junction import cover,bits,ratio,reduced,Q
import mpmath as mp
mp.mp.dps=112
def spectrum(L,B,tw):
    n,edges,_,arms=cover(L,B)
    H=mp.eye(n)*0;H[0,0]=1
    w=mp.expj(2*mp.pi/3)
    for i,j in edges:
        i=int(i);j=int(j)
        t=w**next(a for a,u in enumerate(arms) if i in u) if tw and j==n-1 else 1
        H[i,i]+=1;H[j,j]+=1;H[i,j]-=t;H[j,i]-=mp.conj(t)
    lam=list(mp.eighe(H,eigvals_only=True))
    d=reduced(L,B,Q(0),Q(1),tw)
    assert min(lam)>0 and abs(mp.fprod(lam)*d.denominator/d.numerator-1)<mp.mpf('1e-90')
    return [mp.sqrt(x) for x in lam]
def out(*v):print(' '.join(mp.nstr(x,15) for x in v))
for L in [0,1,2]:
    for tw in [0,3]:
        # A permutation of the 3 cube roots is a common phase and possibly conjugation.
        spec=[spectrum(L,b,tw) for b in [(0,0,0),(0,0,1),(0,1,1),(1,1,1)]]
        def D(f):return sum(v*sum(map(f,l)) for v,l in zip((-1,3,-3,1),spec))
        cl=D(lambda w:-2*mp.log(w))
        vac=D(lambda w:w)
        ground=min(spec[0]);other=spec[0][1]
        out('L',L,'tw',tw,'classical',cl,'D ground energy',vac,'first frequencies',ground,other)
        for beta in [mp.mpf(1)/4,1,4]:
            lr=D(lambda w:-2*mp.log(2*mp.sinh(beta*w/2)))
            delta=lr-cl;k=6*L+3
            lead=-8*mp.zeta(2*k)*(beta/(2*mp.pi))**(2*k)
            out('beta',beta,'logR',lr,'delta',delta,'ratioToLeading',delta/lead,'within1%',abs(delta/cl)<.01)
