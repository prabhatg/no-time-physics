"""Enclose the transfer and real-bin GLS reduction conditional on the specified geometry."""
from flint import arb as A, ctx
from hashlib import sha256
from math import factorial as fac
ctx.prec=128
raw=open('holo.csv','rb').read()
assert sha256(raw).hexdigest()=='f1afd75ab5e331a69fe46e2f4bf02e6ff3b559180989a39b07e99abf7912cb82'
data=[[A(v.strip()) for v in row.split(',')] for row in raw.decode().splitlines() if not row.startswith('#')]
pi=A.pi(); L=A('39.06'); d=A('.91'); t=A('5.391247e-44')
cs=1/A(3).sqrt(); D=d/L/A(2).sqrt()
# Cosines times the spherical average of a plane wave. Each partial
# derivative of order 2n is bounded by [x(1+1/cs)]^(2n).
n=22
g=[((u+1)/2,w/2) for u,w in [A.legendre_p_root(n,j,weight=True) for j in range(n)]]
err=8*A(23)**(2*n)*fac(n)**4/((2*n+1)*fac(2*n)**3)
print('tensor Gauss absolute remainder on signed sum < %.3g'%float(err.upper()))
assert err< A('1e-17')
r=[((D*D+(D+u-v)**2).sqrt()/cs,((D+u)**2+(D-v)**2).sqrt()/cs,i,j)
   for i,(u,_) in enumerate(g) for j,(v,_) in enumerate(g)]
def model(f):
    x=2*pi*f*1000000*L/299792458
    assert x*(1+1/cs)<23
    a=[w*(x*(1-u)).cos() for u,w in g]
    S=2*sum(a[i]*a[j]*((x*b).sinc()-(x*c).sinc()) for b,c,i,j in r)+A(0,err)
    pix=L**2*t*(8*pi).sqrt()*S/(8*pi**2*cs)
    return [L**2*t*(1-d/L)/pi.sqrt()*x.sinc()**2,pix,pix*x*x/(1+x*x)]
print('bins',len(data),'frequencies MHz',float(data[0][0]),float(data[-1][0]))
for f in (1,2,3,5,9):
    print(f,'MHz shear pix IR m^2/Hz',*(v.str(9,radius=False) for v in model(A(f))))
p=A(1); last=A(-1); rawchi=A(0)
stats=[[A(0),A(0)] for _ in range(3)]
for f,_,__,re,im,var in data:
    gap=f-last
    assert gap>A('.00379')
    rho=A('.0287') if gap<A('.005') else A(0)
    if rho>0:assert gap<A('.00384')
    else:assert gap>A('.00759')
    last=f
    y=[v/var.sqrt() for v in [re,*model(f)]]
    # innovation factorization of the unit diagonal correlation
    if rho>0:y=[v-b*rho/p for v,b in zip(y,old)]
    p=1-rho*rho/p
    assert p>0
    old=y
    rawchi+=y[0]**2/p
    stats=[[s+b*b/p,v+b*y[0]/p] for (s,v),b in zip(stats,y[1:])]
print('null chi2',rawchi.str(10,radius=False))
q=A(2).sqrt()*A('.9').erfinv()
for tag,(s,v) in zip(('shear','pix','IR'),stats):
    mu=v/s; sd=1/s.sqrt()
    def upper(mu,sd):return (mu+q*(sd**2*(1-q*q/100)+mu**2/100).sqrt())/(1-q*q/100)
    hi=upper(mu,sd)
    vals=[mu,sd,(1-mu)/(sd**2+A('.01')).sqrt(),mu+q*sd,hi,hi*(8*pi).sqrt() if tag!='shear' else hi]
    assert all(z.rad()<A('1e-10') for z in vals)
    print(tag,'mean se z1 Ustat Ucal Ucal_if_tP_pix',*(z.str(9,radius=False) for z in vals))
