# B: the LAW-0477 four-mode rule P4 = P1 - 3P2 + 3P3 is the vanishing third difference,
# so it holds for every inverse gain that is quadratic in the mode index
from fractions import Fraction as F
import random
random.seed(478)
for _ in range(5):
    a,b,c=(F(random.randint(-9,9),random.randint(1,9)) for _ in range(3))
    P=[a+b*n+c*n*n for n in (1,2,3,4)]
    assert P[3]==P[0]-3*P[1]+3*P[2]
print("quadratic in n: rule holds exactly for 5 random quadratics")
# one quasistatic pole: inverse gain A + B q_n^2 with q_n = n pi/L -> quadratic in n -> rule holds
A,B=F(3),F(1,7); P=[A+B*n*n for n in (1,2,3,4)]
print("one pole A+B n^2:", P[3]==P[0]-3*P[1]+3*P[2])
# a resonant (two-pole) inverse gain breaks it
P=[1/(F(5)-F(n*n,1))+F(2) if n*n!=5 else None for n in (1,2,3,4)]
print("resonant 1/(5-n^2)+2: residual", P[3]-(P[0]-3*P[1]+3*P[2]))
