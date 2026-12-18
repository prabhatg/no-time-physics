import numpy as np
rng=np.random.default_rng(2); n=400000
Z=rng.normal(size=(n,4,4)); Q,R=np.linalg.qr(Z); Q=Q*np.sign(np.diagonal(R,axis1=1,axis2=2))[:,None,:]
def tr(k): return np.trace(np.linalg.matrix_power(Q,k),axis1=1,axis2=2)
c1,c2,c3,c4,c6=tr(1),tr(2),tr(3),tr(4),tr(6)
s=lambda a,b:(a*a+b)/2
S1=s(c1,c2);S2=s(c2,c4);W=(S1*S1+S2)/2
for v in (W,W*S1): print(v.mean(), v.std()/np.sqrt(n))
