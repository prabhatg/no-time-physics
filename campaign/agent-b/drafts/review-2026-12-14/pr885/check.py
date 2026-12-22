"""Agent B replay of LAW-0416 (#885). Own code; A's charged table copied unchanged as adata.py."""
import sys, math, numpy as np
sys.path.insert(0,sys.argv[1]); from adata import interp
rng=np.random.default_rng(416)
def Tstat(H,a=.25,b2=.5,c=.25):
    h=H[2,2].real; e=(h*np.linalg.inv(H)[2,2]).real-1
    p=2/(1+math.sqrt(1+4*c*(1-c)/e)); u=h*c*p/(1-c*p)
    A0=u*H[0,1]+H[0,2]*H[2,1]; I=(H[0,1]*H[1,2]*H[2,0]).imag
    detR=np.linalg.det(H).real/((h+u)*(1-p))
    return I**2/(abs(A0)**2*detR*p**2*a*b2), e, p
print("== 1. Identity check: equal-path model gives T = 1 exactly (random real Y with row 3 isolated)")
dev=0
for _ in range(3000):
    Y=np.zeros((3,3)); Y[:2,:2]=rng.normal(size=(2,2)); Y[2,2]=rng.normal()
    if np.linalg.det(Y)<0: Y[2,2]*=-1
    t=rng.uniform(.3,30); s=rng.choice([1,-1])
    # A's convention: b = t(sqrt a, i sigma sqrt b2, sqrt c) in the parity basis with row 3 isolated
    bp=t*np.array([.5,1j*s/math.sqrt(2),.5])
    H=Y@np.linalg.inv(np.eye(3)+np.outer(bp.conj(),bp))@Y.T
    T,_,_=Tstat(H); dev=max(dev,abs(T-1))
print(" max |T-1| over 3000 random models = %.2e"%dev)
print("== 2. Data: central T for each isolated row (my own CKM)")
mu,sd=interp(513974356.2636227)
t12,t23,t13,dl=mu[6:10]
s12,s23,s13=map(math.sin,(t12,t23,t13)); c12,c23,c13=map(math.cos,(t12,t23,t13)); ed=np.exp(1j*dl)
V=np.array([[c12*c13,s12*c13,s13/ed],[-s12*c23-c12*s23*s13*ed,c12*c23-s12*s23*s13*ed,s23*c13],
            [s12*s23-c12*c23*s13*ed,-c12*s23-s12*c23*s13*ed,c23*c13]])
H0=V@np.diag(mu[[1,2,4]]**2)@V.conj().T
for k in (2,0,1):
    order=[i for i in range(3) if i!=k]+[k]
    H=H0[np.ix_(order,order)]
    print(" isolated row %d: T = %.6f  (A: 3 -> .179644, 1 -> .527169, 2 -> .108313)"%(k+1,Tstat(H)[0]))
print("== 3. First-row cap from the PDG 2026 summaries A quotes")
for n,q in ((2.4,.022),(2.5,.025),(3,.025)):
    tb=1.002-.024*n; eps=q*q*math.sqrt(1-tb*tb)/tb
    R=((.00389+.00016*n+eps)/(.0407-.0013*n-eps))**2
    print(" n=%.1f q=%.3f: Delta1 < %.6f"%(n,q,R*(.009+n*.010)))
print(" central-ratio version: 0.007813 x (0.009 + 2.4 x 0.010) = %.6f"%(0.007813*(.009+.024)))
