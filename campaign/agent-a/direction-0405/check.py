"""A direction check, not a data fit. Python 3.12, numpy and sympy."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from runpy import run_path
from hashlib import sha256
import sympy as s

file = Path(__file__).resolve().parent.parent / 'studies/LAW-0298/quartet.py'
print("LAW-0298 quartet.py SHA256", sha256(file.read_bytes()).hexdigest())
with redirect_stdout(StringIO()):
    model = run_path(str(file))
# Exterior basis with the first three modes color and the last two weak.
# Columns Q, u^c, d^c, L, e^c, N^c, H. Left-handed conventions.
species = {(1,1):0, (2,0):1, (2,2):2, (3,1):3, (0,2):4, (0,0):5}
ports = [species[((j & 7).bit_count(),(j >> 3).bit_count())]
         for j in model["even"] for spin in range(2)]
assert [ports.count(i) for i in range(6)] == [12,6,6,4,2,2]
rows = []
for mask in model["Q"]:
    row = [0]*7
    for i, port in enumerate(ports):
        if mask >> i & 1:
            row[port] += 1
    rows.append(tuple(row))
Y = s.Matrix([1,-4,2,-3,6,0,3])   # 6 Y
B = s.Matrix([1,-1,-1,-3,3,3,0])   # 3 (B-L)
S = s.Matrix.hstack(Y,B)
Q = s.Matrix(sorted(set(rows)))
print("quartet monomials, distinct rows, rank", len(rows), Q.rows, Q.rank())
print(Q.tolist())
assert Q*S == s.zeros(Q.rows,2)
assert s.Matrix([ports.count(i) for i in range(7)]).T*S == s.zeros(1,2)
A = s.Matrix([[1,1,0,0,0,0,1], [1,0,1,0,0,0,-1],
              [0,0,0,1,1,0,-1], [0,0,0,1,0,1,1],
              [3,0,0,1,0,0,0]])   # four Yukawas, weak anomaly
M = A.col_join(Q)
print("rank before and after quartet", A.rank(), M.rank())
assert S.rank() == 2 and A.rank() == M.rank() == 5 and M*S == s.zeros(M.rows,2)
a,b = s.symbols('a b')
q,u,d,l,e,n,h = S*s.Matrix([a,b])
for f in [2*q+u+d, 3*q+l, 6*q+3*u+3*d+2*l+e+n,
          6*q**3+3*u**3+3*d**3+2*l**3+e**3+n**3]:
    assert s.expand(f) == 0
print("local anomalies vanish for every linear combination")
# An additional row is a counterfactual control. It requires e.g. two flavors.
extra = s.Matrix([[0,0,0,0,0,4,0]])
assert M.col_join(extra).rank() == 6 and extra*Y == s.zeros(1,1) and (extra*B)[0] == 12
print("rank with an extra four-singlet interaction", M.col_join(extra).rank())
# Compact generator d*6Y+18*(B-L), with d = 1 mod 6. Same Z6 residues.
t = s.symbols("t", integer=True, nonnegative=True)
d0 = 1+6*t
p = d0*Y+6*B
assert all(s.expand((v-w)/6).is_integer for v,w in zip(p,Y))
assert p[0]-6*t == 7 and p[5] == 18  # gcd(6t+7,18)=1
qu,qd,qe = s.Rational(1,2)+p[0]/(6*d0),-s.Rational(1,2)+p[0]/(6*d0),-s.Rational(1,2)+p[3]/(6*d0)
assert s.cancel(2*qu+qd+qe)==0 and s.cancel(qu+2*qd-3/d0)==0
print("neutral hydrogen, neutron / abs(electron)",s.factor((qu+2*qd)/(-qe)))

# Integer charge bound, independent of the chosen family of explicit examples.
# Use the standard Z6 residues, one Higgs doublet, normalized generator.
import z3 as z
r,j = z.Ints("r j")
base = [j>0, j%2==1, r%6==1, r!=j, r+j!=0]
def test(name, constraints, outcome):
    k=z.Solver()
    k.add(*base,*constraints)
    ans=k.check()
    print(name,ans)
    assert ans==outcome
test("fixed H weight 3, nonzero ratio below 3/4",
     [j==1,4*z.Abs(r-j)<3*z.Abs(r+j)],z.unsat)
test("fixed H weight 3, ratio 3/4",[j==1,r==7,4*(r-j)==3*(r+j)],z.sat)
# With C=10^21, ratio < 1/C implies Higgs winding j >= C.
C=10**21
test("small nonzero ratio with winding below threshold",
     [j<C,C*z.Abs(r-j)<z.Abs(r+j)],z.unsat)
test("same small ratio with a large winding",
     [j==6*C+1,r==j+6,C*z.Abs(r-j)<z.Abs(r+j)],z.sat)
test("four-singlet constraint forbids nonzero neutron charge",
     [4*(3*r-3*j)==0],z.unsat)
