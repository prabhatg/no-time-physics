import sympy as sp, mpmath as mp
u,s,t,al,be=sp.symbols('u s t alpha beta',positive=True)
print("1. H(t,s)=1 for reciprocal-affine a: a=1/(alpha+beta*eta)")
a=lambda e:1/(al+be*e)
I=6*sp.integrate(u*(1-u)*a(s+u*(t-s))**4,(u,0,1))
print("   a(t)^2 a(s)^2 - 6*int u(1-u)a^4 =",sp.simplify(a(t)**2*a(s)**2-I))
print("2. Radiation a=eta (zero scalar curvature), scale doubling s=1,t=2")
ar=lambda e:e
Ir=6*sp.integrate(u*(1-u)*ar(1+u)**4,(u,0,1))
H2=sp.nsimplify((ar(2)*ar(1))**2/Ir)
print("   6*int =",Ir," H^2 =",H2," H =",sp.N(sp.sqrt(H2),10),"(A: amplitude .834576, arrival 140/201)")
print("   1-H^2 =",1-H2,"(A: 61/201 routed away)")
print("3. de Sitter a=-1/(H eta) is reciprocal-affine, so H(t,s)=1 there: residual only R/3 (A says de Sitter keeps the R/3 term)")
print("4. Four stations a=1+eta at 0,1/3,2/3,1: gain-cancelling ratios of H")
a4=lambda e:1+e
def Hn(t0,s0):
    v=6*sp.integrate(u*(1-u)*a4(s0+u*(t0-s0))**4,(u,0,1))
    return a4(t0)*a4(s0)/sp.sqrt(v)
R=sp.Rational
c=[R(0),R(1,3),R(2,3),R(1)]
r1=Hn(c[2],c[0])*Hn(c[3],c[1])/(Hn(c[3],c[0])*Hn(c[2],c[1]))
r2=Hn(c[1],c[0])*Hn(c[3],c[2])/(Hn(c[3],c[0])*Hn(c[2],c[1]))
r3=Hn(c[1],c[0])*Hn(c[3],c[1])/(Hn(c[3],c[0])*Hn(c[1],c[1]+0) if False else 1)
print("   H(0,2/3)H(1/3,1)/(H(0,1)H(1/3,2/3)) =",sp.N(r1,10))
print("   H(0,1/3)H(2/3,1)/(H(0,1)H(1/3,2/3)) =",sp.N(r2,10),"(A: 1.0360646 vs 1)")
print("5. Reciprocal-affine a(eta)=1/(alpha+beta eta) in cosmic time: dt=a d eta gives a = exp(-beta t) (de Sitter) or constant (Minkowski)")
tt=sp.symbols('tcos'); e=sp.symbols('e',positive=True)
print("   t(eta) =",sp.integrate(1/(al+be*e),e),"-> a = 1/(alpha+beta eta) = exp(-beta t)")
print("6. If light used the bare link rule: flux factor H^2 for scale doubling (z=1)")
for name,f,t1 in [("radiation a=eta",lambda x:x,2),("matter a=eta^2",lambda x:x**2,sp.sqrt(2))]:
    v=6*sp.integrate(u*(1-u)*f(1+u*(t1-1))**4,(u,0,1))
    print("   %s: H^2 = %s"%(name,sp.N((f(t1)*f(1))**2/v,6)))
# LCDM numerically: a(eta) from Friedmann with Om=0.315, conformal time in units 1/H0
Om=0.315; OL=1-Om
mp.mp.dps=20
def deta_da(a): return 1/(a*a*mp.sqrt(Om/a**3+OL))
def eta(a): return mp.quad(deta_da,[1e-8,a])
def a_of_eta(et): return mp.findroot(lambda a: eta(a)-et, 0.7)
for z in (0.5,1.0,2.0):
    a0=1/(1+z); e0=eta(a0); e1=eta(1)
    v=6*mp.quad(lambda x: x*(1-x)*a_of_eta(e0+x*(e1-e0))**4,[0,1])
    H2=(a0*1)**2/v
    print("   LCDM z=%.1f: H^2 = %s, implied distance-duality eta=d_L/((1+z)^2 d_A) = H^-1 = %s"%(z,mp.nstr(H2,6),mp.nstr(1/mp.sqrt(H2),6)))
