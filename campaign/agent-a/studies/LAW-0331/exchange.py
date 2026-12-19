import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from response import cell,predict,state,prob,spectrum
from displaced import direct,equilibrium
from contact import read
cells=[cell(0,6,1),cell(1,6,.75)]
for b in (.25,.255,.30):
    curves=[]
    for sub in [cells[:1],cells[1:],cells]:
        S,D,la,Kt,K,Ksep,Kp,J,e=predict(sub,b)
        y,j=direct(sub,S,D,la,.01)
        assert abs(y-K)<1e-6 and abs(j-J)<1e-5
        curves.append(y)
    print('beta isolated and shared displaced, shared predicted, loss, J',b,*curves,K,Ksep-K,J)
    print('both positive to negative',min(curves[:2])>0 and K<0)
b=.25
k,v,z,_=read(cells[0],b);l,w,r,_=read(cells[1],b)
g=(z-r)/b;h=(1/v+1/w)/b**3;ks=k+l;loss=g*g/h;kc=ks-loss
assert min(k,l)>0 and kc<0
tau=2.
root=brentq(lambda s:(s*s+ks)*(1+s*tau)-loss,0,1)
print('g h Ksep Kcommon positive root',g,h,ks,kc,root)
# With fixed inertia 1. Quadratic available energy loss is restored as heat.
def dyn(t,y):
    x,u,s,d=y
    F=g*x+h*s
    return u,-ks*x-g*s,-F/(tau*h),F*F/(tau*h)
a=solve_ivp(dyn,[0,120],[1e-6,0,0,0],method='DOP853',rtol=1e-11,atol=1e-17,t_eval=[0,90,120])
x,u,s,d=a.y
total=(u*u+ks*x*x+h*s*s)/2+g*x*s+d
rate=np.log(x[-1]/x[1])/30
print('growth balance drift final strain',rate,max(abs(total-total[0])),x[-1])
assert abs(rate-root)<1e-5 and np.ptp(total)<1e-13
# Prescribed oscillatory strain. Infer coefficients by projection after transient.
om=1/tau
period=2*np.pi/om
t=np.linspace(10*period,11*period,1024,endpoint=False)
p=solve_ivp(lambda t,s:-(s+g*np.cos(om*t)/h)/tau,[0,11*period],[0.],t_eval=t,rtol=1e-11,atol=1e-13)
cos=np.cos(om*t);sin=np.sin(om*t)
force=ks*cos+g*p.y[0]
pair=np.array([2*force@cos,-2*force@sin])/len(t)
print('in phase and loss',*pair,'predicted',ks-loss/2,loss/2)
assert max(abs(pair-[ks-loss/2,loss/2]))<1e-9
print('isolated angular frequency, offset -.01 shared',np.sqrt(ks),kc+.01)
# Clock record model for the thermal-weighted frequency. Four independent counts.
rng=np.random.default_rng(33104)
d=.001
def gaps(c):
    p=prob(spectrum(c,1),b)
    def rms(L):
        E=spectrum(c,L)
        return np.sqrt(p@((E-p@E)**2))
    return np.array([rms(np.exp(i*d))/rms(1) for i in [-1,1]])
Y=np.array([gaps(c) for c in cells])
expected=np.diff(np.log(Y),axis=1).ravel()@[1,-1]/(2*d)
edge=np.sqrt(ks*(1/v+1/w)/b)
print('slope difference and sign threshold',expected,edge)
for f in (1,64):
    C=rng.poisson(Y*1e6*f,size=(4096,2,2)).sum(0)
    m=np.diff(np.log(C),axis=1).ravel()@[1,-1]/(2*d)
    se=np.sqrt((1/C).sum())/(2*d)
    L=b*m*m/(1/v+1/w)
    print('exposure delta SE loss K_est SE_to_threshold',f,m,se,L,ks-L,(abs(m)-edge)/se)
    assert abs(m-expected)<5*se
print('nominal factor at 5SE with exact isolated baselines',(5/(np.sqrt(4096e6)*d*(expected-edge)))**2)
# A third identical hidden sector changes both stiffness and heat sharing.
print('one extra U1 shared K',predict(cells+cells[:1],b)[4])
# Curvature crossing temperatures using state data only.
def common(b):
    k,v,z,_=read(cells[0],b);l,w,r,_=read(cells[1],b)
    return k+l-b*(z-r)**2/(1/v+1/w)
if common(.3)>0:print('exploratory crossing beta',brentq(common,.25,.30))
