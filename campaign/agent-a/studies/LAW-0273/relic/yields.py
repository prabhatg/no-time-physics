"""Coannihilation in a decoupled split stress. Energies GeV throughout."""
from parent import kernel,m,v,rad,y,alpha3,H0,H1,F,spec,solve
from math import pi,sqrt,exp,log
from scipy.integrate import solve_ivp,quad
from scipy.special import kve,erfcx
import numpy as np
from flint import ctx,arb as A
from z3 import Solver,Ints,sat,unsat

def rows(name,*r):print(name,*['%.9g'%x for x in r])

a,b,q=Ints('a b q')
for tag,ans,eq in [('odd_scalar_vev',unsat,[a==1]),('even_scalar_vev',sat,[a==0]),('even_bino',unsat,[b==0])]:
    s=Solver()
    s.add(q==1,(a+b+q)%2==0,*eq, a==0 if tag=='even_bino' else b==1)
    print(tag,s.check())
    assert s.check()==ans

N=9059.320649;g=86.25;gy=.36
W=.65**2;B=gy**2
D0=spec('sym')[0]
delta=m-D0[0]
K=kernel(1,False,np.ones(5))[0][:4,:4]
def spectrum(d,z,retune=False):
    v0=sqrt(v*v-2*z*z)
    h=gy*z/sqrt(2)
    U2=(delta-h*h/(d+delta))*(N-m+delta) if retune else y*y*v0*v0/2
    u=sqrt(U2)
    values,V=np.linalg.eigh([[m,u,h],[u,N,0],[h,0,m+d]])
    i=values.argsort()
    assert values[0]<m<values[1]<N+1
    masses=np.r_[values[0],m,m+rad,m+rad,values[1],values[2]]
    probs=V[0]**2
    P=np.zeros((6,4))
    P[[0,4,5],0]=probs;P[1:4,1:4]=np.eye(3)
    if retune:assert abs(masses[0]-D0[0])<1e-8
    assert np.max(abs(P.sum(axis=0)-1))<1e-10
    return masses,P,u*sqrt(2)/v0

def calc(d,z=.1,adjust=False,extra=H0,T=1,screen=1,rate=1.,tol=2e-8,one=False):
    mass,P,yy=spectrum(d,z,adjust)
    l=mass[0]
    h1=pi*sqrt(g*(1+extra)/90)*l*l/F
    C=2*pi*pi*g*l**3/(45*h1)
    qcd=alpha3/pi
    f1=6*W*W+(43+22*qcd)*B*B
    f3=(75+54*qcd)*W*W+12*W*B
    u=mass/l
    temp=T*P.sum(axis=1)*(3*W+B)/16
    def stats(x):
        r=np.sqrt(u*u+temp/x**2)
        b=2*r*r*(kve(2,x*r) if x<1e5 else np.sqrt(pi/(2*x*r))*(1+15/(8*x*r)+105/(128*(x*r)**2)))*np.exp(-x*(r-1))
        if one:b[4]=0
        den=b.sum()
        w=(b@P)/den
        wave=1.
        if screen:
            mu2=(screen*.65*v/2)**2+11*W*(l/x)**2/6
            L=sqrt(pi*x)*erfcx(sqrt(x*mu2)/(2*m))
            wave+=L*((3*W+B)*f1-(W-B)*f3)/(16*pi*(f1+f3))
        J=m*m/(m*m+T*(3*W+B)*(l/x)**2/16)
        sig=rate*wave*J*(w@K@w)
        return 45*x*x*exp(-x)*den/(4*pi**4*g),sig,b[4]/den
    def ode(t,Y):
        x=exp(t);z0,a,_=stats(x)
        return [C*a/x*(z0*z0*exp(-Y[0])-exp(Y[0]))]
    def event(t,Y):return exp(Y[0])-2*stats(exp(t))[0]
    sol=solve_ivp(ode,(log(14),log(500)),[log(stats(14)[0])],method='Radau',rtol=tol,atol=1e-12,events=event)
    assert sol.success
    tail=quad(lambda a: stats(1/a)[1]*1e9,0,1/500,epsabs=1e-12,points=[1e-6,1e-5,1e-4])[0]*1e-9
    Y=1/(exp(-sol.y[0,-1])+tail*C)
    xf=exp(sol.t_events[0][0])
    return [2.742e8*l*Y, xf, stats(xf)[2],(m-l)*1e3,P[4,0],yy]
print('tag Omega xfreeze bino_share gapMeV bino_active y')
results={}
for key,d,kw in [
    ('parentBare',30,dict(z=0,one=True,T=0,screen=0)),('parent',30,dict(z=0,one=True)),
    ('ten',10,{}),('nominal',30,{}),('sixty',60,{}),('far',150,{}),('tuned',30,dict(adjust=True)),
    ('stronger',30,dict(z=1)),('weak',30,dict(z=.01)),
    ('otherHistory',30,dict(extra=H1)),('bare',30,dict(T=0,screen=0)),
    ('halfScreen',30,dict(screen=.5)),('doubleScreen',30,dict(screen=2)),('twoThermal',30,dict(T=2)),
    ('slow',30,dict(rate=.9)),('fast',30,dict(rate=1.1)),('fine',30,dict(tol=7e-10))]:
    r=calc(d,**kw)
    rows(key,*r);results[key]=r
