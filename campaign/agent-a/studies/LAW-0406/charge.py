"""A direction check, not a data fit. Python 3.12, numpy and sympy."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from runpy import run_path
from hashlib import sha256
import sympy as s

file = Path(__file__).with_name('quartet.py')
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
# General compact generator, independent of the pilot parameterization.
R,D = s.symbols('R D',integer=True)
W = s.Matrix([R,-R-3*D,-R+3*D,-3*R,3*R+3*D,3*R-3*D,3*D])
assert W == D*Y+(R-D)*B and M*W == s.zeros(M.rows,1)
print("charges, electron units for positive r+d")
em = [s.Rational(1,2)+R/(6*D), -s.Rational(1,2)+R/(6*D),
      -s.Rational(1,2)-R/(2*D),s.Rational(1,2)-R/(2*D),s.Integer(1)]
delta = (R-D)/(R+D)
up,dn,el,nu,Wplus = [s.cancel(-v/em[2]) for v in em]
pr,nr = 2*up+dn,up+2*dn
for v in (pr-1,el+1,nr-delta,nu+delta,up-dn-Wplus,pr+el-nu-nr,Wplus+delta-1):
    assert s.cancel(v)==0
print("p n e nu W+", *[s.factor(v) for v in (pr,nr,el,nu,Wplus)])
# Primitive small-gap examples with opposite signs.
t=s.symbols('t',integer=True,nonnegative=True)
for r0,d0 in [(6*t+7,6*t+1),(6*t+7,6*t+5),(6*t+1,6*t+3)]:
    w=W.subs({R:r0,D:d0})
    assert all(s.expand((v-u)/6).is_integer for v,u in zip(w,Y))
    assert all(s.expand(((5*bi-2*wi)/3-(5*bi-2*yi)/3)/4).is_integer
               for bi,wi,yi in zip(B,w,Y))
    print("r,d, N^c weight, ratio",r0,d0,w[5],s.factor(delta.subs({R:r0,D:d0})))
print("exact quartet checks and local anomaly identities passed")

# Independent bounded check of the central kernel. Coordinates in turns.
# SU(2)_R central forces theta/2pi=k/(6d). Color, weak elements must be central.
# 12d units represent *all* phases, including the order-four element.
from math import gcd
from itertools import product
cases=total=0
for d in range(1,42,2):
    for r in range(-59,62,6):
        if gcd(r,d)!=1: continue
        cases+=1
        out=set()
        for k in range(6*d):
            for eps,m in product(range(2),range(4)):
                # In the covering group the target is z^m times (-I)^eps.
                if (6*d*k-6*d*(m+eps))%(12*d):continue
                if (-6*r*k-3*d*m-6*d*eps)%(12*d):continue
                for color in range(3):
                    if (2*r*k+4*d*color-3*d*m-6*d*eps)%(12*d)==0:
                        out.add((k,color,eps,m))
        assert out=={(d*i,i%3,i%2,0) for i in range(6)}
        total+=len(out)
print('primitive center tests, kernel elements, extra intersections',cases,total,0)

# Exact integer representatives of LAW-0297, not just residues.
XF=[1,1,-3,-3,1,5]
mult=[6,3,3,2,1,1]
assert all((5*bi-2*yi)==3*xi for bi,yi,xi in zip(B,Y,XF+[-2]))
def tr(val):return s.expand(sum(a*b for a,b in zip(mult,val)))
x1=tr(XF)
x3=tr([x**3 for x in XF])
xww=tr([x*v**2 for x,v in zip(XF,W)])
xxw=tr([x*x*v for x,v in zip(XF,W)])
assert [x1,x3,xww,xxw]==[0]*4
assert 2*XF[0]+XF[1]+XF[2]==3*XF[0]+XF[3]==0
assert 3*tr([v**2 for v in W])==216*D**2+144*R**2
print("one family exact TrX, TrX^3, Xww, XXw",x1,x3,xww,xxw)
print("uniform lifts Xww three families",3*tr([v**2 for v in W]))
# After-Higgs lift, equivalent up to gauge on invariants.
assert tr([bi*v**2 for bi,v in zip(B,W)])==tr([bi**2*v for bi,v in zip(B,W)])==0
print("bww, bbw vanish, all discrete fermion residues 1",all(x%4==1 for x in XF))
# color triality, weak parity; 2t+3s+w modulo 6.
for t0,p0,yi in zip([1,-1,-1,0,0,0,0],[1,0,0,1,0,0,1],Y):
    assert (2*t0+3*p0+yi)%6==0
print("electric lattice residues and primitive magnetic endpoint pairing passed")
