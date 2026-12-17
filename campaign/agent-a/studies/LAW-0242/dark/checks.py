import sympy as s
import z3 as z
x=s.Symbol('x',real=True)
assert s.simplify(s.diff(s.sin(s.pi*x)**5/(5*s.pi),x)-s.sin(s.pi*x)**4*s.cos(s.pi*x))==0
print('reciprocal enthalpy integral zero')
a,b,h,r,p,v,f,g,x,y=z.Reals('a b h r p v f g x y')
def check(name,*facts,expect=z.unsat):
    sol=z.SolverFor('QF_NRA')
    sol.add(*facts)
    ans=sol.check()
    print(name,ans)
    assert ans==expect
check('cannot hold changing trace',v==0,f-y-3*h*v==0,g-y-3*h*v==0,f!=g)
check('bag determined',r==a+b,3*p==a-3*b,r-3*p!=4*b)
check('reciprocal bounds',0<=f,f<=.01,(4-f)*(a-x)==1,x>=-.0000125,x<=.0000125,z.Or(a<.249,a>.251))
check('gradient bound',0<=f,f<=.01,g>=-.01,g<=.01,x>=-.0005,x<=.0005,(4-f)**2*(b-x)==g-f,z.Or(b<-.002,b>.002))
check('causality',a>=.249,a<=.251,b>=-.002,b<=.002,3*p*a*a==a-b-3*a*a,z.Or(p<=.30,p>=.37))
check('causal overshoot',3*p*a*a==a-b-3*a*a,a==.25,b==-.0001,p>z.Q(1,3),p<1,expect=z.sat)
