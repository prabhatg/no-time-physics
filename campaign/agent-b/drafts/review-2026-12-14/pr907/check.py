"""Agent B replay of LAW-0427 (#907): own code for the hidden-bypass pair, the binomial designs and the closed forms."""
import numpy as np
from scipy.linalg import expm
from scipy.stats import binom
# Modes: 0 A, 1 L, 2 R, 3 B (perfect-transfer chain), 4 D, 5 E (dark dimer, coupling s = +-1, decoupled from the chain)
def H(s):
    h=np.zeros((6,6)); c=np.sqrt(3)/2
    for i,j,v in [(0,1,c),(1,2,1),(2,3,c),(4,5,s)]: h[i,j]=h[j,i]=v
    return h
e=np.eye(6)
m0=(e[1]+e[4])/np.sqrt(2); m1=(e[2]+e[5])/np.sqrt(2)          # A's "monitored locations" mix a chain site with a dark site
def flip(m): return np.eye(6)-2*np.outer(m,m)                    # phase pi on the monitored mode
U=lambda s,t: expm(-1j*H(s)*t)
a,b=np.pi/3,np.pi/2
for s,name in [(1,'bypass (s=+1)'),(-1,'cut (s=-1)')]:
    plain=abs(e[3]@U(s,np.pi)@e[0])**2
    kicked=abs(e[3]@U(s,a)@flip(m1)@U(s,b)@flip(m0)@U(s,a)@e[0])**2
    print(f"== {name}: plain transfer at pi {plain:.6f}; two phase flips {kicked:.6f}")
w=np.sqrt(2)*(71+12*np.sqrt(3))/256
print("   closed form |w -+ 27/64|^2:",round((w+27/64)**2,6),round((w-27/64)**2,6))
print("   spectra equal:",np.allclose(np.linalg.eigvalsh(H(1)),np.linalg.eigvalsh(H(-1))),np.round(np.linalg.eigvalsh(H(1)),3))
# Projection after removing both monitored modes: antisymmetric combinations
K=np.array([e[0],(e[1]-e[4])/np.sqrt(2),(e[2]-e[5])/np.sqrt(2),e[3]]).T
for s in (-1,1):
    p=K.T@H(s)@K
    print(f"   removed-mode chain, s={s}: middle coupling {p[1,2]:.3f} ->","link survives" if abs(p[1,2])>1e-9 else "chain cut")
# Binomial designs
print("== 22 shots, reject when >=6 hits: size %.5f, power %.5f (A: .00549, .99242)"%(binom.sf(5,22,.0775897598),binom.sf(5,22,.5042847919)))
for n in range(1,40):
    ok=[k for k in range(n+1) if binom.sf(k-1,n,.05)<=.001 and binom.cdf(k-1,n,.73)<=.001]
    if ok: print("== smallest robust bypass test: n=%d, k=%d (A: 14)"%(n,ok[0])); break
print("== 682 trials, k=269 at .36125 vs .418125: size %.4f, power %.4f (A: .0395, .9023)"%(binom.sf(268,682,.36125),binom.sf(268,682,.418125)))
