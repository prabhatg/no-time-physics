from z3 import Reals, SolverFor,unsat
from fractions import Fraction as F
def reject(name,*args):
    s=SolverFor('QF_NRA');s.add(*args)
    assert s.check()==unsat
    print(name,'unsat')
r,a,c,h,w,p,q,s,t=Reals('r a c h w p q s t')
reject('limiting complement',r==F(1,10**7),c>=F(1,100),c-2*7000*r<=F(8,1000))
reject('weak sphere homotopy',r==F(1,10**7),a>=0,a<=F(1,10**13),h>=r/4,
       h-2*(90*r*r+12288*a)<=r/5)
reject('visible residual budget',r>0,r<=1,
       15*(2*F(27,48)*r**3+4*F(9,8)*r*r)>90*r*r)
reject('flux lower bound',p>=0,q>=0,4*(p+q)**2>=3,2*w>=p*p+q*q,16*w<3)
reject('disjoint triplet ratio',p>=0,q>=0,p+q<=1,
       1000*(1+F(3,29)*(p+q))<=997*(1+F(3,29)*p)*(1+F(3,29)*q))
reject('winner intervention',p>=6,p<=29,(5*p-2*(p+3))<=0)
reject('detector sector',p>=0,p<=32,q>=0,q*q==p,q>=6)
print('Lipschitz cap twist',64*4*3*36//4,'color',2*2*12*4*64)
reject('selector combined risk monotone in miss',0<=a,a<=1,0<=p,p<q,q<=1,
       a+(1-a)*p>a+(1-a)*q)
reject('majority monotone',0<=p,p<q,q<=1,p*p*(3-2*p)>=q*q*(3-2*q))
reject('conditional light degradation',a>0,h>0,p>0,q>p,
       (p+a)*(q+a+h) >= (q+a)*(p+a+h))
