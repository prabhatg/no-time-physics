"""Static Green function on the infinite cubic lattice. Arb balls."""
from flint import arb as A,ctx
ctx.prec=192
N=64
nodes=[A.legendre_p_root(N,j,weight=True) for j in range(N)]
ns=[4,8,16,32]
s=[[A(0),A(0)] for n in ns]
for i in range(-1,104):
    lo=A(0) if i<0 else A(2)**i
    hi=A(2)**(i+1)
    mid=(hi+lo)/2; h=(hi-lo)/2
    err=3*(hi-lo)*(A(12).exp() if i<0 else 1)*A(3)**(-2*N)
    for row in s:
        for j in range(2): row[j]+=A(0,err)
    for x,w in nodes:
        t=2*(mid+h*x)
        b=t.bessel_i(0,scaled=True)
        for n,row in zip(ns,s):
            c=t.bessel_i(n,scaled=True)
            row[0]+=h*w*b*b*c
            row[1]+=h*w*c**3
tail=A.pi()**(A(3)/2)/(32*hi.sqrt())
print('offset geometry G scaled_correction inferred_spacing_from_static')
for n,row in zip(ns,s):
    for j,c in enumerate(row):
        R=A(n)*(A(3).sqrt() if j else 1)
        G=c+A(0,tail)
        d=(4*A.pi()*R*G-1)*R**2
        a=(d*(-6 if j else 4)).sqrt()
        assert a.is_finite() and (n<32 or abs(a-1)<A('.01'))
        print(n,['axis','diagonal'][j],*(v.str(11) for v in (G,d,a)))
