# Agent B checks for LAW-0263 (#565). Numerical unless stated.
import mpmath as mp
from scipy.integrate import quad
import numpy as np
mp.mp.dps=30
M=2.435e18; mp_=0.93827; f=float(mp.sqrt(M*mp_)); mL=1100.0
print("f = %.5e GeV"%f)
# 1. winding-two mass m_L = y Phi^2/Lambda
Lam=f**2/mL; MX=6.148e15
print("Lambda for y=1: %.4e GeV; Lambda/MX = %.3f; y needed at Lambda=MX: %.3f"%(Lam,Lam/MX,MX/Lam))
print("m_L for y=1, Lambda=MX: %.1f GeV"%(f**2/MX))
# dimension-8 profile operator scale: m_L=a f*3 z^2 near origin -> 3a Phi|Phi|^4/f^4
a=mL/f; Lam8=f/(3*a)**0.25
print("a = %.4e; S2 leading operator 3a Phi|Phi|^4/f^4 -> Lambda_8 = %.3e GeV"%(a,Lam8))
# 2. anomaly ratios: D1 color triplet (Q=-1/3) winding 1; L doublet (charges 0,-1) winding w
for w in (0,1,2):
    E=1/3+w*1.0; N=0.5; EN=E/N
    g=9.63*abs(EN-1.92)/abs(2/3-1.92)
    print("L winding %d: E/N = %.4f, g_agamma = %.2f e-13 /GeV, helioscope rate ratio (g^4) = %.1f"%(w,EN,g,(g/9.63)**4))
# 3. origin curvature with m^2 = c X^(2w): second derivative of F(m^2) for F = m^4 ln m^2 and m^2 ln m^2 at X->0
for w in (1,2):
    for name,F in (("m^2 ln m^2",lambda d: d*mp.log(d)),("m^4 ln m^2",lambda d: d*d*mp.log(d)),("m^2",lambda d:d)):
        h=[mp.mpf(10)**-k for k in (3,5,7)]
        vals=[(F(x**(2*w)) - 2*F(mp.mpf(0)+mp.mpf(10)**-60) + F(x**(2*w)))/x**2 if False else 2*(F(x**(2*w))-0)/x**2 for x in h]
        print("winding %d, %-11s: 2[F(m^2(X))-F(0)]/X^2 at X=1e-3,1e-5,1e-7: %s"%(w,name,", ".join("%.2e"%float(v) for v in vals)))
# 4. smoothstep properties
S2=lambda z:z*z*(3-2*z); dS2=lambda z:6*z-6*z*z
S1=lambda z:2*z-z*z; dS1=lambda z:2-2*z
print("S2(1)=%g S2'(1)=%g ; S1(1)=%g S1'(1)=%g"%(S2(1),dS2(1),S1(1),dS1(1)))
# d ln m / d ln r at r=f for m = a Phi S(z), z=r^2/f^2: 1 + 2 S'(1)/S(1)
print("radial exponent p_L at f: linear 1, S1 %g, S2 %g, winding-two 2"%(1+2*dS1(1),1+2*dS2(1)))
# 5. regenerated linear coefficient from Phi self-contraction in dim reg, t = m^2/(16 pi^2 f^2)
for name,m in (("radial 9059 GeV",9059.0),("D2 cutoff 10 PeV",1e7),("cutoff f",f)):
    t=m*m/(16*np.pi**2*f*f)
    print("%-18s t = %.3e ; S2 linear coefficient ~ 3*(2!)*t^2*... order t^2 = %.2e"%(name,t,t*t))
# 6. proton lifetime scaling with M_X^4 from A's benchmark
tau=4.571; r=(6.148/6.54988)**4
print("tau at 6.148e15 (M_X^4 only) = %.2f e34 yr; ratio to SK 2.4 = %.2f; to HK 7.8 = %.2f"%(tau*r,tau*r/2.4,tau*r/7.8))
# 7. trace (rho-3P)/T^4 from a massive Dirac species, g dof
def c_species(m,T,g,boson=False):
    s=-1 if boson else 1
    I=quad(lambda p: p*p*m*m/np.sqrt(p*p+m*m)/(np.exp(np.sqrt(p*p+m*m)/T)+s),0,60*T+10*m,limit=200)[0]
    return g/(2*np.pi**2)*I/T**4
for name,m,g in (("Q 45 TeV (24 dof)",45e3,24),("D1 45 TeV (12)",45e3,12),("L 1.1 TeV (8)",1100,8),("D2 10 PeV (12)",1e7,12)):
    Ts=np.logspace(np.log10(m)-2,np.log10(m)+1,400); cs=[c_species(m,T,g) for T in Ts]; i=int(np.argmax(cs))
    print("%-20s peak c = %.3f at T = %.3g GeV (T/m = %.2f)"%(name,cs[i],Ts[i],Ts[i]/m))
# sudden preparation fraction F ~ 2.06e-4 (2500/Ti) sqrt(ci/c2500): sensitivity
for Ti,ci,c25 in ((15000,0.3,0.05),(60000,0.3,0.05),(2500,1,1)):
    print("Ti=%g ci=%.2f c2500=%.2f -> F = %.2e"%(Ti,ci,c25,2.06e-4*(2500/Ti)*np.sqrt(ci/c25)))
print("c ratio needed for F=1 at Ti=15 TeV: %.2e"%((1/(2.06e-4*(2500/15000)))**2))
