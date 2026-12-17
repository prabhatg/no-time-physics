from direct import *
from scipy.integrate import quad
from scipy.stats import norm
import z3
def report(key,*args):
    print(key,*[f'{v:.8g}' for v in args])
def test(name,*terms,answer=z3.unsat):
    solver=z3.SolverFor('QF_NRA')
    solver.add(*terms)
    check=solver.check()
    print(name,check)
    assert check==answer
a,b,h,g,x,y,z,t=z3.Reals('a b h g x y z t')
test('coherent repair',a*x+b*y==0,h*x+g*y==0,a*g!=b*h,z3.Or(x!=0,y!=0))
test('unequal transfer',a*b!=0,z!=t,a*b*z==a*b*t)
test('all arbitrary sidebands impossible',x+y==1,a*b!=0,z!=t,a*(x+y*t)==0,b*(x+y*z)==0)
test("coherent initial cancellation lost",a>0,b>0,h<0,g>0,h+g==0,a!=b,a*h+b*g==0)
test('two local gradient invariants reproduce three lines',a+b*x==x*x,a+b*y==y*y,a+b*z==z*z,x<y,y<z)
test("common hidden density canceled but antisymmetric survives",a>0,b<0,a+b==0,a-b!=0,answer=z3.sat)
test("unobserved shear draws signal",a>0,b<0,x>a,b*x+y==a,y>0,answer=z3.sat)

scale=1000
a0=-span
B,H,Ht,Y,n,rho=bg(a0,scale)
u,v=Y
R=rho/p
K=np.diag(Y**2*(6*Y-3+2*Y*R))+3*c*np.outer(Y**2,Y**2)
D=np.linalg.det(K)
k0=B*np.sqrt((6*u*v*v+np.sqrt(36*u*u*v**4+16*u*v*D))/(8*u*v))
half=np.pi/(4*k0)*np.array([1.,3.])
eps=1.e-5
target=3+norm.ppf(.9)
sigma=1.e-6
report('k*, widths, wave length',k0,*half,2*np.pi/k0)
def jac(k):
    return -geometry(a0,scale,k)[0,4:6]/u
def light(i,N):
    B,H,_,y,n,_=bg(N,scale)
    return n[i]/(y[i]*B*H)
def integral(i,b):return quad(lambda z:light(i,z),a0,b,epsabs=1.e-11)[0]
for i in (0,1):
    total=integral(i,span)
    report('leaf, light radius over whole interval, latest release N for two apertures',i,total,*[brentq(lambda t:total-integral(i,t)-r,a0,span) if r<total else -99 for r in half])
def local(k):
    z=(k/B)**2
    l=R/(6*(H/Y))
    return (3*c*v**3*l[1]/(u*H))*(D+6*u*v*v*z-4*u*v*z*z)/D
def mode(k,tol):
    def rhs(N,y):return (geometry(N,scale,k)@y.reshape(8,2)).ravel()
    sol=solve_ivp(rhs,(a0,span),I[:,4:6].ravel(),rtol=tol,atol=tol*1.e-3,method='DOP853',dense_output=True)
    assert sol.success
    def R(N):return -sol.sol(N).reshape(8,2)[0]/bg(N,scale)[3][0]
    vals=np.array([jac(k),R(a0+.001)/.001,R(a0+.01)/.01,R(span)])
    maximum=np.zeros(6)
    for t in np.linspace(a0,span,31):
        B1,H1,_,y,n,_=bg(t,scale)
        q=k/B1
        M,X,A,b=geometry(t,scale,k,True)
        h=.0001
        def Xmap(dt):return geometry(t+dt,scale,k,True)[1]
        alph=A+H1/n[:,None]*((Xmap(h)-Xmap(-h))/(2*h)+X@M)
        W=sol.sol(t).reshape(8,2)
        # Sum absolute values for simultaneous L and R input.
        samples=[I[:2],(H1/y)[:,None]*X,alph,(y/(q*n))[:,None]*b,I[4:6],(q/y)[:,None]*(X+I[2:4])]
        maximum=np.maximum(maximum,[max(np.sum(abs(m@W),axis=1)) for m in samples])
    return vals,maximum
def attempts(snr):
    return 5*int(np.ceil((target/snr)**2/4))
