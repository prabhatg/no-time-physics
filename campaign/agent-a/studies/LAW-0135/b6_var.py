# Agent B: sine-kernel determinantal binary process, alpha=5/8: Var K_N = tr C - tr C^2
import numpy as np
a=5/8
def K(h): return a if h==0 else np.sin(np.pi*a*h)/(np.pi*h)
for N in (64,256,1024,4096,16384):
    h=np.arange(1,N); k2=np.array([K(i)**2 for i in h])
    var=N*a - (N*a*a + 2*np.sum((N-h)*k2))
    print(N, round(var,5), round(np.log(N)/np.pi**2,5), round(var-np.log(N)/np.pi**2,5))
print("sum_h K_h^2 over Z:",a*a+2*sum(K(i)**2 for i in range(1,200000)), "alpha",a)
