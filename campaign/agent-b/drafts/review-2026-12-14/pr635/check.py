# Agent B independent checks of LAW-0298 (exact where possible)
from fractions import Fraction as F
import itertools, math
from mpmath import mp, mpf, factorial
mp.dps=60
# 1. Fidkowski-Kitaev spectrum from the extended Hamming [8,4,4] code (characters of the stabilizer group)
G=[[1,1,1,1,0,0,0,0],[0,0,1,1,1,1,0,0],[0,0,0,0,1,1,1,1],[1,0,1,0,1,0,1,0]]
words=set()
for c in itertools.product([0,1],repeat=4):
    w=tuple(sum(c[i]*G[i][j] for i in range(4))%2 for j in range(8)); words.add(w)
w4=[w for w in words if sum(w)==4]
print("codewords",len(words),"weight-4",len(w4))
# H=-sum S_c ; eigenvalue on character chi: -sum_{c in w4} chi(c); chi ranges over 16 characters of Z2^4
from collections import Counter
spec=Counter()
for chi in itertools.product([0,1],repeat=4):
    s=0
    for c in itertools.product([0,1],repeat=4):
        w=tuple(sum(c[i]*G[i][j] for i in range(4))%2 for j in range(8))
        if sum(w)==4: s+=(-1)**(sum(chi[i]*c[i] for i in range(4)))
    spec[-s]+=1
print("FK spectrum (energy:mult)",dict(sorted(spec.items())))
# 2. island asymptotics M=32
M=32
for g in (100,1000):
    d0=factorial(M)*mpf(1)/mpf(g)**(M-1); d1=mpf(5)*(M-1)/2/mpf(g)**3
    print("g=",g,"Delta0 leading",mp.nstr(d0,10),"Delta1 leading",mp.nstr(d1,10))
# gap maximum of leading charged gap is meaningless at small g; ratio of clocks
print("clock ratio Delta1/Delta0 at g=1000:", mp.nstr(mpf('7.751128683406e-8')/mpf('2.645623945604e-58'),6))
# 3. Delta N_eff for three Weyl nu_R decoupling above EW scale
for gs in (F(10675,100),F(10675,100)+F(21,4)):
    print("g*s=",float(gs),"DeltaNeff=",3*(10.75/float(gs))**(4/3))
# 4. dark matter
mp_=0.93827208816
for r in (5.36,5.364):
    print("ratio",r,"mass equal numbers",r*mp_,"per-baryon for 3 GeV",r*mp_/3)
print("constant Lambda over cone:",1/0.08755, "  cone/frozen:",0.08755/0.08743, "sigma of difference", (0.08755-0.08743)/math.hypot(0.00072,0.00072))
# 5. Charged-gap maximum over g in the two-level picture is not available; record scaling exponents
print("charged gap ~ t^4/g^3, neutral ~ t^32/g^31: both vanish as g->inf")
# 6. X = 5(B-L)-4Y versus SO(10) U(1)_X on one generation
fields={'Q':(F(1,3),F(1,6)),'uc':(F(-1,3),F(-2,3)),'ec':(F(1),F(1)),'dc':(F(-1,3),F(1,3)),'L':(F(-1),F(-1,2)),'Nc':(F(1),F(0))}
print("X charges:",{k:5*bl-4*y for k,(bl,y) in fields.items()}, " (standard SO(10) X is minus these)")
# 7. 3-4-5-0 chiral model anomaly
print("3-4-5-0: U(1)^2 left",3**2+4**2,"right",5**2+0**2)
