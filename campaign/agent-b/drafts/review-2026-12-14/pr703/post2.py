import numpy as np, sys
exec(open('check.py').read().split('res=minimize_scalar')[0])
def devm(Om,A):
    yB,mS,RB,RS=model(Om)
    R=np.vstack([RB,RS]); Cobs=np.zeros((46,46)); Cobs[:6,:6]=np.diag(vb); Cobs[6:,6:]=Cs
    C=Cobs+A*A*R@G@R.T
    r=np.r_[yb-yB,ms-mS]; u=np.r_[np.zeros(6),np.ones(40)]
    Ci=np.linalg.inv(C); off=(u@Ci@r)/(u@Ci@u); r=r-off*u
    d=r@Ci@r+np.linalg.slogdet(C)[1]-np.linalg.slogdet(Cobs)[1]
    return d, d+np.log(u@Ci@u)-np.log(u@np.linalg.inv(Cobs)@u)
Oms=np.linspace(.15,.45,61); As=np.linspace(0,.15,61)
L=np.array([[devm(O,A) for A in As] for O in Oms])
for k,name in ((0,'profiled offset'),(1,'flat-marginalised offset')):
    M=L[:,:,k]; w=np.exp(-(M-M.min())/2); pA=w.sum(0); c=np.cumsum(pA)/pA.sum()
    print(name, "A 50/95:", round(np.interp(.5,c,As),5), round(np.interp(.95,c,As),5))
    pv=pA/As[1]/pA.sum(); # prior uniform in variance: weight by A
    pa2=pA*As; c2=np.cumsum(pa2)/pa2.sum(); print("   uniform-in-variance prior 95:",round(np.interp(.95,c2,As),5))
print("logdet+offset term at Om .298, A=.07:",[round(x,3) for x in devm(.298139,.0703)])
