"""Noise budgets are design assumptions. No fitted laboratory outcomes."""
from math import *
import numpy as np
from scipy.stats import norm,binom
from release import calc,channels
gap,m,W=channels()
eta=.01
def power(name,x,y,b,sd):
    se=sd/8
    miss=norm.sf((abs(x-y)/2-b)/se)
    print(name,'targets midpoint SE bias one-tail',x,y,(x+y)/2,se,b,miss)
    return miss
raw=m[0]/m[1]
weighted=W[0]/W[1]
loss=power('energy_vs_plain',weighted,raw,.005,.08)
def frequencies(ward):
    d,c,C,A,D,beta=calc(ward)
    b=d*c
    h=np.r_[1.,1.,1/sqrt(eta*C)]
    L=np.block([[np.diag(d),-b[:,None]],[-b[None,:],np.array([[A]])]])
    return np.sqrt(np.linalg.eigvalsh(h[:,None]*L*h[None,:])[1:])
f=frequencies(False)
w=frequencies(True)
loss+=power('release_direct_vs_shear',f[0],w[0],.01,.16)
loss+=power('release_relative_gradient',.5086466915,1.017293383,.02,.32)
loss+=power('shaped_0457',.03711,0.,.002,.02)
bad=binom.cdf(63,80,.95)
print('independent invalid tail per arm',bad)
print('joint upper error including allowance for 4 campaigns',loss+.004)
assert bad<.001 and loss+.004<.01
print('two-stage info ratio and gap',64/.08**2,64/.16**2)
print('cyclic Hz at scale 1000',*(gap*1000),*(f*1000),*(w*1000))
# Energy weighted drive on the allowed n=2,3 doublets in a weak finite-time pulse.
# Axial angular basis for fixed m=1/2. Gauss-Legendre basis, both bands, n=1..8.
from scipy.special import eval_legendre as leg
from scipy.linalg import eigh
z,wt=np.polynomial.legendre.leggauss(32)
U=[]
eng=[]
for n in range(1,9):
    top=sqrt(n)*leg(n-1,z)
    low=np.zeros_like(z) if n==1 else -(n-1)*(leg(n-2,z)-z*leg(n-1,z))/(sqrt(n)*np.sqrt(1-z*z))
    v=np.array([top,low])
    u=np.array([-z*top-np.sqrt(1-z*z)*low,-np.sqrt(1-z*z)*top+z*low])
    a=atan2(1,n)/2
    U.extend([cos(a)*v+sin(a)*u,-sin(a)*v+cos(a)*u])
    eng.extend([hypot(n,1),-hypot(n,1)])
e=np.array(eng)
M=np.einsum("iar,jar,r->ij",U,U,wt*(3*z*z-1)/4)
V=M*(e[None,:]+e[:,None])/2
assert max(abs(V[[2,4],0]**2-W))<1e-12
for h in [.02,.01,.005]:
    def level(a):
        E=eigh(np.diag(e)+a*V,eigvals_only=True)
        return E[8]
    shift=((level(h)+level(-h))/2/e[0]-1)/h**2
    print('amplitude even slope',h,shift)
assert abs(shift+19/60)<1e-5
from scipy.integrate import solve_ivp
for V0 in (M,V):
    readings=[]
    for idx in (2,4):
        dE=e[idx]-e[0]
        def rhs(t,c):
            phase=np.exp(1j*e*t)
            return -1j*.002*cos(dE*t)*sin(pi*t/500)**2*phase*(V0@(phase.conjugate()*c))
        res=solve_ivp(rhs,(0,500),np.eye(len(e),dtype=complex)[0],rtol=2e-9,atol=1e-12,method='DOP853',max_step=.4)
        prob=abs(res.y[:,-1])**2
        assert res.success and abs(sum(prob)-1)<1e-8
        readings.append(prob[idx])
    ratio=readings[0]/readings[1]
    print('pulse populations and raw ratio',*readings,ratio)
    assert abs(ratio-(raw if V0 is M else weighted))<.005
