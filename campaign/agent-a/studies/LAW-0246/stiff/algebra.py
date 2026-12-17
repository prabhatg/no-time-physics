import z3 as z
print("Z3",z.get_version_string())
def check(name,goal,*q):
    s=z.SolverFor('QF_NRA')
    s.add(*q)
    result=s.check()
    print(name,result)
    assert result==goal
    if goal==z.sat:
        vals=s.model()
        print('witness',*(str(i)+'='+str(vals[i]) for i in sorted(vals,key=str)))
        assert all(z.is_true(vals.eval(j)) for j in q)

K,R,x,g=z.Reals('K R x gamma')
domain=[K>0,R>0,x>=1,x<=z.Q(1003,1000),R*x==K]
check('short_equality_dominance',z.unsat,*domain,K>=9*R)
check('short_equality_mixture',z.sat,*domain,x==z.Q(401,400),R==1)
check('compensated_transfer',z.unsat,K>=0,R>=0,g>=0,-(6+g)*K+g*K-4*R != -6*K-4*R)
check('heat_fraction',z.unsat,K>0,R>0,K==R,2*K!=R+K)
