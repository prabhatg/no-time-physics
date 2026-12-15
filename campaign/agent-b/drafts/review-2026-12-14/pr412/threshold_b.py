# Agent B independent check of the LAW-0187 free-pair threshold artifact:
# lowest two-body energy of two free particles (E=sqrt(m^2+c^2 k^2)) at total momentum 2 pi n / L
import numpy as np, itertools
m,c=0.5,1.0
def epair(n,L):
    P=2*np.pi*np.array(n)/L; best=np.inf
    for k in itertools.product(range(-3,4),repeat=3):
        k1=2*np.pi*(np.array(n)//2+np.array(k))/L; k2=P-k1
        e=np.sqrt(m*m+c*c*k1@k1)+np.sqrt(m*m+c*c*k2@k2); best=min(best,e)
    return best,P@P
print("label  L   measured c2_eff   predicted c2(1+#odd/|n|^2)")
for n in [(1,0,0),(1,1,0),(1,1,1),(2,0,0),(2,2,0),(3,0,0)]:
    pred=c*c*(1+sum(x%2 for x in n)/sum(x*x for x in n))
    for L in [16,64,256,1024]:
        e,p2=epair(n,L); e0,_=epair((0,0,0),L)
        print(f"{''.join(map(str,n))}  {L:>4d}  {(e*e-e0*e0)/p2:.6f}  {pred:.6f}")
