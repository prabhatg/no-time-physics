# Agent B checks for LAW-0264 (#567). Numerical unless stated.
import mpmath as mp
mp.mp.dps=30
M=mp.mpf('2.435e18'); f=mp.sqrt(mp.mpf('0.938272')*M); m=1100; G=mp.mpf(1555850)
H2=G**4/(3*M**2); B0=16*mp.pi**2; d=2
print("H^2 = %.5e GeV^2"%float(H2))
N0=(m/f)**2
def bound(gY,rs,r=mp.mpf('0.01')):
    s0=mp.mpf(rs)**2; smin=s0*(1-r); w=gY**4/6
    V0=192*w*N0*s0*((1+r)*mp.log(1+r)+(1-r)*mp.log(1-r))/(4*B0**3*H2)
    q=B0*H2/(4*d*N0*smin); a=mp.sqrt(2)*mp.pi**3/16; eps=a*mp.sqrt(q*V0)
    return V0, eps, V0*(2/(mp.sqrt(4+eps**2)+eps))**2
for gY in ('0.32','0.36','0.41'):
    for rs in ('1e7','3.7123e7'):
        V0,eps,b=bound(mp.mpf(gY),rs)
        print("gY=%s sqrt(s0)=%s: V0=%.2f eps=%.3e bound=%.2f"%(gY,rs,float(V0),float(eps),float(b)))
# eta-problem scale: what fermion mass gives one-loop curvature ~ H^2?
for mf in (1100,45e3,1e7):
    c=(mf/f)**2*mf**2/B0
    print("fermion %.3g GeV, unit winding: (m/f)^2 m^2/16pi^2 = %.3e H^2"%(mf,float(c/H2)))
# QCD scale with seven massless new flavors (one-loop step matching)
mu,md,ms=mp.mpf('2.2e-3'),mp.mpf('4.7e-3'),mp.mpf('0.095')
Ms=[mp.mpf(45e3)]*5+[mp.mpf(3e5)]*2   # D, Q x4 at 45 TeV; U+,U- at 300 TeV
prod=1
for x in Ms: prod*=x
L3=mp.mpf('0.30')
L7=(L3**27*(mu*md*ms/prod)**2)**(mp.mpf(1)/19)
print("Lambda_7 = %.3e GeV (A: 10.48 keV)"%float(L7))
# anomalous-dimension enhancement needed for K~3196 between Lambda_7 and 45 TeV
K=3196; ratio=45e3/L7
print("M/Lambda_7 = %.3e ; gamma_m needed for K=3196: %.3f"%(float(ratio),float(mp.log(K)/mp.log(ratio))))
# flavor counts at the origin and two-loop Banks-Zaks fixed point
for nf in (10,13):
    b0=11-2*nf/3; b1=102-38*nf/3
    astar=-4*mp.pi*b0/b1 if b1<0 else None
    print("nf=%d: b0=%.3f b1=%.3f two-loop IR fixed point alpha*=%s"%(nf,b0,b1,"%.3f"%float(astar) if astar else "none"))
# theta shift when Phi -> -Phi: PQ rotation by pi times color anomaly 2N
for N in (mp.mpf('0.5'),):
    print("unit color anomaly N=%s: Phi->-Phi shifts theta by 2N*pi = %.4f*pi"%(N,float(2*N)))
# eta problem: largest unit-winding fermion mass with one-loop curvature below the .052662 H^2 tolerance
mmax=(B0*f**2*H2*mp.mpf('0.052662'))**0.25
print("unit-winding fermion mass with (m/f)^2 m^2/16pi^2 < .052662 H^2: m < %.1f GeV"%float(mmax))
# new pseudo-Goldstone mass^2 ~ Lambda_7 * m_q(X), m_q = 45 TeV * X/f; frozen when below H
H=mp.sqrt(H2)
Xf=H2*f/(L7*45e3)
print("H = %.3e GeV ; Lambda_7/H = %.1f ; pion mass equals H at |X| ~ %.2e GeV"%(float(H),float(L7/H),float(Xf)))
# Dashen theta=pi condition 1/m_min < sum_{others} 1/m_j for masses proportional to (45,45,45,45,45,300,300) TeV
ms_=[45]*5+[300]*2
print("Dashen test: 1/m_min = %.4f, sum of others = %.4f -> CP broken at theta=pi: %s"%(1/45,4/45+2/300,1/45<4/45+2/300))
# proton lifetime in the seven-flavor gauge example: M_X^4 and alpha_G^-2 scaling from A's 3.548e34 at 6.148e15, x=33.59
tau=3.548e34*(14.753/6.148)**4*(24.649/33.593)**2
print("seven-flavor proton p->e+pi0 rough scaling: %.2e yr"%tau)
