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
check('positive',unsat,z>0,x>=0,x<=1,r>=0,(1+z*x)*r>=1,(1+z)*r<1)
check('unique',unsat,z>0,x>=0,x<=y,y<=1,(1+z*x)*r>=1,(1+z)*r==1,Or(x!=1,y!=1))
check('noGap',sat,z==1,x==1,y>1,(1+z*x)*r==1)
check('contactOnly',sat,z==0,x<Q(1,2),x>=0,r==1,(1+z*x)*r==1)
check('drift',unsat,1-x>=2*d,1-x>=-2*d,x==1,d!=0)
check('edgeMix',unsat,a>=0,d>=0,a*d>=b*b,a==0,b!=0)
check('rigidityBudget',unsat,z==1,x>=0,x<=1,r>=0,r<=Q(51,100),(1+x)*r>=1,51*x<49)
check('rival',sat,a==Q(1,2),b==Q(1,2),a+b==1,a/2+b/5<Q(1,2))
check('euclidean',unsat,0<=b,b<=c,1==(1+b)*r,Or((1+c)*r<1,(1+c)*r>1+c-b))
check('slow',sat,x==Q(1,4),y==1,1-x>0,x*y>0)
check('quartic',sat,x==1,y==1,x*y>0,x+x**3>1)
check('speed',unsat,x>0,t>=0,t*x==1,p==x,q==t,p*q!=1)
check('sumRule',unsat,0<=a,a<Q(1,9),5*(1-a)<=4*(1+a))
check('sharp',sat,a==Q(1,9),5*(1-a)==4*(1+a))
check('fourSigma',unsat,a<Q(9,25),17*(1-a)<=8*(1+a))
check('pole',unsat,z>=0,a>0,4*z*(z+4)==a*a,Or(z<=0,16*z>=a*a))
check('finite',unsat,u>=0,u<=Q(1,2),v>=0,v==w+u*v,v>2*w)
check('contraction',unsat,a>0,4*s==a,t>0,t*t==1+s*s,8*s*t*u==a,u>=Q(1,2))
check('growth',sat,a==1,4*z*(z+4)==a*a,z>0,s==Q(1,10),4*s*s<z)
check('clockLoss',sat,u==1,v==2,a==1,b==Q(1,4),u*u*a==v*v*b,u!=v)
check('overlapLoss',unsat,x>=0,2*x*x==Q(9,16),1-x<=Q(1,4))
check('neutral',unsat,r==x+y,s==x-y,x==0,r+s!=0)
check('axial',unsat,a>0,b==a*a,c==a*x,b*x!=a*c)
check('noPlateau',unsat,x>0,y>0,p==x*y,q==2*x*y,p==q)
# Invariant triangle and a nontrivial conditional-projection residual.
check('resolvent',unsat,x>0,a==1-2*x+x*x,b==1-2*x+x*x/2,a==b)
check('anti',sat,x==Q(1,2),a==1-2*x,b==a+x*x/2,a!=b)
i,j,m=Ints('i j m')
check('centerJoin',unsat,(i-j+j-m)%3!=(i-m)%3,logic='QF_LIA')
check('blind',unsat,(i-i)%3!=0,logic='QF_LIA')
for n in range(2,8):
    P=[Int('p'+str(t)) for t in range(n)]
    Q=[Int('q'+str(t)) for t in range(n)]
    perm=[Distinct(*L) for L in [P,Q]]+[And(v>=0,v<n) for v in P+Q]
    chain=And(*[(P[i]<P[j])==(Q[i]<Q[j]) for i in range(n) for j in range(i)])
    check('rank'+str(n),unsat,*perm,chain,Or(*[a!=b for a,b in zip(P,Q)]),logic='QF_LIA')
    check('cross'+str(n),sat,*perm,Not(chain),logic='QF_LIA')
