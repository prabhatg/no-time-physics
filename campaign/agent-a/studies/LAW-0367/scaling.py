"""Threshold balance in the two leading sectors. Infinite-line powers, fixed scaled lags."""
from math import log,cos,pi,sqrt,exp
import numpy as np
from scipy.special import gammaln
from scipy.optimize import brentq
def s(t):
    return exp(gammaln(4*t+1)-2*gammaln(2*t+1)-4*t*log(2))
a=.02533318169539748
b=.003521266893644374
def first(f):
    u,v=0,1
    while f(v)<0:u,v=v,2*v
    while v-u>1:
        x=(v+u)//2
        if f(x)<0:u=x
        else:v=x
    return v
lam=np.array([128,256,512,1024,2048,4096,8192,16384])
rows=[]
for L in lam:
    q=2*pi/L
    rate=-2*log(cos(q/2))
    drop=lambda t:-np.expm1(-t*rate)
    B=first(lambda t:drop(t)-s(t))
    calibrated=first(lambda t:a*drop(t)-b*s(t))
    gorsky=log(a/(.02962803661380181-.016))/rate
    rows.append([B,calibrated,gorsky])
    print(L,B,calibrated,'%.4f %.8f'%(gorsky,q*q*gorsky))
for ids in [slice(4),slice(-4,None)]:
    print('powers',*['%.6f'%e for e in np.polyfit(np.log(lam[ids]),np.log(np.array(rows)[ids]),1)[0]])
# Analytic rate-only forecast for d=1,2,3 on hypercubic lazy walks
for d in [1,2,3]:
    A=(4*d*b/a*(d/(2*pi))**(d/2))**(2/(d+2))
    print('d exponent leading',d,4/(2+d),'%.8f'%A)
# Matched clock with unlimited closing time and perfect stream labels
r=32
p=1-exp(-.01*2/16*r)*(1+.01*2/16*r)
print('eight independent round trip criterion at matched rate','%.7g %.7g'%(p,p**8))
print('r for 90 percent timing alone','%.4f'%(brentq(lambda x:(1-exp(-x)*(1+x))**8-.9,0,20)*800))
