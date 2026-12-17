"""Exploratory. Linearized imbalance on symmetric background. Distinct assumptions about late charge relaxation."""
from paired import *
from scipy.optimize import brentq
def test(a):
    s,model,ode=go(a,True)
    m=5e-12
    C=3*(M*m)**2
    Q,l,T,Y,V,N=s.y[:,-1]
    U,K,b,F,h,g,t=model(s.y[:,-1])
    final=log((4*b-F)*C/(3*T))+3*N
    def cross(T):return brentq(lambda x:s.sol(x)[2]-T,570,760)
    left=cross(155)
    for stop in [130.,120.]:
        for shift in [-1.9,0.,1.9]:
            for dx in [.04,.02]:
                x=np.linspace(left,cross(stop),int((cross(stop)-left)/dx)+2)
                Q,l,T,Y,V,N=s.sol(.5*(x[1:]+x[:-1]))
                rate=79/8*T*np.exp(.83*T-147.7+shift)/m
                eq=3*4/79*T**2*2*M*m*l/1.e6*np.exp(3*N-final)
                y=0
                for t,v in zip(-np.expm1(-rate*np.diff(x)),eq):
                    y+=t*(v-y)
                print(row(a[0],stop,shift,dx,np.dot(rate,np.diff(x)),y,8.7e-11/y))
print('name Tstop shift dx depth dB/depsilon nominal_epsilon')
for a in list(grid())[:2]:test(a)
