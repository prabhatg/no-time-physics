# Agent B independent checks for LAW-0358 (#758)
import mpmath as mp, numpy as np
mp.mp.dps=30
print("1. Direct count clock: smallest Poisson mean passing 15% and 5% at >=95%")
def pas(mu,eps):
    A,B=(1-eps)**4,(1+eps)**4
    lo,hi=int(mp.ceil(A*mu)),int(mp.floor(B*mu))
    return sum(mp.exp(-mu)*mp.power(mu,k)/mp.factorial(k) for k in range(lo,hi+1)) if hi>=lo else 0
for eps in (0.15,0.05):
    grid=np.arange(1,300,0.001)
    first=next(m for m in grid if pas(mp.mpf(m),eps)>=0.95)
    print("  eps =",eps,": first passing mean ~",round(float(first),3))
print("  (A: first 10.863312 and 95.433487; uniform 12.098717 and 99.546999)")
print("2. Rapidity scaling")
g=1/mp.sqrt(1-mp.mpf('0.9983')**2); c26=mp.cosh(26)
mu0=mp.mpf('0.394798')*g**4
print("  gamma(.9983) =",mp.nstr(g,6)," cosh(26) =",mp.nstr(c26,6)," (A: 9.7865e10)")
print("  chord expectation at eta=26 from the .9983 value:",mp.nstr(mu0/c26**4,4)," (A: 3.73e-40)")
print("  uniform host mean ratio eta=26 vs .9983: cosh^4 ratio =",mp.nstr((c26/g)**4,6),"; A's ratio 3.4017e46/3.2134e7 =",mp.nstr(mp.mpf('3.4017e46')/mp.mpf('3.2134e7'),6))
print("3. Stieltjes property of C(s) = sum_j v_j v_j^T/(1 - s/m_j^2)")
rng=np.random.default_rng(358)
ok=True
for trial in range(200):
    m2=rng.uniform(1,10,4); V=rng.normal(size=(4,2))
    C=lambda s: sum(np.outer(V[j],V[j])/(1-s/m2[j]) for j in range(4))
    s1,s2=sorted(rng.uniform(-10,0.99*m2.min(),2))
    ok &= np.linalg.eigvalsh(C(s2)-C(s1)).min()>-1e-12 and np.linalg.eigvalsh(C(s1)).min()>-1e-12
    # Pick-type positivity: kernel [C(s_i)-C(s_k)]/(s_i-s_k) is a PSD block matrix
    ss=np.sort(rng.uniform(-10,0.99*m2.min(),3))
    K=np.block([[ (C(ss[i])-C(ss[k]))/(ss[i]-ss[k]) if i!=k else sum(np.outer(V[j],V[j])/m2[j]/(1-ss[i]/m2[j])**2 for j in range(4)) for k in range(3)] for i in range(3)])
    ok &= np.linalg.eigvalsh((K+K.T)/2).min()>-1e-9
print("  monotone, positive and Pick-positive in 200 random spectra:",bool(ok))
