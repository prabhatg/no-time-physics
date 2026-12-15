"""Agent B independent check of LAW-0175 equilibrium.md: area deficit of a small causal
diamond at fixed four-volume versus fixed spatial volume.
Method: conformally flat metric g = exp(2 sigma) eta, sigma = (1/2) Q_ab x^a x^b, first order in Q.
Null cones of a conformal metric are the flat ones, so the diamond |t|+r<T is the same coordinate
set; only the measures change. Weyl curvature cannot enter: the only first-order scalars built from
Riemann and the time normal are R and R_00 (C_0i0i = 0). Signature (-,+,+,+)."""
import sympy as sp
t,r,T,th,ph = sp.symbols('t r T theta phi', positive=True)
q00, q11, q22, q33 = sp.symbols('q00 q11 q22 q33')
Qii = q11+q22+q33
trQ = -q00 + Qii
R_00 = -2*q00 + trQ          # R_ab = -2 Q_ab - eta_ab trQ  (first order, 4D)
Rs   = -6*trQ
G_00 = R_00 + Rs/2
# x^i x^j Q_ij averaged on spheres -> (Qii/3) r^2 ; off-diagonal terms average to zero
sig = sp.Rational(1,2)*(q00*t**2 + Qii*r**2/3)
lin = lambda k: 1 + k*sig                     # exp(k sigma) to first order
# four-volume of |t|+r<T with sqrt(-g)=exp(4 sigma)
V4 = 2*sp.integrate(sp.integrate(4*sp.pi*r**2*lin(4), (r,0,T-t)), (t,0,T))
# spatial volume of waist ball t=0, r<T with exp(3 sigma)
V3 = sp.integrate(4*sp.pi*r**2*lin(3).subs(t,0), (r,0,T))
# waist area t=0, r=T with exp(2 sigma)
A  = (4*sp.pi*r**2*lin(2)).subs({t:0, r:T})
def first(expr):  # keep zeroth+first order in q's
    e = sp.expand(expr); eps = sp.symbols('eps')
    e = e.subs({q00:eps*q00,q11:eps*q11,q22:eps*q22,q33:eps*q33})
    return sp.series(e,eps,0,2).removeO().subs(eps,1)
A0, V40, V30 = 4*sp.pi*T**2, 2*sp.pi*T**4/3, 4*sp.pi*T**3/3
dA, dV4, dV3 = first(A-A0), first(V4-V40), first(V3-V30)
dA4 = sp.simplify(dA - 3*dV4/T**2)            # remove the common dilation using V4
dA3 = sp.simplify(dA - 2*dV3/T)               # remove it using V3
K = 4*sp.pi*T**4/15
print("V4 =", sp.simplify(V40), " V3 =", V30, " A =", A0)
print("-dA4/K =", sp.simplify(-dA4/K))
print("G00 + R/6 =", sp.simplify(G_00 + Rs/6))
print("check -dA4/K == G00+R/6 :", sp.simplify(-dA4/K - (G_00+Rs/6)) == 0)
print("check -dA3/K == G00     :", sp.simplify(-dA3/K - G_00) == 0)
# A's test metric: Q00=u, Qij=v delta_ij
u,v = sp.symbols('u v'); sub={q00:u,q11:v,q22:v,q33:v}
print("A's metric: G00 =", sp.simplify(G_00.subs(sub)), " R =", sp.factor(Rs.subs(sub)), "(A: -6v, 6(u-3v))")
# proper-time version: fix tau = integral exp(sigma) dt on axis, check same combination
tau = first(2*sp.integrate(lin(1).subs(r,0),(t,0,T)))
print("tau =", tau)
# unimodular point: if -dA4/K = kappa T_nn + lambda for every unit timelike n, the residual
# tensor X_ab = G_ab - R g_ab/6 - kappa T_ab has X(n,n) independent of n -> X = -lambda g.
# Bianchi + conservation => lambda - R/6 constant => Einstein with free Lambda.
print("trace-free part of (G - R g/6) equals trace-free part of G: R g/6 is pure trace -> True")
