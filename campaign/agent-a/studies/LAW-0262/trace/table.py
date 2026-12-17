from eos import bath,M
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from math import pi,sqrt,log,atan2
f=sqrt(M*.938272);eps=f/(sqrt(6)*M)
for name,mode in [('base',0),('high',1),('low',-1)]:
    tr,_,R,_=bath(mode)
    def s(t): return (4*R(t)-tr(R(t)))/(3*t)
    def x(t): return (.0755**4)/(1+(t/.15)**8)
    def y(t): return eps*tr(R(t))
    print(name)
    for t in (2500,1000,160,100,10,2.91,1,.6,.45,.155,.01):
        d=R(t);h=sqrt(d/3)/M
        print(t,*['%.9g'%a for a in (tr(d)/d,y(t)/x(t),-atan2(y(t),x(t)),np.hypot(x(t),y(t))**.5/(f*h))])
    print('switch',brentq(lambda t:x(t)-y(t),.17,3))
    T=np.geomspace(2500.,.45,180001)
    N=np.log(s(2500.)/s(T))/3
    u=np.linspace(0,N[-1],90001)
    T=CubicSpline(N,T)(u)
    d=R(T);h=np.sqrt(d/3)/M
    data=np.column_stack((u,T,s(T),h,1+tr(d)/(2*d),x(T)/(f*h)**2,y(T)/(f*h)**2))
    data.astype('<f8').tofile(name+'.bin')
