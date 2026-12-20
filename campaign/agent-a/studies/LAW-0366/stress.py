"""Independent material audit. Dimensionless reference volume, T, g, c all one."""
from math import exp, sqrt, fsum
lam=8
u=lambda k:min(1.,4./(k+1))
p=[exp(-lam)]
for k in range(1,200):p.append(p[-1]*lam/k)
def avg(f):return fsum(x*f(i) for i,x in enumerate(p))
a=avg(u)
var=avg(lambda k:(u(k)-a)**2)
b=avg(lambda k:(u(k)-a)*(k-lam))/lam
V=avg(lambda k:(u(k)-a-b*(k-lam))**2)
assert abs(V-var+b*b*lam)<1e-13
K=.05
D=1/lam
w=.5
gamma=.8
zeta=.2
q=.25
omega=.37
print('A b Var V frozen uniform free')
print(*('%.11f'%x for x in (a,b,var,V,K,K-V,K-var)))

def chi(C,h,s,Q):
    # forced local stress and pilot motion per unit compression in Laplace convention
    r=-C*Q*Q/(h*s*s+zeta*s+D*Q*Q)
    y=-V*gamma/(s+gamma)
    return (K+C*r+y,r,b*r+y)
def speeds(C,h):
    u,v=K/w,D/h
    r=sqrt((u-v)**2+4*C*C/w/h)
    return ((u+v-r)/2,(u+v+r)/2)
def root(C,h,Q):
    def det(s):
        return (w*s*s+Q*Q*(K-V*gamma/(s+gamma)))*(h*s*s+zeta*s+D*Q*Q)-C*C*Q**4
    lo,hi=0.,1.
    assert det(lo)<0<det(hi)
    for _ in range(90):
        mid=(lo+hi)/2
        if det(mid)>0:hi=mid
        else:lo=mid
    assert abs(det(mid))<1e-16
    return mid

print('coupling h C a K_nonuniform speed2_min speed2_max')
print('second row: modulus, pilot loading, gate loading (each real imag) at q=.25 omega=.37')
obs=[]
for name,h,C in [('specified',.5,b),('reversed',.5,-b),('null',.5,0.),('soft',.5,sqrt(D*(K-V/2))),
                   ('changed_h',.8,b),('small_h',.1,b)]:
    s0=K-V-C*C/D
    v1,v2=speeds(C,h)
    assert v1>0 and (v2<=1)==(name!='small_h')
    assert (s0<0)==(name=='soft')
    m=chi(C,h,-1j*omega,q)
    obs.append(m)
    print(name,*('%.11f'%x for x in (h,C,C-b,s0,v1,v2)))
    print('drive',*('%.9f'%x for z in m for x in (z.real,z.imag)))
    for Q in (.03125,.25,1.):
        if name=='soft':print('growth',Q,'%.10g'%root(C,h,Q))
        for freq in (.001,.1,.37,1.,10.):
            f,l,g=chi(C,h,-1j*freq,Q)
            assert f.imag<=0
            assert abs(f-chi(-C,h,-1j*freq,Q)[0])<1.e-10
            # twice the cycle averaged absorbed power for complex amplitude e=1
            j=freq*l/Q
            y=g-b*l
            loss=zeta*abs(j)**2+gamma/V*abs(y+V)**2
            assert abs(-freq*f.imag-loss)<1.e-10
assert abs(obs[0][1]+obs[1][1])<1.e-10
assert abs(obs[0][2]-obs[1][2])>.001
print('exploratory separation above .001',abs(obs[0][0]-obs[4][0])>.001)
print('finite-wave discrepancy for h change %.10g'%(abs(obs[0][0]-obs[4][0])))
print('volume convention a=T active gap %.10g'%(-((b+1)**2-b*b)/D))
