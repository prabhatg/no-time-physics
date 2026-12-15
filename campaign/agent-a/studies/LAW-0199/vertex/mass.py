"""Arb on the full folded cube. Columns are 10^-11 tick bounds."""
from flint import arb as A,ctx
ctx.prec=160
def ticks(t):
    n=int((t*10**11).lower().floor().unique_fmpz())
    assert t*10**11<n+2
    return n,n+2
for W in (8,12,16,24,32):
  for q in (2,W//2):
    half=2*q
    L=4*W; a=2*A.pi()/W;V=(L*a)**3
    def g(i):
        t=i*(2*A.pi()/L); d=2+t.cos(); c=3*(2+a.cosh())/d
        e=(c-2).acosh()
        v=c*t.sin()/d/e.sinh()
        acc=a*(c*(t.cos()/d+2*(t.sin()/d)**2)-e.cosh()*v*v)/e.sinh()
        return (e/a)**2-1,2*(e/a)*v,2*(v*v+e/a*acc)
    m=L//2; G,P,D=map(list,zip(*(g(i) for i in range(m+1))))
    idx=lambda i:min(i%L,(-i)%L)
    w=lambda i: 2 if 0<i<m else 1
    # x,z reflections. y↔−y−2*half involution.
    E=M=Z=A(0)
    for i in range(m+1):
        pp=P[i]**2
        for k in range(m+1):
            xz=1+G[i]+G[k]
            v=[(xz+t).sqrt() for t in G]
            for j in range(-half,m-half+1):
                x,y=v[idx(j)],v[idx(j+2*half)]
                n=w(i)*w(k)*w(j+half)
                M+=n*(D[i]*(x+y)/4-pp/(2*(x+y)))/(x*y)
                E+=n*(x-y)*(x-y)/(2*x*y*(x+y))
                Z+=n*(D[i]/2-pp/(4*v[j+half]**2))/v[j+half]
    M/=V;E/=V;Z/=V
    assert M>0 and E>0 and M>Z
    tag=P[4]/(2*(1+G[4]+G[half]).sqrt())
    assert tag>0
    print(W,q,*ticks(E),*ticks(M),*ticks(Z),*ticks(tag),*ticks(tag*tag/(2*M)),flush=True)
