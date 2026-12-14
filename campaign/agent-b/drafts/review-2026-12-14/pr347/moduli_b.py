"""Agent B: moduli counts for the LAW-0157/0158 bicubic monad, by counting Hom and Aut."""
from math import comb
def h0(a,b):  # sections of O(a,b) on the bicubic for a,b<3 (no P relations)
    return comb(a+2,2)*comb(b+2,2) if a>=0 and b>=0 else 0
# complex structure: invariant bicubics up to scale; full count from known h21
hom=3*h0(0,1)+3*h0(1,0)+3*h0(1,2)+3*h0(2,1)
autB=9+9; autC=1+1+h0(1,1)
print('upstairs bundle moduli: Hom(B,C)',hom,'- Aut(B)',autB,'- Aut(C)',autC,'+ 1 =',hom-autB-autC+1)
# invariant parts: map vector (a,b,c1..c6,d1..d6) = 14; Aut(B)^G = 2 scalars (Heisenberg irreps); Aut(C)^G = 2 scalars + 1 invariant bilinear sum x_i y_i
inv=14-2-3+1
print('invariant bundle moduli:',inv)
# invariant bicubics: weight-0 shift orbits of (3,3) monomials
import itertools
def tern(n): return [(a,b,n-a-b) for a in range(n+1) for b in range(n+1-a)]
mons=[x+y for x in tern(3) for y in tern(3)]
sh=lambda e:(e[2],e[0],e[1],e[5],e[3],e[4])
wt=lambda e:(e[1]+2*e[2]-e[4]-2*e[5])%3
orbs={frozenset({e,sh(e),sh(sh(e))}) for e in mons if wt(e)==0}
print('invariant bicubic orbits',len(orbs),'-> invariant complex structure moduli',len(orbs)-1,'(Aut(P2xP2)^G = scalars)')
print('upstairs h21 check: dim H0(O(3,3))=100, minus Aut(P2xP2) dim 16, minus scale 1 =',100-16-1)
print('combined invariant',inv+len(orbs)-1,'; after two conditions',inv+len(orbs)-1-2)
# shear redundancy: the only invariant (1,1) bilinear is sum x_i y_i
bil=[x+y for x in tern(1) for y in tern(1)]
inv11={frozenset({e,sh(e),sh(sh(e))}) for e in bil if wt(e)==0}
print('invariant (1,1) orbits:',len(inv11),[sorted(o) for o in inv11])
print('shear by lam*sum x_i y_i: c_i -> c_i + lam*a, d_i -> d_i + lam*b (i=1,2,3), so Delta = b c1 - a d1 is the invariant')
