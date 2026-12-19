import numpy as np
print("1. Sign of the conditional cost slope d(F1-F0)/du = k(2P1-P0) at unit weights, zero mixing (response.md closed form)")
for name,k in [("fundamental",.375),("adjoint",1.)]:
    P=lambda b:1/(1+np.exp(2*(k*(3+b)-2)))
    s=k*(2*P(1)-P(0))
    print(f" {name}: k={k} P0={P(0):.4f} P1={P(1):.4f} slope={s:+.4f} -> predicted count shift sign {'-' if s>0 else '+'}")
print(" Reported shifts: fundamental -0.110833, adjoint +0.0588405. Sign follows the slope (energy per unit volume), not the total cost.")
print()
print("2. Mixed-source statistic D = log Z11 Z00/(Z10 Z01) = -beta (F11-F10-F01+F00): the connected interaction free energy;")
print("   any source term depending on one source alone cancels exactly (checked symbolically below).")
import sympy as sp
a,b,c,i=sp.symbols('a b c i')
F={ (0,0):c,(1,0):c+a,(0,1):c+b,(1,1):c+a+b+i }
print("   F11-F10-F01+F00 =",sp.simplify(F[(1,1)]-F[(1,0)]-F[(0,1)]+F[(0,0)]))
