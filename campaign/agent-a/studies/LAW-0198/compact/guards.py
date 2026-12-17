"""Check scalar implications in the operator and flow reductions."""
from z3 import Reals,RealVal,SolverFor,unsat
A,b,s,j,k,Z,C,c,f,x,y,n,m=Reals("A b s j k Z C c f x y n m")
def test(name,*fail):
    p=SolverFor('QF_NRA')
    p.set(timeout=4000)
    p.add(*fail)
    z=p.check()
    print(name,z)
    assert z==unsat
test("dummy partner",A>=0,b>=0,b<=2*A,s<=1,s>=0,j>=0,4*j<b,k>=A-j,A+b+s-2*j-1>4*k)
test("conditional Fourier loss",x>=RealVal('.001714'),y>=0,(1+x)*y<=1,(1+y)*10000>19983)
test("interference",x>=0,y>=0,s*s<=x*y,2*s>x+y)
test("uncorrelated step bound",x>=0,x<=1,y>=0,y<=x,y*y>x*y)
test("rank one second moment",x*x+y*y<=1,
     (256*108*x+256*257*(x*x+y*y))>(256*108+256*257))
# A = static/Z, c = charged/Z, C = equal/Z. Use the exact
# moments with the one-hop bound, no independence.
test("upper conversion", A>=0, c>=0, C>=RealVal("100/151"),
     (256*100*c)**2<=A*(256*108+256*257)*(151*108)**2, c*c>320**2*C*C*A)
test("lower conversion", A>=0,C<=1,c>=0,c*(108*151)**2*151>=100**3*A,c*41000<A*C)
test("doubling cap",x>=0,y>=0,(x+y)**2>2*(x*x+y*y))
test("straight weight",n>=2,(n+1)*(n+2)>4*n*n)
test("large straight weight",n>=4,(n+1)*(n+2)>2*n*n)
test("exponential conversion", A>=0, c>=0,C>=RealVal("100/151"), x>=0,
     (256*100*c)<=A*(151*108**2)*(5+x), c>104*A*C*(5+x))
# Inductive step of weighted second moment bound for any finite
# positive measure. A,b,n are old mass, first J and second L moments.
test("marked moment induction",A>=0,n>=0,b>=0,b*b<=A*n,s>=0,j>=0,j<=k,
     (b+s*j)**2>(A+s)*(n+s*k*k))