assert abs(results['fine'][0]/results['nominal'][0]-1)<1e-4
assert abs(results['parentBare'][0]/solve('sym')[-1]-1)<1e-6
assert results['nominal'][0]>results['parent'][0] and results['tuned'][0]>results['parent'][0]

ctx.prec=180
def num(x):return A(str(x))
def rate(d,z):
    # Freeze the reference T=m/27, compare vacuum neutrino width to H.
    # deltaB via positive fixed point lambda=m+d+h²/(d+deltaB+u²/(N−lambda)).
    m0=A(1100);n0=num(N);d=num(d);z=num(z)
    h2=num(gy)**2*z*z/2
    u2=num(y)**2*(246**2-2*z*z)/2
    def fn(s):return s*(d+s+u2/(n0-m0-d-s))-h2
    lo=A(0);hi=A(1)
    for _ in range(100):
        mid=(lo+hi)/2
        if fn(mid)>0:hi=mid
        else:lo=mid
    assert fn(lo)<0 and fn(hi)>0
    p=lo.union(hi)
    f=1/(1+h2/(p*p)+u2/(n0-m0-d-p)**2)
    width=(1/(2*A(246)**4))*f*(d+p)**5/(60*A.pi()**3)
    H=A.pi()*(num(g)*(1+num(H0))/90).sqrt()*(m0/27)**2/num(F)
    print('beta_ratio',d.str(4),z.str(4),f.str(9),width.str(9),(width/H).str(9))
    if z>num(.09) and d>29:assert width/H>100
for pair in [(10,.1),(30,.1),(30,.01),(30,.001),(60,.1)]:rate(*pair)

# Additional split-population test. Constant radiation history and M1=1130.
def two(z=.1,scale=1.,tol=2e-8,start=14.):
    mass,P,_=spectrum(30,z)
    l=mass[0];wq=P[4,0];br=mass[4]-m
    GF=1/sqrt(2)/v**2
    beta_rate=scale*GF**2*wq*br**5/(60*pi**3)
    h1=pi*sqrt(g*(1+H0)/90)*l*l/F
    C=2*pi*pi*g*l**3/(45*h1)
    qcd=alpha3/pi
    f1=6*W*W+(43+22*qcd)*B*B
    f3=(75+54*qcd)*W*W+12*W*B
    u=mass/l
    temp=P.sum(axis=1)*(3*W+B)/16
    def rates(x):
        r=np.sqrt(u*u+temp/x**2)
        b=2*r*r*(kve(2,x*r) if x<1e5 else np.sqrt(pi/(2*x*r))*(1+15/(8*x*r)+105/(128*(x*r)**2)))*np.exp(-x*(r-1))
        bino=b[4];b[4]=0.
        den=b.sum()
        w=np.array([(b@P)/den,P[4]])
        mu2=(.65*v/2)**2+11*W*(l/x)**2/6
        L=sqrt(pi*x)*erfcx(sqrt(x*mu2)/(2*m))
        wave=1+L*((3*W+B)*f1-(W-B)*f3)/(16*pi*(f1+f3))
        J=m*m/(m*m+(3*W+B)*(l/x)**2/16)
        A=C/x*1e-12*wave*J*(w@K@w.T)
        D=x*x*beta_rate/h1*kve(1,x*r[4])/kve(2,x*r[4])
        eq=1e12*45*x*x*exp(-x)/(4*pi**4*g)
        return den*eq,bino*eq,A[0,0],A[1,1],A[0,1],D,bino/den
    def rhs(t,state):
        a,b,k,s,c,d,r=rates(exp(t))
        p,q=state
        loss=c*(p*q-a*b)
        gain=d*(q-r*p)
        return k*(a-p)*(a+p)-loss+gain,s*(b-q)*(b+q)-loss-gain
    def jac(t,state):
        a,b,k,s,c,d,r=rates(exp(t))
        p,q=state
        return [[-2*k*p-c*q-d*r,-c*p+d],[-c*q+d*r,-2*s*q-c*p-d]]
    sol=solve_ivp(rhs,(log(start),log(1250)),rates(start)[:2],method='Radau',jac=jac,rtol=tol,atol=tol*1e-5,t_eval=np.log([27,50,1250]))
    assert sol.success
    p,q=sol.y[:,-1]
    assert abs(q/p)<1e-8 and abs(q)<1e-10
    # Integrate late annihilation for the L system after residual bino decays.
    tail=quad(lambda a:rates(1/a)[2]/a,0,1/1250,epsabs=1e-10,points=[1e-6,1e-5,1e-4])[0]
    return [2.742e8*l*1e-12/(1/(p+q)+tail),*sol.y[1,:2],0.]
print('beta_only tag Omega binoYield27_50_1250_times1e12')
for z in [.1,.01,.001]:
    res=two(z)
    ref=two(z,tol=1e-9)
    assert abs(res[0]/ref[0]-1)<1e-4
    rows(z,*res)
    rows('start18',*two(z,start=18))
    rows('rate4x',*two(z,scale=4))
