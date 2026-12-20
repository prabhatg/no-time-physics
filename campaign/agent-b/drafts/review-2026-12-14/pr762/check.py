# Agent B independent checks for LAW-0360 (#762)
import numpy as np, sympy as sp
rng=np.random.default_rng(360)
print("1. Subdivision of the count-phase clock (mu events in the diamond, halves mu/16 each)")
mu=4096.0; wT=1.0; M=400000
Nrest=rng.poisson(mu*(1-2/16),M); N1=rng.poisson(mu/16,M); N2=rng.poisson(mu/16,M)
full=wT*(Nrest+N1+N2)/mu; halves=(wT/2)*N1/(mu/16)+(wT/2)*N2/(mu/16)
v=wT**2/mu
print("  Var(full)/v =",round(full.var()/v,3)," Var(halves)/v =",round(halves.var()/v,3)," Var(mismatch)/v =",round((halves-full).var()/v,3),"(A: 1, 8, 7)")
print("2. Milburn-type bound from |a+ib| <= 1 with gamma = r(1-a), Omega = r b")
r,g,O=sp.symbols('r gamma Omega',positive=True)
a=1-g/r; b=O/r
print("  r^2(1-|a+ib|^2) =",sp.expand(r**2*(1-(a**2+b**2)))," >= 0  <=>  Omega^2 + gamma^2 <= 2 r gamma")
print("3. Clock-field sign flip ratio")
print("  (215/148)/(-13/4) =",sp.Rational(215,148)/sp.Rational(-13,4)," =",float(sp.Rational(-215,481)),"; table ratio .06817/-.15260 =",round(.06817/-.15260,5))
print("4. Commutator identity -2 Tr(H L*H) = sum r_j ||[U_j,H]||^2 (random check)")
n=4; H=rng.normal(size=(n,n)); H=H+H.T
Us=[np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0] for _ in range(3)]; rs=rng.random(3)
LH=sum(rj*(U.conj().T@H@U-H) for rj,U in zip(rs,Us))
lhs=-2*np.trace(H@LH).real; rhs=sum(rj*np.linalg.norm(U@H-H@U)**2 for rj,U in zip(rs,Us))
print("  lhs - rhs =",round(lhs-rhs,12))
print("5. A's target g* = G hbar/(c^3 l^2) = (l_P/l)^2 from LAW-0352 induced gravity: g* = 12 pi/(C A1), A1 <= 1")
for name,C in (("SM + 3 nu_R, xi=0",4),("MSSM, xi=1/6",13),("MSSM, xi=0",111)):
    print("  %-20s C = %3d  g* >= %.3f  l/l_P <= %.3f"%(name,C,12*np.pi/C,np.sqrt(C/(12*np.pi))))
