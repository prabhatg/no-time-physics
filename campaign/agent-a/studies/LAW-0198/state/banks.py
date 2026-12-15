import sympy as sp
import z3
# Normalize first probe to angle zero. x+iy = exp(-2i θ) of the second.
a,b,x,y=z3.Reals('a b x y')
for doubled in (False,True):
    s=z3.SolverFor('QF_NRA')
    s.add(a>0,b>0,x*x+y*y==1,a+b*x==0,b*y==0)
    if doubled:s.add(a+b*(x*x-y*y)==0,2*b*x*y==0)
    q=s.check()
    assert q==(z3.unsat if doubled else z3.sat)
    print('two banks, include Wick',doubled,q)
root=(-1+sp.I*sp.sqrt(3))/2
for k in (1,2,3):
    h=sp.Matrix([sp.expand(root**(j*k)) for j in range(3)])
    G=(h*h.H).applyfunc(sp.expand)
    assert G[0,0]==1 and (G*G).applyfunc(sp.expand)==3*G
    ok=(G*G.conjugate()).applyfunc(sp.expand)==sp.zeros(3)
    assert ok==(k in (1,2))
    print('three banks, order',k,'orthogonal',ok)
