import numpy as np
print("1. Reflected coupling: the j=1 covariance carries (d1+a)^2, the density response (d1+a).")
d1=0.3; a=0.0; ar=-2*d1-a
print("   a=0 -> (d1+a)^2=%.3f, sign +; reflected a'=-2d1-a=%.2f -> (d1+a')^2=%.3f, sign -"%((d1+a)**2,ar,(d1+ar)**2))
print("   So every stress covariance is blind to the sign, and only a count/density readout sees it (A: +/-0.450643).")
print("2. Crossing-time exponent at the uniform threshold, lazy walk (1/4,1/2,1/4), j=1 and j=2 terms only.")
print("   Threshold: B equals the long-time j>=2 drop, so M_q(t) = A1[1-cos^{2t}(q/2)] - kappa*S2(t) with S2(t)=sum_x P_t(x)^2 -> 0.")
def S2(tmax):
    # return probability of two independent lazy walkers = sum_x P_t(x)^2, exact by convolution
    L=8193; P=np.zeros(L); P[L//2]=1; out=[]
    k=np.array([0.25,0.5,0.25])
    for t in range(tmax+1):
        out.append((P**2).sum()); P=np.convolve(P,k,'same')
    return np.array(out)
tmax=6000; s2=S2(tmax); A1=1.0; kappa=1.0
qs=[2*np.pi/l for l in (64,128,256,512,1024)]
ts=[]
for q in qs:
    t=np.arange(tmax+1); M=A1*(1-np.cos(q/2)**(2*t))-kappa*s2
    idx=np.argmax(M>0); ts.append(idx)
lam=np.array([64,128,256,512,1024]); ts=np.array(ts)
print("   wavelengths",lam.tolist(),"first positive-crossing steps",ts.tolist())
sl=np.polyfit(np.log(lam[1:]),np.log(ts[1:]),1)[0]
print("   fitted exponent t* ~ lambda^%.3f (A: 4/3 = 1.333; away from threshold the diffusive square law)"%sl)
print("   Analytic: A1 t q^2/4 ~ kappa/sqrt(2 pi t)  =>  t^{3/2} ~ q^-2  =>  t* ~ lambda^{4/3}")
