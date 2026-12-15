"""Agent B toy for LAW-0193's moving-gap failure.
Two equal particles with EXACT relativistic dispersion w(p)=sqrt(1+p^2) in 1+1D (infinite volume, q-integral),
bound by a contact interaction of strength g.  Three Hamiltonian treatments of the same contact:
  (a) instantaneous lab-frame potential (like a capacitor -kappa/L):   1 = g * Int dq/2pi 1/(w1+w2-E)
  (b) local field-theory contact, forward time-ordering only (Tamm-Dancoff, no pair creation):
                                                                     1 = g * Int dq/2pi 1/(4 w1 w2 (w1+w2-E))
  (c) same contact with the backward (Z-graph / counter-rotating) term:  1 = g * Int dq/2pi (w1+w2)/(2 w1 w2 ((w1+w2)^2-E^2))
(c) is the covariant bubble, a function of s=E^2-P^2 only.  Tune g so the rest energy E0 is the same in all three,
then score the moving gap at P=2 exactly as LAW-0193 does:
   score = [T(P)-E(P)] / [sqrt(4+P^2) - sqrt(E0^2+P^2)],  T(P)=sqrt(4+P^2)."""
import numpy as np
from scipy import integrate, optimize
def w(p): return np.sqrt(1+p*p)
def kern(kind,q,E,P):
    a,b=w(P/2+q),w(P/2-q)
    if kind=='a': return 1/(a+b-E)
    if kind=='b': return 1/(4*a*b*(a+b-E))
    return (a+b)/(2*a*b*((a+b)**2-E**2))
LAM=None
def bubble(kind,E,P):
    f=lambda q: kern(kind,q,E,P)/(2*np.pi)
    up=LAM if kind=='a' else np.inf
    return 2*integrate.quad(f,0,up,limit=800)[0]
print("E0   kind  g        E(P=2)     score   pair speed (constituent speed is exactly relativistic; score=1 is Lorentz-covariant binding)")
rows=[]
import sys
for LAM in (np.pi,10.0):
  print('instantaneous (a) uses relative-momentum cutoff',LAM)
  for E0 in (1.95,1.8,1.5,1.0):
      for kind in ('abc' if LAM==np.pi else 'a'):
          g=1/bubble(kind,E0,0.0)
          P=2.0; T=np.sqrt(4+P*P)
          EP=optimize.brentq(lambda E: g*bubble(kind,E,P)-1, 0.0, T-1e-9)
          sc=(T-EP)/(T-np.sqrt(E0**2+P*P))
          rows.append((E0,kind,g,EP,sc))
          v=np.sqrt(EP**2-E0**2)/P
          print(f"{E0:4.2f}  ({kind})  {g:8.4f}  {EP:.8f}  {sc:7.4f}   pair speed {v:.5f}")
