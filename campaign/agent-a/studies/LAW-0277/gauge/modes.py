"""All positive and negative longitudinal frequencies squared with radial dynamics."""
import sympy as s
import z3 as z
q=s.Rational
w=s.symbols('w')
A=q(1,10000)
def roots(poly):
    P=s.Poly(poly,w)
    boxes=s.intervals(P, eps=q(1,10**20))
    assert sum(n for _, n in boxes)==P.degree()
    assert all(n==1 and (lo*hi>0 or lo==hi==0) for (lo,hi),n in boxes)
    return [(lo+hi)/2 for (lo,hi),_ in boxes]

print("case k/m static_a closure_min full_frequencies_squared_in_m2 (increasing)")
for name,r,b in [('rigid',None,0),('cold',q(1,10),0),('causal',q(1,10),1),('costly',1,q(1,4))]:
    for k in [q('.001'),q('.01'),q('.02')]:
        K=k*k
        # radial block diagonal entries K-w+6, K-w+1 and unit off diagonal
        D=(K-w+6)*(K-w+1)-1
        a=1-6*(K+1)/D.subs(w,0)
        full=(A+K-w)*D-6*K*(K-w+1)
        slow=A-K/5-w
        if r:
            B=A/r
            full=full*(B+K*b-w)-A*B*D
            slow=slow*(B+K*b-w)-A*B
        p=roots(full)
        l=roots(slow)
        assert len(p)==(4 if r else 3)
        pred=name in ('cold','causal') or (name=='costly' and k>q('.01'))
        assert pred==(p[0]<0)==(l[0]<0)
        assert (p[0]<0)==(full.subs(w,0)<0)
        print(name, format(float(k),'.3f'), format(float(a),'.9f'),
              *[format(float(x),'.9g') for x in [l[0],*p]])

y,t,x,b,r=z.Reals("y t x b r")
def test(case, constraints, expected):
    S=z.SolverFor('QF_NRA')
    S.add(*constraints)
    ans=S.check()
    print(case,ans)
    assert str(ans)==expected
# B=.7, D=.25 yields y=11.2*(n0/nc)*sqrt(1+t).
test("late_marker",[t>=0,t<=z.RealVal('0.1'),y>=z.RealVal('1.4'),y<=1+2*t],"unsat")
test("causal_budget_at_marker",[0<=r,r<=z.RealVal('0.1'),b>=0,b<=1,r*b>=1],"unsat")
test("costly_low_k",[r==1,4*b==1,5*r*b>1],"sat")
