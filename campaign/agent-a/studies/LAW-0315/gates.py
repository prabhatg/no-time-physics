from z3 import *
from pathlib import Path
import sys
def check(name,want,*args,logic='QF_NRA'):
    s=SolverFor(logic);s.set(timeout=20000);s.add(*args)
    f=Path('smt',name+'.smt2')
    if '--write' in sys.argv:f.write_text(s.to_smt2())
    # SMT parser expands let binders. Names of printer-generated temporaries are immaterial.
    old=parse_smt2_string(f.read_text())
    new=parse_smt2_string(s.to_smt2())
    assert len(old)==len(new) and all(eq(x,y) for x,y in zip(old,new)),name
    out=s.check()
    print(name,out)
    assert out==want
    if out==sat:
        m=s.model()
        assert all(is_true(m.eval(a,model_completion=True)) for a in [*args,*old])
        if '--write' in sys.argv:Path('smt',name+'.model').write_text(m.sexpr()+'\n')
# Regression for #666
assert eq(parse_smt2_string('(assert (let ((?x243 true)) ?x243))')[0],
          parse_smt2_string('(assert (let ((?x20015 true)) ?x20015))')[0])
a,b,c,d,k,p,q,r,s,t,u,v,w,x,y,z=Reals('a b c d k p q r s t u v w x y z')
check('zeroPhase',unsat,x==y,(x-y)*(x+y)!=0)
check('nonzeroGradient',sat,x==y,y==1,k==1,x*k!=0)
check('unitaryTrace',unsat,a*a+b*b==1,(a*a+b*b)*x!=x)
check('gramScalar',unsat,1+a*a+b*b<1)
check('gaugePhase',unsat,a*a+b*b==1,(a*x-b*y)**2+(b*x+a*y)**2!=x*x+y*y)
check('twoByTwo',unsat,(1+a*a+c*c)*(1+b*b+d*d)-(a*b+c*d)**2!=1+a*a+b*b+c*c+d*d+(a*d-b*c)**2)
check('gramBound',unsat,1+a*a+b*b+c*c+d*d+(a*d-b*c)**2<1)
check('ward',unsat,x+y+z==0,x*w+y*w+z*w!=0)
check('harmonic',sat,a==1,u==1,v-u==-v+u+a*v,v!=u)
check('closedPole',unsat,a==2,u==1,v-u==-v+u+a*v)
check('noiseless',unsat,x*y>=z*z+1,Or(x==0,y==0))
check('minimum',sat,x*y==z*z+1,x==1,y==1,z==0)
check('varianceBudget',unsat,t>0,x>=0,y>=0,4*x*y>=t*t,x+y<t)
check('sameInput',sat,x==1,y==1,z==0,u==1,w==2,v==1,x*y-z*z==u*w-v*v, x+y+2*z!=u+w+2*v)
check('stateRival',unsat,x>=0,x<2,x>0,(1-x)**2+1==2)
check('star',unsat,b==Q(1,4),k==8,q==8,d>=0,w>=0,k*q<=16*w*(b-d)*(k+q),w<1)
check('spinLoss',unsat,a<Q(1,2),-(1-a)/2>=-Q(1,4))
check('conditional',unsat,2*p==1+x,2*q==1-x,p*(-s-c)+q*(-s+c)!=-s-x*c)
check('darkPhase',sat,a*a+b*b==1,c*c+d*d==1,a==1,c==0,d==1)
check('survival',unsat,x>=0,y*(1+x)==1,Or(y<=0,y>1))
check('meanPair',unsat,x>0,y>x,y*(1+x)<=x*(1+y))
check('chargeRival',sat,x==1,y==2,p==1,q==1,p*q==1,x!=y)
check('centerOctet',unsat,a*a+b*b==1,9*(a*a+b*b)-1!=8)
check('route',sat,x==1,y==-Q(1,2),x!=y)
check('massWrong',unsat,y>x,x>=0,1+3*y**4<=1+3*x**4)
check('overlap',unsat,c==a+b-2*k,2*k!=a+b-c)
check('loss',sat,x==1,y==2,x*x==y*y/4)
check('metric',sat,t==1,u==2,r==4,s==1,t*t*r==u*u*s)
check('corner',unsat,a*b-a*d-c*b+c*d!=(a-c)*(b-d))
check('boost',unsat,b>0,p==b*x,b*q==y,p*q!=x*y)
# Exact polynomial determinant for all upper triangular matrices of size 2..5.
from itertools import permutations
for n in range(2,6):
    terms=[]
    for perm in permutations(range(n)):
        sign=(-1)**sum(i>j for idx,i in enumerate(perm) for j in perm[idx+1:])
        terms.append(sign*Product([1 if i==j else (0 if i>j else Real(f'h{i}_{j}')) for i,j in enumerate(perm)]))
    check('triangular'+str(n),unsat,Sum(terms)!=1)
# 2d real orthogonal gauge rotation.
check('rotate',unsat,(3*x-4*y)**2+(4*x+3*y)**2!=25*(x*x+y*y))
check('lift',unsat,k>0,u==1-k,u*u+k*k+2*u*k!=1)
