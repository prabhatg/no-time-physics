"""Only the finite and algebraic claims in the report. No experimental certification."""
from z3 import Abs, Reals, RealVal as R, Solver, Or, unsat
def check(tag,*bad):
    s=Solver()
    s.add(*bad)
    r=s.check()
    print(tag,r)
    assert r==unsat
T,B,F,X,A,D=Reals('T B F X A D')
pair=[54*T+18*B-17*X==12*(F+D),18*T+54*B-5*X==12*F,41*X==6*A]
check('common UV identity and branch',*pair,D==0,Or(3*(T-B)!=X,492*B!=82*F-A))
check('split escape',*pair,3*(T-B)!=X+D)
check('opposite Yukawa sign',*pair,D==0,A>0,F<=0,B>=0)
# Weak hypercharge ceiling on its inverse square, conservative inequalities.
# At printed EH point G=3.29, lambda=-4.51. L=ln(K/173) in (36,41).
p,L,I=Reals('pi L inv')
# X=(96 pi^2/41) (5 G (1-4 Lambda) / (18 pi(1-2 Lambda)^2)).
k=R(96)*5*R('3.29')*R('19.04')/(41*18*R('10.02')**2)
check('printed EH gY173 cannot be <=.47',p>3.14,p<3.15,L>36,L<41,
      I*(48*k*p*p)==48*p+41*k*L,I*R('.47')**2>=1)
# Physical mass and clock transformations
u,a,b,v,w,j=Reals('u a b v w j')
check('clock rescale',a>0,b>0,u>0,(a*u)/(b*u)!=a/b)
check('ruler rescale',u>0,a>0,b>0,(1/(a*u))/(1/(b*u))!=b/a)
check('crossover cannot be stationary',a>0,v>0,w>0,L>0,
      w==v+a*L,w<=v)
check('conditional likelihood same under relabel',u>=0,a>=0,b>=0,v>=0,w>=0,j>=0,
      a==v,b==w,u==j,u*a+(1-u)*b!=j*v+(1-j)*w)
# Uncertainty broadening by an independent log discrepancy is additive.
check('independent variance budget',a>0,b>0,v==a*a+b*b,v<=a*a)
check('sharp PT sign, a is alpha, v=e^(2Lambda), w=e^(2 alpha Lambda)',a>=0,v>0,w>0,
      -2*(3*v+2*a*w)>0)
check('signed gates',R('.22509733')>R('.05'),Or(R('.22509733')<R('.05'),
      R('.81615475')>=R('.90'),R('.95102717')>10,R('.95102717')<.1,
      R('2.08120398')>10,R('2.08120398')<.1))
# Each signed bin difference w*(q-p) is bounded by its positive part.
check('TV test summand',w>=0,w<=1,w*(b-a)>(b-a+Abs(b-a))/2)
check('TV size bound',v<=R('.05'),j-v<=u,u<R('.07823'),j>=R('.12823'))
check('unimodal mixture histogram allowance',v<=R('.065836'),a<=R('.248'),
      b<=R('.000001'),u<=v+2*a*R('.025')+b,u>=R('.07824'))
