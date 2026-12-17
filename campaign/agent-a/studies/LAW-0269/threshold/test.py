from flint import arb as B, ctx
from scipy.integrate import solve_ivp
from scipy.special import hyp2f1
import numpy as np
import z3
ctx.prec=144
G=B('1555848.307')
f=(B('.938272')*B('2.435e18')).sqrt()
m=B(32).sqrt()*G**2/f
pi=B.pi()
def show(label,*args):print(label,*[x.str(8) if isinstance(x,B) else x for x in args])
def energy(e,chi,k=1):return 2*(m*k/G)**4*chi.sinh()**2/(pi**2*e)
def cert():
    a,b,c,d,x,y,q,h=z3.Reals('a b c d x y q h')
    # Each generator has diagonal squeeze q, antisymmetric frequency h.
    norm=x*x+y*y
    rate=2*x*(q*x+h*y)+2*y*(-h*x-q*y)
    for title,query in [
        ('norm', [q*q>=0,rate*rate>4*q*q*norm*norm]),
        ('vacuum', [a*d-b*c==1,a*a+b*b+c*c+d*d<2]),
        ('angular-control', [c>0,c<=.08,d>=.98,c/(2*d)>.041])]:
        sl=z3.Solver();sl.add(*query)
        z=sl.check();print(title,z);assert z==z3.unsat
    for title,query in [
        ('joint', [(x*y+h*q)**2>(x*x+h*h)*(y*y+q*q)]),
        ('energy', [h*h<=a*b, (a-b)**2+4*h*h>(a+b)**2]),
        ('field', [a>=0,b>=a, b*b*x*x+a*a*y*y>b*b*(x*x+y*y)])]:
        sl=z3.Solver();sl.add(*query)
        z=sl.check();print(title,z);assert z==z3.unsat
    for al in [B('.06'),B('.10')]:
        for delta in [B(14)/3,B(5)]:
            c=al*delta/(2*pi)
            Z=lambda x:1-c*x.log()
            show('alpha,delta,c,width_gg/Gamma_angle',al,delta,c,4*c*c)
            rate=c*(B(2)/3).root(4)/(2*B(12).sqrt()*Z(B(2).root(4)))
            show('local chi/s ceiling',rate)
            H=(2*rate*160).exp()
            show('both classical gain,seed_1pc,seed_tiny; radial vacuum fraction s640',H,H/100,H*B('1e-12'),energy(B('.5'),rate*640))
            assert H/100<B('.9267')
            assert energy(B('.5'),rate*640)<B('.01')
            for es in ['.5','.99','.9999']:
                e=B(es);u=(1-e.sqrt()).root(4);v=(1+e.sqrt()).root(4)
                T=2*pi*e.hypgeom_2f1(B(3)/8,B(7)/8,1)
                chi=(Z(u)/Z(v)).log()
                w=2*pi/T
                show('e,T,chi,chi/T,k1/(Mmin*u),k4/(Mmin*u)',e,T,chi,chi/T,w*m/(60000*u),4*w*m/(60000*u))
                for t in [160,640]:
                    N=int(float(t/T)*2)+1
                    assert (N-1)*T<=2*t and N*T>2*t
                    L=(N*chi/2).min(rate*t)
                    bound=energy(e,L)
                    show('s,half-cycles,chi_bound,n_bound,fraction',t,N,L,L.sinh()**2,bound)
                    assert bound<B('.01')
                need=((e*pi**2*B('.01')/2).sqrt()*(G/m)**2).asinh()
                show('chi_for_1pc,cycles_needed',need,need/chi)
                if es=='.5':show('fraction_19_returns',energy(e,19*chi))
            u=B('.03');half=(Z(u)/Z(B(2).root(4))).log()/2
            show('rise_03,chi,k_cut_00=30000u/m,fraction',half,30000*u/m,energy(B(1),half,30000*u/m))
            for a in [B('.003'),B('.01')]:
                t=B('.2').sqrt()/a
                d=a*a*(t+2)
                L=c*a*a*((1+B(2).sqrt())*t+t*t/2)/(2*(1-d)*Z(1+d))
                show('A,s_10pc_response,d,chi,classical_energy_gain',a,t,d,L,(2*L).exp()-1)
def monodromy(e,c,n,tol):
    T=2*np.pi*hyp2f1(.375,.875,1,e);k=n*np.pi/T
    def rhs(phi,Y):
        r=1+np.sqrt(e)*np.cos(phi)
        dt=r**(-.75)
        u=np.log(r)/4
        du=-np.sqrt(e)*np.sin(phi)/(4*r)
        h=du if c is None else -.5*c*du/(1-c*u)
        return (np.array([[h,k*dt],[-k*dt,-h]])@Y.reshape(2,2)).ravel()
    sol=solve_ivp(rhs,[0,2*np.pi],np.eye(2).ravel(),rtol=tol,atol=tol*.01,method='DOP853')
    assert sol.success
    M=sol.y[:,-1].reshape(2,2)
    assert abs(np.linalg.det(M)-1)<2e-7
    x=max(1,np.linalg.svd(M,compute_uv=False)[0])
    mu=np.arccosh(max(1,abs(M.trace())/2))/T
    return np.array([mu,np.log(x)/T,np.log(np.cosh(2*np.log(x)))/(2*T)])
def numerical():
    for e in [.5,.99,.9999]:
        for tag,c in [('null',0),('sterile',.06*(14/3)/(2*np.pi)),('hybrid',.06*5/(2*np.pi)),('angle',None)]:
            for n in range(1,5):
                a,b=[monodromy(e,c,n,tol) for tol in [2e-10,2e-12]]
                assert np.max(abs(a-b))<1e-6
                print('e tag n mu singular_rate phase_reset_rate',e,tag,n,*['%.7f'%x for x in b])
if __name__=='__main__':cert(); numerical()
