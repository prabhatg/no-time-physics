import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
print("1. thin-wall closed forms (P=lambda=1/R)")
s0=np.sqrt(2); print("   E2/E1=sqrt(5/2)=%.5f ; MR=s0+1/(2 s0)=%.5f ; k_wall=(2+B)/6->1/3 ; carrier factor -1/(2 s0^2)=%.3f -> k=%.5f"%(np.sqrt(2.5),s0+1/(2*s0),-1/(2*s0**2),-1/(2*s0**2)/3))
hbarc=197.3269804; mp=938.27208816
print("   proton R = 1.76777 hbar/(M c) = %.4f fm (CODATA r_p 0.8409)"%(1.76777*hbarc/mp))
print("   g/2 = (MR/(E R)) * g_mode/2 = %.4f * %.4f = %.4f (electron 1.00116)"%((s0+1/(2*s0))/s0, 2/3, (s0+1/(2*s0))/s0*2/3))
dE=(np.sqrt(2.5)-1)*s0; print("   (E2-E1)/M = %.4f -> nucleon: next level %.0f MeV above (Delta-N = %.0f MeV; M_Delta/M_N measured %.4f vs model %.4f)"%(dE/(s0+1/(2*s0)),dE/(s0+1/(2*s0))*mp,1232-mp,1232/mp,1+dE/(s0+1/(2*s0))))
print("2. radial Dirac, kappa=-1, sharp wall m=-m inside, +m outside, R=1")
def solve(mR, R=1.0):
    m=mR/R
    def mass(r): return -m if r<R else m
    def rhs(r,y,lam):
        G,F=y; mm=mass(r); return [G/r+(mm+lam)*F, -F/r+(mm-lam)*G]
    def shoot(lam, out=False):
        r0=1e-6; G0=r0; F0=(-m-lam)*r0**2/3  # small-r series: G~r, F~ (m_in - lam) r^2/3
        F0=(mass(0)-lam)*r0**2/3
        rmax=R+12/m
        s=solve_ivp(lambda r,y: rhs(r,y,lam),[r0,R],[G0,F0],rtol=1e-12,atol=1e-14,dense_output=True)
        s2=solve_ivp(lambda r,y: rhs(r,y,lam),[R,rmax],s.y[:,-1],rtol=1e-12,atol=1e-14,dense_output=True)
        if out: return s,s2
        return s2.y[0,-1]
    lams=np.linspace(0.05*m,0.999*m,400); vals=[shoot(l) for l in lams]
    k=[i for i in range(len(vals)-1) if np.sign(vals[i])!=np.sign(vals[i+1])][0]
    lam=brentq(shoot,lams[k],lams[k+1],xtol=1e-14)
    s,s2=shoot(lam,True)
    r=np.concatenate([np.linspace(1e-6,R,40001),np.linspace(R,R+12/m,40001)[1:]])
    Y=np.concatenate([s.sol(r[r<=R]),s2.sol(r[r>R])],axis=1); G,F=Y
    # trim tail growth: cut at min |G|
    nrm=np.trapezoid(G**2+F**2,r); G/=np.sqrt(nrm); F/=np.sqrt(nrm)
    B=np.trapezoid(G**2-F**2,r); I=-2*np.trapezoid(r*G*F,r)
    J3=-2*np.trapezoid(r**3*G*F,r); D2=np.trapezoid(r**2*(G**2-F**2),r); N2=np.trapezoid(r**2*(G**2+F**2),r)
    return lam*R,B,I,J3,D2,N2
for mR in [4,10]:
    lR,B,I,J3,D2,N2=solve(mR)
    print("   mR=%d: lambda R=%.5f B=%.5f k_eq=(2+B)/6=%.6f ; 2 lam I-(2+B)=%.1e ; 2 lam J3-(2N2+3D2)=%.1e"%(mR,lR,B,(2+B)/6,2*lR*I-(2+B),2*lR*J3-(2*N2+3*D2)))
print("   A: sharp 4 -> lambda R 1.03289, B 0.07205, k 0.345341")
