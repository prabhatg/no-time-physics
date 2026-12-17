from z3 import Reals, SolverFor, RealVal as q, sat, unsat
def check(name,status,*cs):
    s=SolverFor('QF_NRA')
    s.add(*cs)
    r=s.check()
    print(name,r)
    assert r==status
    if r==sat:
        model=s.model()
        assert all(bool(model.eval(c)) for c in cs)
        print('normalized_vectors',*(model.eval(value) for value in (x,y,u,v)))
x,y,u,v,e,a,b=Reals("x y u v e a b")
slow=x*x+y*y
inc=u*u+v*v
power=(x+u)**2+(y+v)**2
check("delayed_plus_half",unsat,slow<=q('.000147')**2,inc<=q('.25'),power>=q('.99'))
check("equal_cancellation",sat,x==1,y==0,inc==1,power==0)
check("unit_amplitude_zero_slow",sat,x==0,y==0,u==1,v==0,power==1)
check("fast_share_too_small",unsat,0<=e,e<=q('.04788'),a<=q('.000000016'),b<=q('20.882'),(1-e)*a+e*b>=1)
check("no_CP_no_seed",unsat,a==0,0<=b,b<=1,a*b>=1)
