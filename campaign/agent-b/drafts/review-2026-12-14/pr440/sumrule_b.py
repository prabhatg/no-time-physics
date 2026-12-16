"""Agent B, LAW-0202 review. New-idea test: is the -0.47 smooth-mesh gravity ratio set entirely by the cutoff?
Combine A's scalar loop at masses m=1,2,3 with weights c=(5,-8,3), which satisfy sum c = 0 and sum c m^2 = 0
(the Sakharov / Pauli-Villars sum rules that make induced 1/G finite). If the miss is cutoff-set, the combined ratio
should move toward the regulator-independent continuum value as the pitch a=1/t shrinks. NUMERICAL (Gauss-Legendre).
Uses A's reduced forms A ~ <(x-y)^2 z X^-5>, -B ~ <(x-y)^2 (x+y)/2 X^-5>, X^2 = m^2 + 2t^2(3-x-y-z)."""
import numpy as np
def moments(n, d):
    u,wq=np.polynomial.legendre.leggauss(n); u=(u+1)/2; wq=wq/2
    th=np.pi*u**2; W=wq*2*u; c=np.cos(th)
    x=c[:,None,None]; y=c[None,:,None]; z=c[None,None,:]
    W3=W[:,None,None]*W[None,:,None]*W[None,None,:]
    den=(d+3-x-y-z)**2.5; d2=(x-y)**2
    return np.sum(W3*d2*z/den), -np.sum(W3*d2*(x+y)/2/den)
cs=(5,-8,3); ms=(1,2,3)
for t in (2,4,8,16,32):
    for n in (80,140):
        A=B=0.0
        for c,m in zip(cs,ms):
            a,b=moments(n, m*m/(2*t*t)); A+=c*a; B+=c*b
        print("t=%-3d n=%-4d  sumA=% .6e  sumB=% .6e  B/A=% .6f"%(t,n,A,B,B/A))
