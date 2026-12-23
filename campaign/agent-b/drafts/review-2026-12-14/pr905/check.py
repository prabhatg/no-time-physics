"""Agent B replay of LAW-0426 (#905). Own simulation of the transient-channel bounds."""
import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq, minimize_scalar
pi=np.pi
print("== 1. Closed forms: pi/4=%.4f, pi*sqrt3/4=%.4f, pi*sqrt7/4=%.4f"%(pi/4,pi*np.sqrt(3)/4,pi*np.sqrt(7)/4))
print("   return row: S^2 >= a(2pi-a) at a=pi/4 gives S^2=7pi^2/16 ->",np.isclose((pi/4)*(7*pi/4),7*pi**2/16))
# 2. Coherent readout: qubit |P>,|Q>, H = +-sigma_y (sender's sign); states cosS|P> +- sinS|Q>; orthogonal at S=pi/4
for S in (pi/8,pi/4):
    a=np.array([np.cos(S),np.sin(S)]); b=np.array([np.cos(S),-np.sin(S)])
    print("== 2. coherent, S=%.4f: overlap %.3f, Helstrom success %.4f, sin^2(pi/4+S) %.4f"%(S,a@b,0.5*(1+np.sqrt(1-(a@b)**2)),min(1,np.sin(pi/4+S)**2)))
# 3. A's constant Hamiltonian, return case. B: P={|0>,|1>}, Q={|x,j>} x=0,1 j=+-1; A holds bit x (classical, conditions the coupling).
def evolve(x,w,T,n=1):
    bj={+1:np.array([1,-1j])/np.sqrt(2),-1:np.array([1,1j])/np.sqrt(2)}
    H=np.zeros((4,4),complex)  # basis: P0,P1, Q(x,+1), Q(x,-1) for this x
    sx=(-1)**x
    for k,j in enumerate((+1,-1)):
        q=2+k; H[q,q]=-2*j*sx*w
        H[q,:2]=bj[j].conj(); H[:2,q]=bj[j]
    psi0=np.array([1,1,0,0],complex)/np.sqrt(2)
    return [expm(-1j*H*t)@psi0 for t in np.linspace(0,T,n)] if n>1 else expm(-1j*H*T)@psi0
def qend(w,T): return np.linalg.norm(evolve(0,w,T)[2:])**2
T=pi*np.sqrt(7)/4
res=minimize_scalar(lambda w:qend(w,T),bounds=(0.01,3),method='bounded')
w=res.x
p0,p1=evolve(0,w,T)[:2],evolve(1,w,T)[:2]
print("== 3. constant H, S=T=pi*sqrt7/4, best w=%.6f: final Q occupation %.2e, |<P-state0|P-state1>| = %.2e (perfect bit)"%(w,res.fun,abs(np.vdot(p0,p1))))
traj=evolve(0,w,T,n=401); occ=[np.linalg.norm(s[2:])**2 for s in traj]
print("   occupation at midpoint %.4f (7/16=%.4f), max %.4f"%(occ[200],7/16,max(occ)))
# 4. Below threshold the same family cannot return with a perfect bit
T2=0.95*T; r2=minimize_scalar(lambda w:qend(w,T2),bounds=(0.01,3),method='bounded')
p0,p1=evolve(0,r2.x,T2)[:2],evolve(1,r2.x,T2)[:2]
print("== 4. at 0.95x threshold: min final Q %.2e with overlap %.3f (not both)"%(r2.fun,abs(np.vdot(p0,p1))))
print("== 5. cap asymptote pi/(4 sqrt r) at r=1%%: %.4f (A's 7.9721 with return, 7.8934 sector-preserving)"%(pi/(4*np.sqrt(.01))))
