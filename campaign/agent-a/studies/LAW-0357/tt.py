"""External null plane wave, centered cube, fixed coordinate surfaces."""
import numpy as np
from math import factorial as fac, comb
from functools import lru_cache
from fractions import Fraction as F
from flint import arb,ctx
ctx.prec=160
pi=arb.pi()
ar=lambda r: arb(r.numerator)/r.denominator
@lru_cache(None)
def gamma(n):
    # Gamma(n/2) as rational and exponent of sqrt(pi)
    k=n//2
    if n%2==0:return F(fac(k-1)),0
    return F(fac(2*k),4**k*fac(k)),1
@lru_cache(None)
def sphere(i,j,k):
    a,b=gamma(i+1);c,d=gamma(j+1);e,f=gamma(k+1);g,h=gamma(i+j+k+3)
    m=b+d+f-h
    assert m in (0,2)
    return 2*a*c*e/g,m//2
@lru_cache(None)
def angular(h):
    # Average over signs of P times (1-n.u)^(2h), terms with zero coefficients dropped.
    out={}
    for l in range(h+1):
        for i in range(2*l+1):
            j=2*l-i
            val=F(comb(2*h,2*l)*comb(2*l,i),2**l)
            terms=[(1,1,0,-1)] if i%2 else [(2,0,0,F(1,2)),(0,2,0,F(1,2)),(0,0,2,-1)]
            for a,b,c,w in terms:
                key=(i+a,j+b,c)
                out[key]=out.get(key,0)+w*val
    return [(i,j,k,v) for (i,j,k),v in out.items() if v]
@lru_cache(None)
def avg(h,i,j,k):
    out=[F(0),F(0)]
    for u,v,w,f in angular(h):
        c,m=sphere(u+i,v+j,w+k)
        out[m]+=c*f
    return out
def series(m):
    total=[F(0),F(0)]
    for a in range(m+1):
        for b in range(m-a+1):
            for c in range(m-a-b+1):
                h=m-a-b-c
                scale=F((-1)**m,4**m*2**(b+c)*fac(2*a+1)*fac(2*b+1)*fac(2*c+1)*fac(2*h+1))
                for i in range(2*b+2):
                    for j in range(2*c+2):
                        for k in range(2):
                            t=i+j+k
                            # integral of r^(3+2h+t)(1-r)^(2a+1)
                            s=3+2*h+t
                            w=scale*comb(2*b+1,i)*comb(2*c+1,j)*(-1)**t*F(fac(s)*fac(2*a+1),fac(s+2*a+2))
                            for z,f in enumerate(avg(h,i,j,k)): total[z]+=w*f
    return ar(total[0])+pi*ar(total[1])
def quad(n,p,s,omega,N):
    # Gauss integration of the sinc product, z=cos(theta), azimuth and radius.
    g,w=np.polynomial.legendre.leggauss(N)
    r=(1+g)[:,None]/2
    theta=(1+g[:,None])*np.pi/4
    phi=(1+g[None,:])*np.pi/4
    X=np.sin(theta)*np.cos(phi);Y=np.sin(theta)*np.sin(phi)
    Z=np.cos(theta)+0*phi
    axes=np.array([X.ravel(),Y.ravel(),Z.ravel()])
    Q=(np.outer(w,w)*np.sin(theta)*(np.pi/4)**2).ravel()
    # Sinc with argument omega*length/2
    fun=lambda l:np.sinc(omega*l/(2*np.pi))
    M=r**3*(1-r)*fun(1-r)*(w[:,None]/2)*Q
    for i in range(3):
        D=1-r*axes[i];M*=D*fun(n[i]*D)
    result=0.
    for sign in np.ndindex((2,2,2)):
        V=axes*(1-2*np.array(sign)[:,None])
        result+=np.sum(M*fun(r*(1-n@V))*((p@V)**2-(s@V)**2))
    return result
e=np.eye(3)
ob=(np.array([1.,1.,0.])/np.sqrt(2),np.array([1.,-1.,0.])/np.sqrt(2),e[2])
cross=(ob[0],(ob[1]+ob[2])/np.sqrt(2),(ob[1]-ob[2])/np.sqrt(2))
body=(np.ones(3)/np.sqrt(3),ob[1],np.array([1.,1.,-2.])/np.sqrt(6))
axial=(e[0],e[1],e[2])
coef=[series(m) for m in range(7)]
print('order, coefficient')
for i,c in enumerate(coef):print(2*i,c.str(12))
assert coef[0]==0
print('omega, polynomial, Taylor bound, direct quadrature, matched, controls')
for f in [.5,1.,2.]:
    om=arb(f)
    poly=sum(c*om**(2*i) for i,c in enumerate(coef))
    err=pi/5*((1+arb(2).sqrt())*om/2)**14/fac(14)
    values=[quad(*ob,f,n) for n in [20,32]]
    controls=[quad(*el,f,n) for n in [20,32] for el in (axial,cross,body)]
    rev=quad(ob[0],ob[2],ob[1],f,20)
    ok=abs(values[0]-values[1])<1.e-11 and all(abs(poly-arb(float(v)))<err+arb('1e-13') for v in values)
    null=max(abs(rev+values[0]),max(map(abs,controls)))<1.e-11
    print(f,poly.str(12),err.str(8),'%.12g'%values[-1],ok,null)
    assert ok and null and poly>err and min(values)>0
    if f==1.:
        print('slope/p', (poly/(arb(781)/840-pi/30)).str(12))
        print('per mean-one cell dGamma/deps', (poly*arb(-1).exp()/2*(arb(47)/45).log()).str(12))
