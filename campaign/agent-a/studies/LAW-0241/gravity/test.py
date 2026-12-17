"""Self-consistent background. Benchmark stress closure, not a parameter likelihood."""
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre
import numpy as np
from math import pi,log,sqrt
M,m=2.435e27,.02
hbar,hc=6.582119569e-16,1.973269804593025e-7
H=67.4e3/3.085677581491367e22*hbar
crit=3*M*M*H*H
K=3*M*M*m*m/8
P=m**5/(48*pi*pi)
a0=1/1100
La=.69991
rad=.00009
ob=.3/(1+5.36433)
oc=.3-ob
z,dm,sm,dh,sh,r=np.loadtxt('desi.txt',usecols=(1,2,3,4,5,6)).T
def score(F):
    return np.sum((dm-F*dh)**2/(sm**2+(F*sh)**2-2*F*r*sm*sh))
def coeffs(N):
    t,w=roots_legendre(N*2)
    u=(1+t)/2
    pw=1.
    rows=[]
    for n in range(N+1):
        rows.append(pw*sum(1.5*w*u*u*(u*u/(1+u*u))**n))
        pw*=(n-.5)/(n+1)
    g=np.array(rows)
    g[0]=1
    return g
def run(f,lam,damp,N=40,mode='kick',L=La):
    c=coeffs(N)
    # Cold and radiation controls bypass the spectral pressure
    if mode in ('dust','photon'): c[1:]=0
    cold0=oc*f
    n2=2*np.arange(1,N+1,dtype=float)
    d=-n2*c[1:]
    def rhs(x,y,paid=True):
        a=np.exp(x)
        b=y[5:]
        battery,R,v=y[0:3]
        e=sqrt(v/a**3)
        J=(oc*f*lam if mode=='flat' else lam*battery)/e if paid else 0.
        W=J if mode=='photon' else 0.
        drag=damp*(c@b)/e
        p3=d@(b[:-1]-b[1:])
        dy=np.empty_like(y)
        dy[:5]=(-J,-R+drag+W,-rad/a-R-p3+3*L*a**3,1/e,1/(e*a))
        dy[5:]=-damp*b/e
        dy[5]+=J-W
        dy[6:]+=n2*(b[:-1]-b[1:])
        return dy
    # constant proper power with stop on exhaustion
    def deriv(x,y,paid=True):
        if mode!='flat' or not paid: return rhs(x,y,paid)
        a=np.exp(x)
        J=lam*oc*f*(1-a**3)/sqrt(y[2]/a**3)
        out=rhs(x,y)
        out[0]+=J
        out[5]-=J
        return out
    stop=lambda x,y:y[0]
    stop.terminal=True
    stop.direction=-1
    opts=dict(method='DOP853',rtol=2.e-11 if N==24 else 2.e-12,
              atol=2.e-14 if N==24 else 2.e-15,dense_output=True)
    init=np.r_[cold0,0.,.3+rad/a0+L*a0**3,0.,0.,np.zeros(N+1)]
    sol=solve_ivp(deriv,(log(a0),0),init,events=stop if mode=='flat' else None,**opts)
    assert sol.success
    end=sol.t[-1]
    if end<0:
        ext=solve_ivp(lambda x,y:deriv(x,y,False),(end,0),sol.y[:,-1],**opts)
        assert ext.success
    def at(x):
        return sol.sol(x) if x<=end else ext.sol(x)
    vals=np.array([at(x) for x in np.linspace(log(a0),0,201)]).T
    a=np.geomspace(a0,1,201)
    B=vals[5:]
    S=c@B
    p3=d@(B[:-1]-B[1:])
    assert min(S)>=-2e-9 and min(p3)>=-2e-9 and min(S-p3)>=-2e-9
    assert min(vals[0])>=-2e-9 and min(vals[1])>=-2e-9
    assert max(abs(vals[2]-(.3-cold0+rad/a+L*a**3+vals[0]+vals[1]+S)))<2e-8
    assert max(S+vals[0]+vals[1]-cold0)<2e-8
    def E(zz):return sqrt(at(-log(1+zz))[2]*(1+zz)**3)
    shape=score(np.array([E(x)*(vals[4,-1]-at(-log(1+x))[4]) for x in z]))
    # In the massive daughter, the particle number times m differs from the total energy.
    ratio=(oc-cold0+vals[0,-1]+B[0,-1]*sum(c))/ob
    return np.r_[E(0),67.4*E(.12),shape,ratio,vals[0,-1],S[-1],p3[-1]/3,vals[1,-1],vals[3,-1],np.exp(end)]
def show(label,*v): print(label,*('%.9g'%a for a in v))
def checked(*args,**kw):
    fine=run(*args,**kw)
    coarse=run(*args,N=24,**kw)
    assert np.max(abs(fine-coarse))<1e-6,(args,kw,fine-coarse)
    return fine
null=checked(0,1,1)
print('mode f lambda Gamma E_today H12 AP_score dark_upper battery massive pressure radiation age end_a AP H dark')
def output(mode,f,lam,damp,L=La):
    y=checked(f,lam,damp,mode=mode,L=L)
    s=[int(y[2]<=null[2]+1.e-7),int(abs(y[1]-71.33)<=8.4),int(5.18747<=y[3]<=5.54599)]
    show(mode if L else 'noVac',f,lam,damp,*y,*s)
    return np.array(s)
output('kick',0,1,1)
results=[output('kick',f,lam,damp) for f in [.01,.1,1] for lam in [.1,1,10] for damp in [0,1,10]]
print('screens AP H dark joint',*np.sum(results,axis=0),sum(np.prod(row) for row in results))
for f in [.1,1]:
    output('dust',f,1,0)
    output('photon',f,1,0)
    output('kick',f,1,1,L=0)
    output('flat',f,1,1)
    output('flat',f,10,1)
y=checked(.1,1,1)
nu=crit*H*y[4]/P
show('nu today, R^1/4, maximum duty under Planck density',nu,(nu*K)**.25,nu*K/M**4)
show('rest kernel F(0), present massless-equivalent excess',sum(coeffs(40)),y[7]/rad)
show('massive count rate per Hubble 4-volume',crit*y[4]*sum(coeffs(40))/(m*H**3))
