import numpy as np
from scipy.special import kv,ndtri,logsumexp
from scipy.optimize import minimize_scalar,brentq
from background import p,r,m,state
# Tracer redshifts with the visible metric. Use the parent's rational event.
y=m.mpf('1.003')
x=p/r*(y**3-1)
el=p*x
er=p*y*y*(x+3*y*y-3*y)
eh=el+er
f=er/eh
t=np.arange(7,14,dtype=float)/10
def record(T):
    def obs(B):return state(eh/B**4,f,4)
    B=m.findroot(lambda u: u*obs(u)[1]*m.mpf(str(T))-1,m.mpf(1)/m.mpf(str(T)))
    z=obs(B)
    return float(1/B**4),float(z[8]),float(m.sqrt(z[0]/3)/z[1])
def show(row):return ' '.join('%.9g'%v for v in row)
F,C,H=np.array([record(v) for v in t]).T
print('witness E/p f',show([eh/p,f]))
print('tracer',show(t))
print('F',show(F))
print('C',show(C))
print('H/sqrt(s)',show(H))
print('E/p, C, GR equivalent P/e, H_L/sqrt(s) at f=.84375')
for value in ['.01','.1','.3','1']:
    z=state(p*m.mpf(value),m.mpf('.84375'),4)
    print(show([float(value),z[8],(1-z[8])/3,m.sqrt(z[0]/3)/z[1]]))
# HotQCD Table I, arXiv 1407.6387. Central selected rows. Radiation diluent e/T^4=5.675
Tb=np.arange(140,261,20)
I=np.array([1.46,2.76,3.74,4.05,3.94,3.69,3.44])
e=np.array([3.05,5.19,7.33,8.89,9.93,10.68,11.28])
g=5.675
entropy=(4*e-I+4*g)/3
tag=Tb/200*(entropy/entropy[3])**(1/3)
print('thermal tag',show(tag))
assert tag[0]<t[0] and tag[-1]>t[-1]
qcd=np.interp(t,tag,I/(e+g))
print('crossover fraction',show(qcd))
# A single Maxwell-Boltzmann degree against the same spectators
def threshold(z):
    def theta(T):
        u=z/T
        P=u**2*kv(2,u)/(2*np.pi**2)
        I=u**3*kv(1,u)/(2*np.pi**2)
        e=3*P+I+g
        return I/e,(4*e-I)/3
    def read(t):
        T=brentq(lambda x:x*(theta(x)[1]/theta(1)[1])**(1/3)-t,t*.5,2*t)
        return theta(T)[0]
    return np.array([read(v) for v in t])
print('threshold fraction',show(threshold(4)))
raw={'QCD':qcd,'running-QCD':(1+.2*np.log(t))**-2,'running-QED':(1-.002*np.log(t))**-2,'threshold':threshold(4),'dark':np.zeros_like(C),'leaf':C}
shape={k:(u/u[3] if u[3] else u) for k,u in raw.items()}
# Equal-time correlated Gaussian channel design with fixed missing pattern
S=np.array([[.06**2,.25*.06*.08],[.25*.06*.08,.08**2]])
G=np.ones(2)@np.linalg.solve(S,np.ones(2))
assert abs(G-(1/.06**2+1/.08**2-.5/(.06*.08))/(1-.25**2))<1e-8
print('Fisher C per retained pair, leaf amplitude per block',show([G,G*(shape['leaf']@shape['leaf'])]))
def reject(v,offset=False):
    A=np.column_stack([v,np.ones(7)]) if offset else v[:,None]
    fit=np.linalg.lstsq(A,C,rcond=None)[0]
    d=C-A@fit
    assert np.linalg.norm(A.T@d)<1e-10
    J=G*(d@d)
    attempts=int(5*np.ceil((3+ndtri(.9))**2/(4*J))) if J>1e-20 else -1
    return fit[0],J if J>1e-20 else 0.,attempts
def evidence(v,prior=.05):
    W=G*40
    alpha=1+prior**2*W*(v@v)
    lr=.5*((prior*W*(C@v))**2/alpha-np.log(alpha))
    M=np.eye(7)+prior**2*W*np.outer(v,v)
    assert abs(lr-.5*(W*(C@C-C@np.linalg.solve(M,C))-np.linalg.slogdet(M)[1]))<1e-9
    return lr
print('template, fitted midpoint, J, attempts, with-offset attempts, log10BF vs null')
for k,v in shape.items():
    print(k,show([*reject(v),reject(v,True)[2],evidence(v)/np.log(10)]))
for prior in [.02,.05,.1]:
    ll=[evidence(v,prior) for k,v in shape.items() if k not in ('dark','leaf')]
    print('prior, log10 BF leaf vs thermal mixture',show([prior,(evidence(shape['leaf'],prior)-logsumexp(ll)+np.log(len(ll)))/np.log(10)]))
print('searched mass ratio, fitted midpoint, J, attempts and offset attempts')
ms=np.geomspace(.2,30,201)
objective=lambda z: reject(threshold(z))[1]
idx=np.argmin([objective(z) for z in ms])
assert 0<idx<len(ms)-1
opt=minimize_scalar(objective,bounds=(ms[idx-1],ms[idx+1]),method='bounded',options={'xatol':1e-10})
v=threshold(opt.x)
print("%.5f %.6g %.6g %d %d"%(opt.x,*reject(v/v[3]),reject(v/v[3],True)[2]))
print('flexible ranks',np.linalg.matrix_rank(np.eye(7)),np.linalg.matrix_rank(np.column_stack((np.eye(7),C))))
print('Follow-up')
def baro(B):
    u=state(eh/m.mpf(str(B))**4,f,4)
    return np.array([float(m.log(B*u[1])),float(u[0]/u[1]**2),float(u[8])])
print('cs2 convergence, w, T_eff/T_free after common calibration')
for load,ci,hi,x in zip(F,C,H,t):
    b=load**(-.25)
    w=(1-ci)/3
    speeds=[]
    for delta in [.0001,.00005]:
        da,de,dc=baro(b*np.exp(delta))-baro(b*np.exp(-delta))
        assert abs((4-ci)*da+de/(3*hi**2))<1e-8
        speeds.append(w-dc*hi**2/de)
    assert abs(speeds[0]-speeds[1])<1e-7 and 0<speeds[1]<1 and 0<w<1
    Tratio=(4-ci)/(4-C[3])*(hi/H[3])**2/x**4
    print(show([*speeds,w,Tratio]))
print('log10 BF leaf over fixed tuned threshold',(f'{(evidence(shape["leaf"])-evidence(v/v[3]))/np.log(10):.7f}'))
for n in (201,401):
    bins=np.geomspace(.2,30,n)
    weights=np.ones(n)/(n-1)
    weights[[0,-1]]/=2
    logs=[]
    for z in bins:
        u=threshold(z)
        logs.append(evidence(u/u[3]))
    print('log10 BF leaf over threshold family',n,'%.7g'%((evidence(shape['leaf'])-logsumexp(logs,b=weights))/np.log(10)))
print('trace from cold baryons; maximum fractional mass shift .01 applied to all')
for T in [1.,.1,.01]:
    for gstar in ([10.75] if T==1 else [3.36]):
        excess=6.1e-10*2*1.202057/np.pi**2*939/T/(np.pi**2*gstar/30)
        print(show([T,excess,.01*excess]))