globalmax=np.zeros(6)
for frac in [0,.01,.1,.2]:
    ks=k0*np.array([1-frac,1+frac])
    W=np.sinc(np.outer(half,ks)/np.pi)
    report('band and aperture condition',frac,np.linalg.cond(W) if frac else np.inf)
    modes=[]
    for k in ks:
        vals,mx=mode(k,1.e-11)
        vals2,_=mode(k,1.e-9)
        assert np.max(abs(vals-vals2))<1.e-6
        globalmax=np.maximum(globalmax,mx)
        assert abs(vals[0,1]-local(k))<1.e-10
        modes.append(vals)
    M=np.stack(modes)
    # Coherent visibility versus one fitted shear coefficient times q².
    law=jac(k0)[0]*(ks/k0)**2
    report('initial visible slope by line, Einstein stress control',*M[:,0,0],*law)
    # Two free amplitudes for hidden waves. A second epoch tests the one-time alias.
    noise=np.array([np.sqrt(2)*sigma/.01,np.sqrt(2)*sigma])
    design=[]
    for j,d in enumerate([0,.001,.01,2*span]):
        gain=W@M[:,j,:]/2
        l,r=gain.T
        assert np.all(abs(r)<1.e-9) if frac==0 and j==0 else True
        report('gate, visible 1 2, hidden 1 2, worst hidden 1 2',d,*l,*r,*(abs(W*M[:,j,1])@np.ones(2)/2))
        if j==0 and frac>0:assert np.all(abs(r)>1.e-6)
        if j in [2,3]:
            err=noise[j-2]
            if not frac:
                print("one gate rank one, infinite attempts without a bound on the hidden seed")
                continue
            det=np.linalg.det(gain)
            snr=abs(det)/np.linalg.norm(r)*eps/err
            report('coherent fit det, condition, SNR, attempts',det,np.linalg.cond(gain),snr,attempts(snr))
            # Independent pairs of endpoint differences with fresh initial readings.
            design.append(np.column_stack([l,W*M[:,j,1]/2])*eps/err)
    if frac>0:
        G=np.vstack(design)
        # Remove two hidden seeds independently.
        proj=G[:,0]-G[:,1:]@np.linalg.lstsq(G[:,1:],G[:,0],rcond=None)[0]
        assert np.linalg.matrix_rank(G)==3 and np.linalg.norm(proj@G[:,1:])<1.e-8
        snr=np.linalg.norm(proj)
        report('joint Fisher conditional on fitting two hidden amplitudes, condition, attempts',snr**2,np.linalg.cond(G),attempts(snr))
        mimic=np.linalg.solve(G[:2,1:],G[:2,0])
        report('hidden amplitudes aliasing a visible unit at .01, final disagreement (sigma)',*mimic,*((G[2:,1:]@mimic)-G[2:,0]))
report('weak sampled maxima d, transverse, lapse, physical shift, density, velocity',*(eps*globalmax))

# Exploratory hardware and transfer checks.
def time(t):
    B,H,Ht,y,n,rho=bg(t,scale)
    return n[0]/H
for d in [.001,.01]:
    duration=quad(time,a0,a0+d)[0]
    # One-way optical legs, no reception lag included in detector resolution
    L=duration/2
    # radius difference per inferred R is L^2 / 12
    N=(12*.01/(L**2*sigma))**2
    omega=10/L
    # parent weak benchmark G mu^2=1e-12, m^2/mu^2=13.1779289617
    gamma=1.e-12*13.1779289617/p
    report('dN duration leg omega/m samples per axis, two-axis 2G_E/R',d,duration,L,omega,N,4*gamma*N*omega/L)
for f in [.01,.1,.2]:
    def signal(k):
        lines=k*np.array([1-f,1+f])
        return np.sinc(np.outer(half,lines)/np.pi)@np.array([local(l) for l in lines])/2
    centers=[]
    for j in range(2):
        line=np.linspace(k0/(1+f),k0/(1-f),1001)
        vals=np.array([signal(z)[j] for z in line])
        ids=np.where(vals[:-1]*vals[1:]<=0)[0]
        if len(ids)==0:
            report('b, aperture, no crossing on sampled grid, min',f,j+1,vals.min())
            continue
        i=ids[0]
        x=brentq(lambda z:signal(z)[j],line[i],line[i+1])
        centers.append(x)
        report('b, aperture, exact slope retune, leakage other',f,j+1,x,signal(x)[1-j])
    if len(centers)==2:assert abs(centers[0]-centers[1])>1.e-7
# Initial response local gradient polynomial in (k/k*)². Equal-calibration derivative fit.
coeff=np.linalg.solve(np.vander(np.array([.6,1.,1.4])**2,3,increasing=True),np.array([jac(t*k0) for t in [.6,1.,1.4]]))
for j in range(2):report('polynomial column',j,*coeff[:,j])
for t in np.linspace(.4,1.7,30):
    assert max(abs(np.array([1,t**2,t**4])@coeff-jac(t*k0)))<1.e-9
