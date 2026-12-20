import numpy as np, mpmath as mp
print("1. Spin-filter moments M_k = 4 pi E[1/S_k] / sqrt(E[1/S_k^2]), S_k = sum of k copies of T = sqrt(V/c)/(4U)")
rng=np.random.default_rng(20261220); c=np.pi/24
res={}
for k in (1,2,4):
    a1=[];a2=[]
    for rep in range(20):
        n=2_000_000
        T=np.sqrt(rng.exponential(1,(k,n))/c)/(4*rng.gamma(2,1,(k,n)))
        S=T.sum(0); a1.append(np.mean(1/S)); a2.append(np.mean(1/S**2))
    a1=np.array(a1);a2=np.array(a2)
    M=4*np.pi*a1/np.sqrt(a2)
    res[k]=(M.mean(),M.std()/np.sqrt(len(M)))
    print("   k=%d: E[T]=%s  M_k = %.4f +- %.4f"%(k, "%.5f (sqrt6/4=%.5f)"%(T.mean(),np.sqrt(6)/4) if k==1 else "", *res[k]))
S=48*(res[2][0]-res[4][0]); e=48*np.hypot(res[2][1],res[4][1])
print("   Sigma = 48(M_2 - M_4) = %.2f +- %.2f   (A: -61.213 to -61.072)"%(S,e))
print("2. Distance-duality rise between z=.510 and .934 under coherent loss (flat LCDM, Om=.315)")
mp.mp.dps=20; Om=0.315; OL=1-Om
eta=lambda a: mp.quad(lambda x:1/(x*x*mp.sqrt(Om/x**3+OL)),[1e-8,a])
aof=lambda et: mp.findroot(lambda a: eta(a)-et,0.7)
def dd(z):
    a0=1/(1+z); e0=eta(a0); e1=eta(1)
    v=6*mp.quad(lambda x:x*(1-x)*aof(e0+x*(e1-e0))**4,[0,1])
    return 1/mp.sqrt(a0**2/v)
r=dd(0.934)/dd(0.510)
print("   ratio(0.934)/ratio(0.510) = %s -> rise %.2f%% (A: 4.68%%)"%(mp.nstr(r,6),(float(r)-1)*100))
