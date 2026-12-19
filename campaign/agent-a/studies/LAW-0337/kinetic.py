"""Independent velocity-moment check suggested by physical reviewer."""
import numpy as np
from scipy.integrate import solve_ivp

def amplitude(d,N):
    def rhs(x,Y):
        a=np.exp(x)
        h=.000092+.315*a+.684908*a**4
        alpha=(.315*a+4*.684908*a**4)/(2*h)
        J=Y[-1]
        c=Y[:-1]
        q=np.zeros_like(Y)
        q[-1]=a**4/np.sqrt(h)
        q[:N-1]=np.arange(1,N)*c[1:]
        q[1:N]-=(2*d*J/h)*c[:-1]+np.arange(1,N)*alpha*c[1:]
        q[1]+=1.5*.315*a*c[0]/h
        return q
    Y=np.zeros(N+1);Y[0:2]=1
    out=solve_ivp(rhs,(-np.log(3401),-np.log(6)),Y,rtol=2e-11,atol=2e-13,method='DOP853')
    assert out.success
    return out.y[0,-1]

for N in (12,20,32,48):
    cold=amplitude(0,N)
    print('N cold',N,'%.11g'%cold)
    for d,ref in [(209.1146198,.1764537681),(25.92510585,.8047789544),(13.90670976,.8899625803)]:
        ratio=(amplitude(d,N)/cold)**2
        print('d power',d,'%.11g'%ratio)
        if N>=32: assert abs(ratio-ref)<3e-6
