"""Agent B, LAW-0203 review. Extend my LAW-0202 sum-rule test to t=64 to check A's -.996177 (numerical, Gauss-Legendre)."""
import numpy as np
def moments(n,d):
    u,wq=np.polynomial.legendre.leggauss(n); u=(u+1)/2; wq=wq/2
    th=np.pi*u**2; W=wq*2*u; c=np.cos(th)
    x=c[:,None,None]; y=c[None,:,None]; z=c[None,None,:]
    W3=W[:,None,None]*W[None,:,None]*W[None,None,:]
    den=(d+3-x-y-z)**2.5; d2=(x-y)**2
    return np.sum(W3*d2*z/den), -np.sum(W3*d2*(x+y)/2/den)
for n in (140,200):
    A=B=0.0
    for c,m in zip((5,-8,3),(1,2,3)):
        a,b=moments(n,m*m/(2*64*64)); A+=c*a; B+=c*b
    print("t=64 n=%d  B/A = %.6f  (A: -.996177)"%(n,B/A))
