"""Wilson r=1 massless one-loop finite sums, equal physical momentum spacing."""
from flint import arb,ctx
import numpy as np
ctx.prec=134
def forms(B,S,C,W0=0):
    S2=[s/b for s,b in zip(S,B)]
    W=sum((1-c)/b for c,b in zip(C,B))+W0
    H=sum(2*(1-c)/(b*b) for c,b in zip(C,B))
    P=W**2+sum(s*s for s in S2)
    L=[x*c+W*s for x,c,s in zip(S2,C,S)]
    def electron(j):
        s,c,b,x=S[j],C[j],B[j],S2[j]
        N=(c-3)*x+s*W
        dN=(c-3)*c-s*s+2*b*c*W
        return (-b*b/2-dN/P+2*N*L[j]/(P*P))/H
    def photon(j):
        i=1
        y=(S[i]*S[j]-2*L[i]*L[j]/P)/P
        return -4*y*y
    def plaquette(j):
        return -(B[j]**2*(1-C[1])+B[1]**2*(1-C[j]))/H
    return (electron(2)-electron(0),(photon(2)-photon(0))/2,
            (plaquette(2)-plaquette(0))/2)
def grid(N,xi,interval):
    # Midpoints, positive octant in 4D. N per full spatial axis.
    counts=[N*xi//2,N//2,N//2,N//2]
    if interval:
        B=[arb(1)/xi]+[arb(1)]*3
        tab=[[(arb(2*i+1)/(2*n)).sin_cos_pi() for i in range(n)] for n in counts]
        import itertools
        res=[arb(0)]*3
        for node in itertools.product(*tab):
            f=forms(B,*zip(*node))
            for j in range(3):res[j]+=f[j]
    else:
        B=[1/xi,1,1,1]
        axes=[np.pi*(np.arange(n)+.5)/n for n in counts]
        rest=np.ix_(*axes[1:])
        res=np.zeros(3)
        for t in axes[0]:
            grid=[t]+list(rest)
            vals=forms(B,list(map(np.sin,grid)),list(map(np.cos,grid)))
            for j in range(3):
                res[j]+=np.broadcast_to(vals[j],tuple(counts[1:])).sum()
    vals=[x*16/N**4 for x in res]
    return vals+[vals[0]-vals[1]-vals[2]]
print('N xi electron DiracPhoton purePhoton difference; coefficients per e²')
for xi in (1,2):
    for N in (8,16):
        r=grid(N,xi,True)
        print('Arb',N,xi,*(v.str(11) for v in r))
        if xi==1:assert all(v.contains(0) for v in r)
        else:assert not r[-1].contains(0)
    for N in (16,32,64,96):
        out=grid(N,xi,False)
        print('numerical',N,xi,*(format(0 if abs(v)<1e-13 else v,'.10f') for v in out))
