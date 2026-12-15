"""Two isolated branches, fixed heavy energies. Generate the integer certificate."""
from math import factorial, log, prod, sin, sqrt
from fractions import Fraction as F
import z3
from pathlib import Path
import sys
A=list(range(1,18))
D=factorial(34)
def row(j):
    p=[1]
    for k in A:
        if j==k:continue
        p=[a-k*k*b for a,b in zip([0]+p,p+[0])]
    den=prod(j*j-k*k for k in A if j!=k)
    assert D%den==0
    return [v*(D//den) for v in p]
R=[row(j) for j in A]
for r in R:
    assert sum(n*abs(c)*64**(16-n) for n,c in enumerate(r)) < 4*D*64**15
def unsat(expr):
    s=z3.Solver()
    s.add(expr)
    assert s.check()==z3.unsat
for k in range(17):
    unsat(z3.Or([z3.Sum([z3.IntVal(r[i])*j**(2*k) for j,r in zip(A,R)])!=D*int(i==k)
                for i in range(17)]))
x,d=z3.Reals('x d')
unsat(z3.And(x>=0,128*x<=1,d>=-4*x,1+17*d<=0))
unsat(z3.And(x>=0,128*x<=1,1-2*x<=0))
print("Z3 unsat 17 polynomial rows + 2 positivity margins")
print('max derivative majorant',float(max(sum(n*abs(c)*F(1,64)**(n-1)/D for n,c in enumerate(r)) for r in R)))
if len(sys.argv)>1:
    Path(sys.argv[1]).write_text("""import Std
namespace Gap
set_option maxHeartbeats 40000000
set_option maxRecDepth 8000
def den : Int := """+str(D)+"""
def rows : List (Int × List Int) := [
"""+",\n".join("  ("+str(j*j)+", "+str(r)+")" for j,r in zip(A,R))+"""
]
def major (r : List Int) : Int :=
 (r.zipIdx.map (fun (c,i) => (i:Int)*c.natAbs*64^(16-i))).sum
theorem derivative : rows.all (fun p => decide (major p.2 < 4 * den * 64^15)) = true := by decide
def response (k : Nat) : List Int :=
 rows.foldl (fun a p => a.zipWith (fun v c => v + c * p.1^k) p.2) (List.replicate 17 0)
def basis (k : Nat) := (List.range 17).map (fun i => if i=k then den else 0)
"""+''.join(f'theorem row{k} : response {k} = basis {k} := by decide\n' for k in range(17))+"""
theorem weight (d x b : Int) (h : 0 < b) (hx : 128*x ≤ b) (hd : -4*x ≤ d) :
 0 < b + 17*d ∧ 0 < b-2*x := by omega
#print axioms derivative
#print axioms row16
end Gap
""")
M=log(1.25)
print('p gap_slow gap_fast v_slow v_fast min_heavy_weight')
for p in [3,1,.1,.01,.001,.0001,.00001]:
    q=4*sin(p/2)**2
    x=F(320*q/(2*M+128*320*q))
    def w(r):return F(1,34)+sum(F(c,2*D)*(x**i-(2*x)**i) for i,c in enumerate(r))
    weights=[w(r) for r in R]
    assert sum(weights)==F(1,2) and min(weights)>0
    E=[-log(.8-float(x)*i/400) for i in (1,2)]
    print('%.7g %.9g %.9g %.9g %.9g %.9g'%(p,*(-log(.7975)-e for e in E),*(sqrt(e*e-M*M)/p for e in E),float(min(weights))))
