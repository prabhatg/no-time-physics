"""Validated Taylor transport in orbital angle on a half-cycle. No numerical ODE input."""
from flint import arb as A, arb_series as S,ctx
ctx.prec=144
ctx.cap=16
one=A(1);zero=A(0)
def jets(x,e,k,n):
    p=1+e.sqrt()*S([x,1]).cos()
    w=p**A('-.75')
    b=-w*(k*k+p.sqrt()*(7*p-3)/4)
    # solutions of F'=B F about identity. Rows 0 and 1 mix with w,b respectively.
    coeff=[(one,zero,zero,one)]
    for j in range(n):
        a,c,d,g=zero,zero,zero,zero
        for i in range(j+1):
            l,r,s,t=coeff[j-i]; W=w[i]; B=b[i]
            a+=W*s;c+=W*t;d+=B*l;g+=B*r
        coeff.append(tuple(v/(j+1) for v in (a,c,d,g)))
    return coeff,w,b
def integrate(e,k,steps=40,n=12,half=False):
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
    if half:return a,b,c,d
    return 1+2*b*c,2*b*d,2*a*c,2*T
def show(tag,*x):print(tag,*[v.str(10) for v in x])
