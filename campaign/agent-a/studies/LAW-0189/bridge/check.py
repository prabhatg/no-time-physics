from z3 import *
k,d,h,m,s,e,a,t,r,v=Reals('k d h m s e a t r v')
def test(label,expr):
    z=Solver()
    z.add(expr)
    assert z.check()==unsat
    print(label,'unsat')
test("causal slab",And(t>=r,r>=0,v>=-r,v<=r,t-v<0))
test("contractive bound",And(m>=0,m<=1,s>=0,s<=k*d*d,4*h*h<=m*s,k*d*d<4*h*h))
test("witness",And(a>=0,m>=0,s>=0,s<=k*d*d,4*h*h<=m*s,a*k*d*d<4*h*h,a>=m))
test("power",And(e>0,8*e<1,-1+2-8*e<=0))
test("Gram overlap",And(a==3.0/4,2*a*a<=1))
