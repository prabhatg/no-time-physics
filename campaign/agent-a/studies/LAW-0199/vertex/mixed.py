"""Euclidean mixed derivative in one species, up to the overall sign."""
from flint import arb as A,ctx
from itertools import product
ctx.prec=160
a=2*A.pi()/8;L=32
k=[2*(i*a/2).sin()/a for i in range(3)]
k[0]=A(0)
g=[(((2+a.cosh())*3/(2+(2*A.pi()*i/L).cos())-2).acosh()/a)**2-1 for i in range(L)]
for p,q in ((2,0),(2,2),(2,1),(1,2)):
 s=t=A(0)
 for i,j in product(range(L),repeat=2):
    u,v=g[i],g[j];r,w=g[(i+4*p)%L],g[(j+4*q)%L]
    dx=(r-u)/k[p];dy=(w-v)/k[q] if q else A(0)
    # For q_y=0 the omitted odd derivative sums to zero *only*
    # after summing all y. Use the explicit derivative below.
    if q==0:
        h=A.pi()*2*j/L;d=2+h.cos()
        c=3*(2+a.cosh())/d
        dy=2*(c-2).acosh()*c*h.sin()/(a*d*((c-2)**2-1).sqrt())
    for z in g:
        x=(1+u+v+z).sqrt();y=(1+r+w+z).sqrt()
        den=2*x*y*(1+(x+y)**2)
        # contraction with (k_y,-k_x)
        s+=(y-x)*(k[q]*dx-k[p]*dy)/den
        # independently use shifted spatial bubble via Ward
        t+=(r-u+w-v)*(k[q]*dx-k[p]*dy)/(den*(x+y))
 f=(k[p]*k[p]+k[q]*k[q]).sqrt()*(a*L)**3
 s/=f;t/=f
 assert s.overlaps(t)
 if p==q or q==0:assert s.contains(0) and abs(s)<A('1e-25')
 else:assert abs(s)>A('1e-10')
 n=round(float(s*10**15))
 assert abs(t*10**15-n)<1
 print(p,q,n)
r=(4-A(2).sqrt())/16
u=(1-r*r)/(1+r*r)
assert A('.94')<u<A('.95')
print("mixed ratio R/N floor ticks per million",int((u*1000000).floor().unique_fmpz()))
