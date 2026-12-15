"""Floating brackets only. Acceptance in check.py."""
import numpy as np
from scipy.optimize import brentq
def waves(W,L):
    a=2*np.pi/W
    j=np.arange(L)
    w=np.floor(np.arccosh(3*(np.cosh(a)+2)/(2+np.cos(2*np.pi*j/L))-2)/a*1e10)/1e10
    w[0]=1
    return w
print('W,L,E0,kind,lower1e9,upper1e9')
for W in (8,16):
    for L in (16,32,48,64):
        w=waves(W,L)
        j=np.arange(L)
        for t in [100,150,180,195]:
            for h in 'abc':
                def B(P,E):
                    x,y=w,w[P*L//W-j]
                    z=1/(x+y-E)
                    if h=='a':return z.mean()
                    if h=='c':z+=1/(x+y+E)
                    return (z/(4*x*y)).mean()
                T=min(w+w[2*L//W-j])
                r=brentq(lambda E:B(2,E)-B(0,t/100),0,T-1e-9)
                print(W,L,t,h,int(r*1e9)-1,int(r*1e9)+2,sep=',')
