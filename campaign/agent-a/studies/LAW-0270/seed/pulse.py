from loops import np,m,coefficients
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre
from flint import arb as A,ctx
ctx.prec=140
pi=np.pi
G=1555848.307; rho=G**4/2
def show(k,*v):
    print(k,*['%.7g'%x for x in v])
def occ(x,u,lam):
    # x=p_parallel tau, u=m_perp tau, lam=q E_0 tau^2
    wp=np.hypot(x+lam,u)
    wm=np.hypot(x-lam,u)
    w=wp+wm
    a=pi*lam*(1+2*x/w)
    b=pi*lam*(1-2*x/w)
    def g(r):return -np.expm1(-2*r)
    return np.exp(2*pi*lam-pi*w)*(g(a)*g(b))/(g(pi*wp)*g(pi*wm))
def exact(x,u,lam):
    h=lambda v: np.array([[v,u],[u,-v]])
    _,l=np.linalg.eigh(h(x-lam))
    _,r=np.linalg.eigh(h(x+lam))
    def rhs(t,Y):return -1j*h(x+lam*np.tanh(t))@Y
    z=solve_ivp(rhs,(-22,22),l[:,0].astype(complex),method='DOP853',rtol=2e-12,atol=2e-14)
    assert z.success
    return abs(r[:,1]@z.y[:,-1])**2
def yield0(xi,tau,M,q,mult,n):
    E=np.sqrt(2*xi*rho);lam=E*q*tau*tau
    t,w=roots_legendre(n)
    def gauss(a,b):return ((t+1)*(b-a)/2+a,w*(b-a)/2)
    total=0.
    u,wu=gauss(M*tau,M*tau+32)
    for lo,hi in [(0,lam),(lam,lam+32)]:
        x,wx=gauss(lo,hi)
        wsum=np.hypot(x+lam,u[:,None])+np.hypot(x-lam,u[:,None])
        total+=((wu*u)@(wsum*occ(x,u[:,None],lam)))@wx
    return mult*total/(pi**2*tau**4*xi*rho)
if __name__=='__main__':
    for x,u,lam in [(0,.25,.004),(.6,.3,.12),(2,.3,3),(3,1.2,3),(1.1,.01,5),(0,1,10)]:
        a,b=occ(x,u,lam),exact(x,u,lam)
        assert abs(a-b)<1e-9
        show('Dirac',x,u,lam,a)
    print('species xi tau*m gammaK tunnellingExponent energyOut/energyIn')
    for tag,M,q,mult in [('L',1100,.18,2),('Q',30000,.06,12),('U',100000,.24,6),('D',100000,.12,3)]:
        for xi in [1e-16,1e-14,1e-12,1e-10,1e-8]:
            for width in [2,8]:
                tau=width/m
                E=np.sqrt(2*xi*rho)
                a,b=[yield0(xi,tau,M,q,mult,n) for n in [144,288]]
                assert abs(a-b)<2e-6*max(abs(b),1e-30)+1e-12
                show(tag,xi,width,M/(q*E*tau),pi*M*M/(q*E),b)
    print('xi occupancyPerLogk_Y for Δln k=1 near m/2')
    for xi in [1e-16,1e-14,1e-12,1e-10,1e-8]:
        show('occ',xi,pi**2*rho*xi/(m/2)**4)
    for h in [0,1]:
        r,d=coefficients(0,h)
        v=np.array([.36**2/(4*pi),.65**2/(4*pi),.073566])/(2*pi)
        assert np.allclose(r,-v*np.array([(46+5*h)/9,(14+h)/3,(14+h)/3]))
        assert np.allclose(d,v*np.array([5/3,1,1]))
        for t in [0,.01,.1,.5,1,4]:
            r,d=coefficients(t,h)
            show('hybrid_q2_radial_ReIm_angular_ReIm',h,t,*r.real,*r.imag,*d.real,*d.imag)
        r,d=coefficients(1,h)
        show('widths_over_aa',*(abs(r)**2*np.array([1,3,8])/2))
    # Arb checks for Gaussian magnetic conversions.
    for g in ['106.75','207.25']:
        gs=A(g)
        rho=A('1555848.307')**4/2
        T=(30*rho/gs/A.pi()**2)**A('.25')
        a=A('2.34865e-13')/T*(A('3.90909')/gs)**(A(1)/3)
        B=(2*rho).sqrt()*a*a/A('1.95e-20')
        l=A('1.97327e-16')*2/A('9059.32')/a
        C=B*(l/A('3.08568e22')).sqrt()
        print('g T a B_G l_m B_1Mpc_G',g,*[x.str(10) for x in [T,a,B,l,C]])
        assert C<A('8.2e-18')
