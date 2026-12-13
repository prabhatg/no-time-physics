# Agent B: (a) when can a non-partner scalar share the photon cone at one loop; (b) anomaly targets for D3 probes of
# constant-tau 7-brane stacks (Kodaira list) and for N background D3s.
import sympy as sp
from fractions import Fraction as Fr
c=sp.symbols('c',real=True)
# (a) photon direction e, scalar direction n; each loop state with charge vector Q and weight w contributes
#     A ~ w (Q.e)^4, beta_n/2 ~ w (Q.e)^2 (Q.n)^2.  Agent A's model: Q=(1,+-c) x9 each, spectator (0,1) x3.
st=[((1,s*c),9) for s in (1,-1)]+[((0,1),3)]
A=sum(w*Q[0]**4 for Q,w in st)/3; b=sum(w*Q[0]**2*Q[1]**2 for Q,w in st)/3
print('A',A,' beta2/2',sp.expand(b),' equal at c^2 =',sp.solve(sp.Eq(A,b),c))
print('per-state condition (Q.e)^2 (Q.e)^2-(Q.n)^2 = 0 for each charged state:',[sp.factor(Q[0]**2*(Q[0]**2-Q[1]**2)) for Q,w in st])
print('-> equality is stable under changing masses/multiplicities only if |Q.n|=|Q.e| for every state charged under e.')
# (b) rank-one SCFTs on D3 probes of 7-branes (a, c, Coulomb dimension D)
th={'H0':(Fr(43,120),Fr(11,30),Fr(6,5),2),'H1':(Fr(11,24),Fr(1,2),Fr(4,3),3),'H2':(Fr(7,12),Fr(2,3),Fr(3,2),4),
    'D4':(Fr(23,24),Fr(7,6),Fr(2),6),'E6':(Fr(41,24),Fr(13,6),Fr(3),8),'E7':(Fr(59,24),Fr(19,6),Fr(4),9),'E8':(Fr(95,24),Fr(31,6),Fr(6),10)}
print('name  2a-c==(2D-1)/4   8*Delta a   6(D-1)   D==12/(12-n7)   deficit/pi')
for k,(a,cc,D,n7) in th.items():
    da=a-Fr(5,24)
    print(k,2*a-cc==(2*D-1)/4,8*da,6*(D-1),D==Fr(12,12-n7),Fr(n7,6))
N=sp.symbols('N',positive=True); D=sp.symbols('D',positive=True)
aN=lambda n: D*n**2/4+(D-1)*n/2-sp.Rational(1,24)
print('N background D3s: 8*Delta a =',sp.expand(8*(aN(N+1)-aN(N)-sp.Rational(5,24)-sp.Rational(1,24))),'; D4 (D=2):',sp.expand(8*(aN(N+1)-aN(N)-sp.Rational(1,4))).subs(D,2))
