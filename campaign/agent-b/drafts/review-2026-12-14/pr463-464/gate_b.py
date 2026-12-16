"""Agent B, LAW-0213 review. Independent check of A's two-gate exclusion (gates.md) by linear programming over
nonnegative matter measures on a fine grid in t (Caratheodory: optimum is a few atoms, so a dense grid approximates
it from below). For each rho: maximize the paired reading subject to mass b, mean (rho-P/2)/b and the first gate
U(q) <= 1/101. Compare the maximum with .05. Numerical (float LP), not a certificate."""
import numpy as np
from scipy.optimize import linprog
B=8*np.log(2)/3; P=1/3; b=B-P
C=.065203837921548; D=.15678529349682
t=np.concatenate([np.logspace(-8,-2,150),np.linspace(0.01,40,4000),np.logspace(np.log10(40),6,200)])
best=(0,None)
rows=[]
for rho in np.concatenate([np.linspace(1/6+1e-4,4.2,240),np.linspace(4.2,16,40)]):
    q=(C/1.01)**2*np.sqrt(rho); h=(D/.99)**2*np.sqrt(rho)
    A=P*q*np.log1p(1/q); H=4*P*h*np.log(4*(1+h)/(1+4*h))
    cap=B/101-A
    if cap<0: rows.append((rho,None)); continue
    uq=q/(t+q); K=12*h*h/((t+h)*(t+4*h))
    res=linprog(-K,A_ub=[uq],b_ub=[cap],A_eq=[np.ones_like(t),t],b_eq=[b,rho-P/2],bounds=(0,None),method="highs")
    if res.status!=0: rows.append((rho,None)); continue
    val=(H-res.fun)/B; rows.append((rho,val))
    if val>best[0]: best=(val,rho,res.x)
feas=[r for r in rows if r[1] is not None]
print("rho range with feasible first gate:", round(feas[0][0],4), "to", round(feas[-1][0],4), " cells:", len(feas))
v,rho,x=best
idx=np.where(x>1e-9)[0]
print("max paired reading over all feasible rho:", round(v,9), "at rho", round(rho,5), "(A's certified bound .048842595 < .05)")
print("optimal atoms t:", np.round(t[idx],5), " weights:", np.round(x[idx],6))
