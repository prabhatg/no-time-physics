"""Independent numerical integral, certified transfer of enclosing moment, secondary propagator."""
import numpy as np
from scipy.special import kv,roots_legendre
from flint import arb as A,ctx
ctx.prec=160
a=4/np.sqrt(6.); c=np.pi/24
def gauss(m,low,high):
    x,w=roots_legendre(m)
    return (low+high)/2+x*(high-low)/2,w*(high-low)/2
def numeric(m):
    u,w=gauss(m,-26,23)
    z=np.exp(u)
    b,g=gauss(m,-35,4);y=np.exp(b)
    v=2*c*y*y*np.exp(-c*y*y)*g
    t=z[:,None]*y
    j=((t/2)*kv(2,np.sqrt(t)))@v
    M=-sum(w*z*np.log1p(-j))+8*np.pi/zmax+np.exp(-26)*(27+np.log(a))
    F=lambda r:a*(1-((r*y/2)*kv(2,np.sqrt(r*y)))@v)
    return M,[F(r) for r in (.0001,.1,1,10,1e4)]
zmax=np.exp(23)
for n in (240,480,960):
    m,check=numeric(n)
    print('log-space Gauss order, M, F at 1e-4,.1,1,10,1e4',n,*(f'{v:.9g}' for v in [m]+check))
assert 6.830807869<m<6.831372182
# independent direct integration of signed Bessel form at regular momenta
r,h=gauss(400,0,8)
t=c*r**4
for u,v in zip((.1,1,10),check[1:4]):
    raw=a*(1-4*np.pi/np.sqrt(u)*np.sum(h*r**2*np.exp(-t)*(1-9*t+8*t**2-4*t**3/3)*kv(1,np.sqrt(u)*r)))
    assert abs(v-raw)<1e-10
    print('original signed symbol',u,'%.9g'%raw)
B=4/A(6).sqrt()
pi=A.pi()
def bounds(l,h,digits=7):
    s=10**digits
    i=int((l*s).lower().floor().unique_fmpz())
    j=int((h*s).upper().ceil().unique_fmpz())
    return ('%.*f'%(digits,i/s))+'..'+('%.*f'%(digits,j/s))
# Frozen independent outer interval from moment.py, not an uncertainty on physics
for model,l,h in [('BD',A('6.830807869'),A('6.831372182')),('R2',4*B*A(2).log(),4*B*A(2).log())]:
    print('profile',model,bounds(l,h))
    for modelname,n,b in [('SM',1,24),('SM+3',4,24),('SM+4',5,24),('MSSM',111,588)]:
        for den in (0,24,6):
            C=n-b/A(den) if den else A(n)
            if den and den*n==b: print(modelname,den,'zero');continue
            if C<0:print(modelname,den,'negative');continue
            gl=12*pi/(C*h);gh=12*pi/(C*l)
            print(modelname,den,'g',bounds(gl,gh),'spacing',bounds(1/gh.sqrt(),1/gl.sqrt()))
    low=l/(3*pi);high=h/(3*pi)
    if model=='R2':
        def ratio(z):return B*(1-(1+z/(2*B))**(-2))/z
        print('second z and ratio',bounds(low,high),bounds(ratio(high),ratio(low)))
    else:
        # pointwise monotone lower/upper sums on y, concavity gives decreasing F/z
        def val(z):
            g=A(0);p=A(1);prev=A(1);k=A(10)**(A(1)/800)
            yl=yu=A(0)
            for j in range(-4000,1001):
                y=k**j
                tail=(-pi*y*y/24).exp()
                f=z*y*(z*y).sqrt().bessel_k(2)/2
                yl+=(p-tail)*f; yu+=(p-tail)*prev
                p=tail;prev=f
            return B*(1-yu-p)/z,B*(1-yl)/z
        print('second z and ratio',bounds(low,high),bounds(val(high)[0],val(low)[1]))
# Small mass threshold upper bound, chord up to .1
x=A('1e-6')
print('max mass correction per absolute weight',bounds(A(0),x*(1+(B/(A('.88')*x)).log()),10))
