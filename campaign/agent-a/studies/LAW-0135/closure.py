"""Additional calibrated uniform-field transfer in a truncated effective action."""
from mpmath import mp
import csv
mp.dps=60
a=mp.mpf('0.01')
e2=4*mp.pi*a
K=e2/100  # m_f=1, kappa*m_f^4/e^2=0.01
T=1/K
N=2**20
# Compute clock deviations by direct differentiation of the pulled-back hyper.
def loop(S,P):
    D=1-2*K*S-K*K*P*P
    s=(S+2*K*P*P-K*K*S*P*P)/D**2
    p=P/D
    return D*a*a*((s*s+p*p)/3+e2*mp.mpf(2)/5*s*(s*s+p*p)+
        e2**2*(102*s**4+124*s*s*p*p+22*p**4)/63)
def obs(X,eps):
    def U(s,p=0):
        return -T*mp.sqrt(1-2*K*s-K*K*p*p)+eps*loop(s,p)
    S=-X/2
    A=mp.diff(U,S)
    P=U(S)+X*A
    rho=-U(S)
    vy2=1-X*mp.diff(U,S,2)/A
    vz2=1/(1+X*mp.diff(lambda p:U(S,p),0,2)/A)
    vphi2=-P/rho
    return rho,P,mp.sqrt(vy2/vphi2),mp.sqrt(vz2/vphi2)
def get(X,i):return mp.diff(lambda h:obs(X,h)[i],0)
def fmt(x):return mp.nstr(x,16)
with open('closure.csv','w') as f:
    tab=csv.writer(f,lineterminator='\n')
    tab.writerow('eB_over_m2 tree_D energy_loop pressure_loop y_cycles z_cycles y_minus_z leading_y leading_y_minus_z'.split())
    for B in map(mp.mpf,['0','0.025','0.05','0.1']):
        X=B*B/e2
        D=1+K*X
        rho,p,y,z=[get(X,i) for i in range(4)]
        # Independent evaluation of the scalar/y spectrum using only stress derivatives.
        def speed(h):
            return mp.sqrt(mp.diff(lambda t:obs(t,h)[1],X)/mp.diff(lambda t:obs(t,h)[0],X)
                           /(-obs(X,h)[1]/obs(X,h)[0]))
        assert abs(mp.diff(speed,0)-y)<mp.mpf('1e-40')
        A=a*a/3
        C=a*a*e2*2/5
        assert abs(y+A*X)<mp.mpf('0.02')*A*X if B else y==z==0
        if B:assert abs((y-z)/((C+4*K*A)*X**2)-1)<.05
        row=[B,D,rho,p,N*y,N*z,N*(y-z),-N*A*X,N*(C+4*K*A)*X**2]
        print(*map(fmt,row))
        tab.writerow(map(fmt,row))
