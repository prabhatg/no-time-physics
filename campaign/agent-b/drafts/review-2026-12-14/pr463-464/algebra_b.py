"""Agent B, LAW-0214 review. Symbolic checks of the steps in density.md that are not in Lean, plus the calibration
cross-check between LAW-0213 and LAW-0214 numbers."""
import sympy as sp
t,Q,T,x,z=sp.symbols('t Q T x z',positive=True)
X=lambda q: t/(t+q)                     # single gravity mass
print("single mass: X(2Q) - X/(2-X) =", sp.simplify(X(2*Q)-X(Q)/(2-X(Q))), "(equality; mixtures >= by convexity of x/(2-x))")
print("x^2 <= 2[2x/(2-x)-x] on [0,1]: RHS-LHS =", sp.factor(2*(2*x/(2-x)-x)-x**2))
I=sp.integrate(2*Q*X(2*Q)-Q*X(Q),(Q,0,T))
print("int_0^T [H(2Q)-H(Q)] dQ / t^2 - [log(1+T/t) - log(1+2T/t)/2] =", sp.simplify(sp.expand_log(I/t**2-(sp.log(1+T/t)-sp.log(1+2*T/t)/2),force=True)))
print("(1+z)^2/(1+2z) - z/2 =", sp.factor((1+z)**2/(1+2*z)-z/2), "(>0)")
print("lim Q->oo Q[H(2Q)-H(Q)] for one mass =", sp.limit(Q*(2*Q*X(2*Q)-Q*X(Q)),Q,sp.oo), " = t^2/2: positive matter keeps a 1/Q tail set by the second moment")
import math
B=8*math.log(2)/3; MP4=(B/(2*math.pi))**2
print("17.18059^(1/4) =", round(17.18059**.25,6), "(A: calibrated ratio 2.035914)")
print("4.67329/17.18059 =", round(4.67329/17.18059,6), "; LAW-0213 literal density 3.14308 M_P^4 in tower units =", round(3.14308*MP4,6))
print("1/(4k^2)=3/(8 pi) means k^2 =", round(2*math.pi/3,6))
