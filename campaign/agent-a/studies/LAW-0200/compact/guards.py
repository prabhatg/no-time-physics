from z3 import Reals, RealVal as Q, SolverFor, sat, unsat

def check(label,*bad,target=unsat):
    s=SolverFor('QF_NRA')
    s.set(timeout=4000)
    s.add(*bad)
    v=s.check()
    print(label,v)
    assert v==target

a,b,c,d,e,q,z=Reals('a b c d e q z')
check('local lemma',q>=1,4*q*a<=b,b<=c+q*d,2*q*d<=b,2*q*a>c)
check('remaining measure',q>=1,a>0,2*q*b<=a,a-b<=0)
check('marginal to phase',a>=0,q>=1,b>=0,4*q*b>=1,a*a<=1-b,8*q*(1-a)<1)
check('mixture',q>=1,e>=0,e<=1,8*q*(1-a)>=1,b<=e*a+(1-e),8*q*(1-b)<e)
check('cosine projection',a>=0,a<=1,2*a*a>1+a)
check('mean to rms',a>=0,b>=0,b<=1,2*a*a<=1+b,4*(1-a)<1-b)
check('normalized transfer',a>=0,b>=0,a<=1,b*b<=2,Q(151)/100*(a+b)>=4)
check('trace budget',2*Q(5)/27*2*256>=190)
check('scale budget',2*Q(5)/27*4*6*4*Q(17)/12>=100)
check('ray energy',d==Q(151)/100,c==Q(209)/1296,z==Q(3443)/15116544,
      z*d*d*108**2<=(d-c)**2)
check('majority induction',a>=0,(2*a+1)**2*(a+2)>(2*a+2)**2*(a+1))
check('coherent cost',a>=0,b>=0,c>=0,d>=0,e>=0,a<=e*c*c,b<=e*d*d,
      z*z<=a*b,a+b+2*z>e*(c+d)**2)
