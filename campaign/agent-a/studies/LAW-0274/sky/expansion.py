"""Homogeneous model competition. Continuous B integrated analytically at every node."""
from flint import arb as R,ctx
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre
from scipy.optimize import brentq,minimize_scalar
import numpy as np
ctx.prec=210
def say(tag,*args):
    print(tag,*[a.str(9) if isinstance(a,R) else '%.9g'%a if isinstance(a,float) else a for a in args])
z,dm,em,dh,eh,rho=np.loadtxt('pairs.dat').T
assert sum(z>=1.5)==1
data=np.array([dm,dh]).T
inv=np.array([np.linalg.inv([[x*x,x*y*p],[x*y*p,y*y]]) for x,y,p in zip(em,eh,rho)])
def universal(step):
    def ode(logs,y):return 4/3*((1+np.exp(logs)/np.sqrt(y))**(-.5)-4.5*y)
    v=solve_ivp(ode,[-24,3],[2/9],dense_output=True,max_step=step,method='DOP853',rtol=2e-13,atol=1e-15)
    assert v.success
    return lambda s:v.sol(np.log(np.asarray(s).reshape(-1))).reshape(np.shape(s))
Y=universal(.08)
def init(o):
    return brentq(lambda s: s/np.sqrt(Y(s))-(1-o)/o,1e-4,15,xtol=1e-14)
def K(o):return init(o)*o**.75
unit=brentq(lambda o:K(o)-1/3,.05,.99)
def invE(o,s,z):
    a=1/(1+z)
    if s==0:return (o/a**3+1-o)**(-.5)
    v=s*a**.75
    return a**1.5/(o*(1+v/np.sqrt(Y(v))))**.5
def template(o,c,n=32):
    g,w=roots_legendre(n)
    s=init(o) if c else 0
    return np.array([((invE(o,s,z[:,None]*(g+1)/2))@w)*z/2,invE(o,s,z)]).T
def quadratic(o,c,count,ng=32):
    u=template(o,c,ng)[:count]
    d=data[:count];i=inv[:count]
    aa=np.einsum('ij,ijk,ik',u,i,u)
    best=np.einsum('ij,ijk,ik',u,i,d)/aa
    r=d-best*u
    score=np.einsum('ij,ijk,ik',r,i,r)
    return aa,best,score
def fit(c,count,prior,ng=32):
    lo,hi,L,U=prior
    def f(o):
        a,b,x=quadratic(o,c,count,ng)
        return x+a*(b-np.clip(b,L,U))**2
    o=unit if c==2 else min([lo,hi,minimize_scalar(f,bounds=(lo,hi),method='bounded',options={'xatol':1e-12}).x],key=f)
    b=np.clip(quadratic(o,c,count,ng)[1],L,U)
    s=init(o) if c else 0
    j=Y(s)/np.sqrt(o) if c else 0
    w=-1+1/(6*j) if c else -1.
    return o,b,f(o),w,(1+3*w*(1-o))/2
def integrated(a,b,x,l,u):
    # input binary64 conditional on numerical distances
    h=(R(float(a))/2).sqrt()
    return ((-R(float(x))/2).exp()*R.pi().sqrt()/(2*h*(u-l))
            *((h*(u-R(float(b)))).erf()-(h*(l-R(float(b)))).erf()))
def evidence(c,count,prior,n,ng=32):
    lo,hi,L,U=prior
    g,w=roots_legendre(n)
    nodes=[(unit,1)] if c==2 else zip(lo+(g+1)*(hi-lo)/2,w/2)
    total=R(0)
    for o,p in nodes:
        a,b,x=quadratic(o,c,count,ng)
        total+=R(float(p))*integrated(a,b,x,L,U)
    assert total>0
    return total.log()
def execute():
    global Y
    say('unit Ω B-independent K',unit,K(unit))
    for o in (.1,.15,.3,unit,.5,.6):
        s=init(o);Y0=Y(s)
        # independent physical-time acceleration variable, initial asymptotic value
        def rhs(t,y):
            a=np.exp(t);i=y[0]
            return [a**3/np.sqrt(o/a**3+K0/np.sqrt(i))]
        K0=K(o)
        v=solve_ivp(rhs,[-20,0],[np.exp(-90)*2/(9*np.sqrt(o))],method='DOP853',rtol=5e-12,atol=1e-48,max_step=.04,dense_output=True)
        j=v.sol(-np.log(1+z))[0]
        assert np.max(abs((o*(1+z)**3+K0/np.sqrt(j))**(-.5)-invE(o,s,z)))<2e-10
        say('Omega K I0 w0',o,K0,Y0/np.sqrt(o),-1+np.sqrt(o)/(6*Y0))
    for prior in [(.15,.5,20,40),(.1,.6,15,45)]:
        for count in [5,6]:
            for c in range(3):
                o,b,chi,w0,q0=fit(c,count,prior)
                say('fit prior data model Ω B chi² w0 q0 AIC',prior,count,c,o,b,chi,w0,q0,chi+2*(1 if c==2 else 2))
                if count==5:say('reserved DM DH at training optimum',*(template(o,c)[-1]*b))
        ln=[]
        for n,ng,step in [(112,24,.08),(224,40,.052)]:
            Y=universal(step)
            vals=np.array([[evidence(c,k,prior,n,ng) for k in [5,6]] for c in range(3)],dtype=object)
            for i,(t,a) in enumerate(vals):
                say('nodes model lnZtrain lnZall lnPred lnBFtrain/U lnBFall/U lnPredRatio/U',n,i,t,a,a-t,t-vals[0,0],a-vals[0,1],a-t-vals[0,1]+vals[0,0])
            ln.append(vals)
        assert max(abs(float(r)) for r in (ln[0]-ln[1]).ravel())<1.e-5
if __name__=='__main__':execute()
