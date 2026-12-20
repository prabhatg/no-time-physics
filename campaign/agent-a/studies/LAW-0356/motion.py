"""A deformable loop, return flux and one collective frame coordinate."""
from math import pi,sin,cos,exp,sqrt,log
import numpy as np
from scipy.optimize import root
from scipy.integrate import solve_ivp
from flint import arb,ctx
ctx.prec=180
p0=781/840-pi/30;eta=-29/21/p0;q=exp(-1)/2;K=4;beta=2*q*p0/47
nodes,w=np.polynomial.legendre.leggauss(16);nodes=(nodes+1)/2;w=w/2
def gate(x):
    R=exp(4*x);assert 0<R<sqrt(2)
    # integrate the low polynomial up to R exactly, then correct the faces
    p=1.;r=s=0.
    for n,c in enumerate([4*pi,-6*pi,8.,-1.],start=3):
        t=2*c*R**n/(n*(n+1)*(n+2))
        p-=t;r-=4*n*t;s-=16*n*n*t
    if R>1:
        u=1+(R-1)*nodes
        v=u[:,None]-(u[:,None]-1)*nodes**2
        t=np.sqrt(np.maximum(u[:,None]**2-v**2,0))
        cap=24*u*(((1-v)*(pi/2-2*t+t*t/2)*2*(u[:,None]-1)*nodes)@w)
        z=u/R
        P,Q,S=(R-1)*(np.array([(1-z)**2,8*z*(1-z),-32*z*(1-2*z)])@(w*cap))
        p+=P;r+=Q;s+=S
    return q*np.array([p,r,s])
def data(x,a,b,L=None):
    p,r,s=gate(x);d=47-2*cos(a);G=log(d/45);J=2*sin(a)/d
    h=0. if L==None else L;z=0. if L==None else beta*exp(h*x)
    c=cos(a-b);f=np.array([r*G,h*z*(1-cos(a)),K*x])
    V=K*x*x/2+p*G+z*(1-cos(a))+1-c
    H=np.array([[K+s*G+h*h*z*(1-cos(a)),r*J+h*z*sin(a)],[r*J+h*z*sin(a),p*(2*cos(a)/d-J*J)+z*cos(a)+c]])
    return V,p*J,f,np.array([sum(f),p*J+z*sin(a)+sin(a-b)]),H
def relaxed(b,L=None):
    o=root(lambda y:data(*y,b,L)[3],[0,b],tol=1e-12)
    assert max(abs(o.fun))<1e-11
    return o.x
def show(*a):print(*('%.10g'%v if abs(v)>1e-13 else '0' for v in a))
pa=arb(781)/840-arb.pi()/30
ea=-arb(29)/21/pa
print('Arb static eta and fraction per unit slope')
print(ea,1/(-ea))
assert (1/(-ea)).rad()<arb('1e-45')
print('fixed shape fractions at pi/2, pi/3, 2pi/3, relative deviance, plus penalty')
for L in [0.,1.,-eta]:
    frac=[L/(-eta)*(47-2*cos(a))/47 for a in [pi/2,pi/3,2*pi/3]]
    score=sum(((1-f)/.01)**2 for f in frac)
    show(L,*frac,score,score+2*int(L==-eta))
print('L=-99 means absent. L x a J rawF_m rawF_g rawF_k slopes/(3J) m g k')
b=pi/2
for L in [None,0.,1.,-eta]:
    x,a=relaxed(b,L)
    V,J,f,g,H=data(x,a,b,L)
    da=np.linalg.solve(H,[0.,cos(a-b)])
    dF=np.array([H[0]@da-K*da[0],0.,K*da[0]])
    if L!=None:
        dF[1]=L*beta*exp(L*x)*(L*(1-cos(a))*da[0]+sin(a)*da[1])
        dF[0]-=dF[1]
    def forces(t):return data(*relaxed(t,L),t,L)[2]
    assert np.linalg.norm((forces(b+.00001)-forces(b-.00001))/.00002-dF)<1e-9
    assert abs(sum(dF))<1e-12
    show(-99. if L==None else L,x,a,J,*f,*(dF/(3*J)))
    if L==None:print('within one percent of frozen?',abs(dF[0]/J/eta-1)<.01)
x,a=relaxed(b);V,J,f,g,H=data(x,a,b)
print('clamped frequencies'); show(*np.sqrt(np.linalg.eigvalsh(H)))
print('omega shape per radian, phase per radian, force per radian, worst fractional shape error')
for om in [.5,1.5]:
    amp=.0001;pred=np.linalg.solve(H-om*om*np.eye(2),[0,cos(a-b)])
    def rhs(t,y):
        x,a,v,w=y
        return np.r_[v,w,-data(x,a,b+amp*cos(om*t))[3]]
    grid=np.linspace(0,2*pi/om,257)
    o=solve_ivp(rhs,[0,grid[-1]],np.r_[np.array([x,a])+amp*pred,0.,0.],t_eval=grid,rtol=1.e-11,atol=1.e-14,method='DOP853')
    err=max(abs(o.y[0]-x-amp*pred[0]*np.cos(om*grid)))/(amp*abs(pred[0]))
    show(om,*pred,om**2*pred[0],err);assert err<.01
def system(y,C):
    x,a,b=y
    V,J,f,g,H=data(x,a,b)
    c=cos(a-b)
    return V+C*(1+cos(2*b)),np.r_[g,-sin(a-b)-2*C*sin(2*b)],np.array([[*H[0],0],[*H[1],-c],[0,-c,c-4*C*cos(2*b)]]),J
print('C, x,a,b, J, Jsin b, frequencies, harmonic energy times 6.377 with hbar=.35, relic')
for C,init in [(0,[0,0,0]),(.25,[0,b,b]),(.25,[0,-b,-b])]:
    o=root(lambda y:system(y,C)[1],init,tol=1e-12)
    val,g,h,j=system(o.x,C)
    freq=np.sqrt(np.linalg.eigvalsh(h));assert min(freq)>0 and max(abs(g))<1e-12
    m=.35*min(freq)*6.377
    show(C,*o.x,j,j*sin(o.x[2]),*freq,m,m*.001*7.52/10536.7)
print('unlock C, initial phase, min/max reference, final J, energy drift <1e-9, max momentum balance error <1e-8')
for C in [0.,.25]:
  for b0 in [pi/2,pi/3,-pi/2]:
    start=np.r_[relaxed(b0),b0,0.,0.,0.,0.]
    def rhs(t,y):
        f=system(y[:3],C)[1]
        return np.r_[y[3:6],-f,f[0]]
    o=solve_ivp(rhs,[0,12],start,rtol=2e-10,atol=2e-12,method="DOP853",t_eval=np.linspace(0,12,121))
    E=np.array([system(y[:3],C)[0]+np.dot(y[3:6],y[3:6])/2 for y in o.y.T])
    k=max(abs(o.y[3]+o.y[6]));assert o.success and np.ptp(E)<1e-9 and k<1e-8
    show(C,b0,min(o.y[2]),max(o.y[2]),system(o.y[:3,-1],C)[3],1,1)
