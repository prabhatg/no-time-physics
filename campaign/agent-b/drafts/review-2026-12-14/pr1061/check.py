# Agent B check of LAW-0501 (#1061)
import numpy as np
print("1. Route test: a stable old-fiber error explaining the change predicts -103.68 vs measured -0.45 +- 0.61 (1e-18):",
      f"z = {(-0.45+103.68)/0.61:.0f}")
# 2. Polariton two-level checks
for d in (0.0,1.0):
    Om=1.0; gap=np.hypot(d,Om); p=(1-d/gap)/2   # photon fraction of lower branch (detuning d = E_C - E_X)
    print(f"2. detuning {d}: gap {gap:.6f} x splitting, lower-branch photon fraction {p:.6f}")
th=np.arccos(1/np.sqrt(3))  # A's half-transfer rule at detuning = splitting
print(f"   half-transfer rule: gap 4/3 = {4/3:.6f}, fraction (1-1/sqrt3)/2 = {(1-1/np.sqrt(3))/2:.6f}")
# squared-splitting identity: (E+-E-)^2 = (d+a)^2+Om^2 ; difference over 4a recovers d
d0,a,Om=0.37,0.2,1.3
S=lambda d:(d**2+Om**2)
print("3. squared-splitting identity, recovered detuning:", round((S(d0+a)-S(d0-a))/(4*a),12), "true", d0,
      "; with coupling changed by 5% between settings:", round((S(d0+a)-(d0-a)**2-(1.05*Om)**2)/(4*a),4))
# 4. Hopfield inverse mass vs additive mass, photon mass mC=1, exciton mX=1e4
mC,mX=1.0,1e4
for p in (0.5,0.3):
    print(f"4. photon fraction {p}: coherent mass {1/(p/mC+(1-p)/mX):.4f} mC, additive mass {p*mC+(1-p)*mX:.1f} mC")
# 5. Rice-Mele Thouless pump: charge pumped per cycle (Berry curvature integral) vs frozen Hamiltonian
def H(k,t,J=1.0,dJ=0.5,D=0.5):
    w=2*np.pi*t
    v=(J+dJ*np.cos(w))+(J-dJ*np.cos(w))*np.exp(-1j*k)
    return np.array([[D*np.sin(w),v],[np.conj(v),-D*np.sin(w)]])
def lower(k,t):
    e,v=np.linalg.eigh(H(k,t)); return v[:,0]
N=120; ks=np.linspace(0,2*np.pi,N,endpoint=False); ts=np.linspace(0,1,N,endpoint=False)
U=lambda a,b:np.vdot(a,b)/abs(np.vdot(a,b))
F=0.0
for i in range(N):
    for j in range(N):
        a=lower(ks[i],ts[j]); b=lower(ks[(i+1)%N],ts[j]); c=lower(ks[(i+1)%N],ts[(j+1)%N]); d=lower(ks[i],ts[(j+1)%N])
        F+=np.angle(U(a,b)*U(b,c)*U(c,d)*U(d,a))
print(f"5. Rice-Mele pump: cells moved per full cycle (Chern number) = {F/(2*np.pi):+.6f}; frozen Hamiltonian (no cycle) moves 0 by construction of a stationary state")
