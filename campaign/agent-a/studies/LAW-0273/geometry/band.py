"""Validated Taylor transport in orbital angle on a half-cycle. No numerical ODE input."""
from flint import arb as A, arb_series as S,ctx
ctx.prec=144
ctx.cap=16
one=A(1);zero=A(0)
def jets(x,e,k,n):
    p=1+e.sqrt()*S([x,1]).cos()
    w=p**A('-.75')
    b=-w*(k*k+p.sqrt()*(1-p)/4)
    # solutions of F'=B F about identity. Rows 0 and 1 mix with w,b respectively.
    coeff=[(one,zero,zero,one)]
    for j in range(n):
        a,c,d,g=zero,zero,zero,zero
        for i in range(j+1):
            l,r,s,t=coeff[j-i]; W=w[i]; B=b[i]
            a+=W*s;c+=W*t;d+=B*l;g+=B*r
        coeff.append(tuple(v/(j+1) for v in (a,c,d,g)))
    return coeff,w,b
def integrate(e,k,steps=40,n=12):
    h=A.pi()/steps
    a,b,c,d,T=one,zero,zero,one,zero
    for j in range(steps):
        x=j*h
        F,w,_=jets(x,e,k,n-1)
        B,v,g=jets(x+A('0.5 +/- 0.5')*h,e,k,n)
        # interval scalar upper bound for max norm of arbitrary partial step
        cap=((abs(v[0])+abs(g[0]))*h).exp()
        T+=h*v[0]
        L=[A(0,h**n*cap*(abs(B[n][i])+abs(B[n][i^1]))) for i in range(4)]
        for i in range(n):
            for l in range(4): L[l]+=F[i][l]*h**i
        i,j,r,s=L
        a,b,c,d=i*a+j*c,i*b+j*d,r*a+s*c,r*b+s*d
    assert (a*d-b*c).contains(1)
    return 1+2*b*c,2*b*d,2*a*c,2*T
def show(tag,*x):print(tag,*[v.str(10) for v in x])
# Arb implementation adapted from the LAW-0267 radial propagator.
for err in ['0','.0005']:
    e=A('.5',err)
    k=A('.365',err)
    a,b,c,t=integrate(e,k)
    show('e k trace b c period mu',e,k,2*a,b,c,t,(-a).acosh()/t)
    assert a < A('-1.1') and (-a).acosh()/t>A('.060')
M=A('2.435e18');f=(M*A('.938272')).sqrt()
m=A(32).sqrt()*A('1555848.307')**2/f
width=m**3/(32*A.pi()*f*f)
show('f m width_per_channel width_over_H_plateau',f,m,width,width*(A(3).sqrt()*M)/A('1555848.307')**2)
show('k_box_32_36',2*A.pi()*2/32,2*A.pi()*2/36)
for L,N in [(32,56),(36,64)]:
    for k in (4*A.pi()/L,2*N*(2*A.pi()/N).sin()/L):
        a,b,c,t=integrate(A('.5','.0005'),k)
        show('box second harmonic k exponent_lower',k,((-a).acosh()/t).lower())
        assert (-a).acosh()/t>A('.06')
