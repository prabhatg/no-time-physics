from flint import arb as A, ctx
from math import pi,sqrt
from scipy.integrate import quad
ctx.prec=128
O=A('.315')
def F(t,o):
    return 2/(o+(1-o)*t**6).sqrt()
def band(a,b):
    return a.lower().union(b.upper())
def angular(r,u):
    # Separation divided by two is u sin(theta/2).
    # Quantities at a single radius, normalized by 4 pi/3.
    if r<=u:
        return A(0),r**5/(5*u*u)
    if r>u:
        return (r-u)**2*(r+u/2),r**3-u*r**2+u**3/5
    return (band(A(0),r**3),)*2
def vol(z,half,N,o=O):
    hi=1/(A(1)+A(z)).sqrt()
    if not z=='0':
        step=(1-hi)/N
        L=step*sum(F(hi+i*step,o) for i in range(1,N))
        L=band(L+step*F(A(1),o),L+step*F(hi,o))
    else:L=A(0)
    d=hi/N
    a=b=A(0)
    s=[A(0)]*3
    t=[A(0)]*3
    h=hi;f=F(h,o)
    for i in range(N-1,-1,-1):
        l=i*d;g=F(l,o)
        B=b+d*g
        lo=(a**3,*angular(a,half*L.upper()))
        up=(B**3,*angular(B,half*L.lower()))
        w=l**8*d*f;W=h**8*d*g
        for j in range(3):
            s[j]+=w*lo[j]
            t[j]+=W*up[j]
        h=l;f=g
        a+=d*F((i+1)*d,o)
        b=B
    return tuple(band(k,r)*(4*A.pi()/3) for k,r in zip(s,t))
def reference(z,half):
    ae=1/(1+float(z))
    def q(f,a,b):return quad(f,a,b,epsabs=1e-14,epsrel=1e-12,limit=100)[0]
    def y(t):return 1/sqrt(.315*t+.685*t**4)
    L=q(y,ae,1)*half
    def integrand(t,j):
        r=q(y,t,ae)
        if j==0:v=r**3
        elif j==1:v=max(0.,r-L)**2*(r+.5*L)
        else:v=(r**5/(5*L**2)) if r<L else (r**3-L*r**2+L**3/5)
        return v*4*pi/3*t**4*y(t)
    return [q(lambda t:integrand(t,j),0,ae) for j in range(3)]
def log(label,*x):print(label,*(v.str(9) for v in x))
N=8192
M=A('1.22e19'); H=A('1.44e-42')
d0=3/(8*A.pi())
rho=d0*(1-O)
D=(M/H)**4
V=vol('0',1,N)[0]
assert V.contains(reference('0',1)[0])
dust=vol('0',1,1024,A(1))[0]
# 4pi/3 *16* B(9,4)
true=4*A.pi()/3*16*6/(9*10*11*12)
assert dust.contains(true)
log('dust control, exact',dust,true)
log('Hubble N, 1/sqrtN, rho_B/MP^4, ratio', D,1/D.sqrt(),A('2.5e-47')/M**4,M**4/(D.sqrt()*A('2.5e-47')))
log('cone V0,N, 1/sqrtN, ratio to Friedmann rhoL',V,V*D,1/(V*D).sqrt(),1/(V.sqrt()*rho))
sig=(A('.098')**2+A('.026')**2).sqrt()/A('8.632')
log('DESI fractional scale',sig)
for z in ('.51','1','2.33'):
    u,v,w=vol(z,1,N)
    e=reference(z,1)
    assert all(x.contains(y) for x,y in zip((u,v,w),e))
    # independent area response against angular coincidence
    xi=vol(z,0,1024)
    assert xi[1].overlaps(u) and xi[2].overlaps(u)
    A0=1/u-1/V
    A1=v/u**2-1/V
    A2=w/u**2-1/V
    r=A1/A0
    L=(1+A(z)).log()
    f=1/(2*d0*(O*(1+A(z))**3+1-O))
    log('z='+z+' Vz overlap sky',u,v,w)
    log('antipode corr, mean rms ratio',r,(A2/A0).sqrt())
    log('sigw_local/A sky/A',A0.sqrt()/(3*L*rho),A2.sqrt()/(3*L*rho))
    log('fractional D_H rms local/A sky/A',A0.sqrt()*f,A2.sqrt()*f)
    if z=='2.33':
        assert r<0 and (A2/A0).sqrt()<A('.90')
        log('A for DESI scale local sky',sig/(A0.sqrt()*f),sig/(A2.sqrt()*f))
        log('controlled density response A for rms <10 percent DE local sky',rho/(10*A0.sqrt()),rho/(10*A2.sqrt()))
        print('reference Vz overlap sky',*['%.9g'%q for q in e])
log('diffusion 1e-61/MP^3',A('1e-61')/M**3)
log('quadratic propagation upper coefficient',1/A('6e-8')**2)
