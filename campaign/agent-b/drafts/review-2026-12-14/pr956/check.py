"""Agent B replay of LAW-0451 (#956). Own code."""
import numpy as np
from math import sqrt, pi, exp, tanh, cosh
from scipy.optimize import minimize_scalar
print("== 1. E(L) = mu L + (pi/L) K, K = Q^2 e^{-2phi} + N^2 e^{2phi}: L* = sqrt(pi K/mu), M = 2 sqrt(pi mu K)")
mu=1.0
def M(Q,N,phi=0.0):
    K=Q*Q*exp(-2*phi)+N*N*exp(2*phi); r=minimize_scalar(lambda L: mu*L+pi*K/L,bounds=(1e-3,1e3),method="bounded")
    return r.fun
me=M(1,1)
for N,a in ((2,"1.58113883"),(3,"2.236067977")):
    print("   (Q,N)=(1,%d): M/M_e = %.8f (A: %s)"%(N,M(1,N)/me,a))
Ma=lambda Q,N,p: 2*sqrt(pi*mu*(Q*Q*exp(-2*p)+N*N*exp(2*p)))
print("   largest ratio over any common phi: (1,2) -> %.4f, (1,3) -> %.4f (analytic M; limit N as phi grows; A: ceilings 2 and 3); measured 206.77 and 3477.23"%(max(Ma(1,2,p)/Ma(1,1,p) for p in np.linspace(-20,20,801)),max(Ma(1,3,p)/Ma(1,1,p) for p in np.linspace(-20,20,801))))
print("== 2. the gravity-speed identity a^2 + v^2/c^2 = 1")
for Q,N in ((1,2),(1,3),(2,1),(1,1)):
    a=(N*N-Q*Q)/(N*N+Q*Q); v=2*Q*N/(N*N+Q*Q)
    print("   (%d,%d): a = %.3f, v = %.3f, a^2+v^2 = %.6f; a = tanh(ln(N/Q)) = %.3f"%(Q,N,a,v,a*a+v*v,tanh(np.log(N/Q))))
print("   it is the Pythagorean (tanh, sech) parametrization of the charge-winding mix, not a dynamical result")
print("== 3. electron loop radius = 2 hbar/(m_e c) = %.4f fm (A: 772.3185)"%(2*197.3269804/0.51099895))
