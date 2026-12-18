"""SMT-LIB replay. SAT witnesses rechecked against input predicates."""
import sys
from pathlib import Path
import z3 as z

def check(label,assumptions,sat=False):
    S=z.SolverFor("QF_NRA")
    S.add(*assumptions)
    path=Path('smt',label+'.smt2')
    if '--write' in sys.argv:path.write_text(S.to_smt2())
    else:assert path.read_text()==S.to_smt2()
    ans=S.check()
    assert ans==(z.sat if sat else z.unsat)
    if sat:
        m=S.model()
        assert all(z.is_true(m.eval(c,model_completion=True)) for c in assumptions)
        print(label,'witness',*(str(k)+'='+str(m[k]) for k in sorted(m,key=str)))
    print(label,ans)
a,b,c,d,e,k,p,q,s,t,u,x,y=z.Reals("a b c d e k p q s t u x y")
Q=z.Q
check('width',[k>0,b>=0,t>=0,p>=0,p*p==(k-t)**2+s*s,
    z.Xor(k<=p-b,2*k*(b+t)<=s*s+t*t-b*b)])
check('sharp',[k>0,b==Q(4,5),t==0,s*s==Q(176,25),
    2*k*(b+t)==s*s+t*t-b*b,k!=4])
check('spectator',[a>0,b>0,k>=0,q>=0,t*b==k*q,2*k*t*q<=a+b*t*t,k*k*q*q>a*b])
check('slope',[a*(1-b)==1-s,s>=0,b<=0,a>1])
check('rigid',[a*(1-b)==1-s,s>=0,b<=0,a==1,z.Or(b<0,s>0)])
check('darkCross',[k==3,p>0,p*p==1+(k/2)**2,2*(p-Q(3,4))<k,2*p>k],True)
check('rate',[k>0,a>0,d>0,s>0,4*s*s==(a-d)**2+k*k,z.Xor(2*s>a+d,k*k>4*a*d)])
check('zeroOverlap',[a>0,b>0,x>0,y>0,a*a==x*x,b*b==y*y,a*b-x*y==0],True)
check('bright',[a>0,b>0,x>0,y>0,s>0,a*a==x*x+s*s,b*b==y*y,a*b+s*s-x*y<=0])
check('strict',[x>0,y>0,x*e<(x+y)*p,y*e<=(x+y)*q,e>=p+q])
check('linear',[x>0,y>0,p==x,q==y,e==x+y,e==p+q],True)
check('cherenkov',[a>=0,b>=0,c>0,a<=b+c,p>b,q*q-p*p==a*a-b*b,q>=p+c])
check('rational',[s>=0,u>0,z.Or(2*u*u+s*u+s*s<=0,2*u*u+s*u+s*s>2*(u+s)**2)])
check('shared',[u>0,a>0,u*(a*(1-3*u)-a)>=0])
check('positiveSign',[u==Q(1,4),a==-1,3*16*u*(a*(1-3*u)-a)>1],True)
check('mismatch',[a>0,u>0,12*a*u*(a*(1-3*u)-b)>(a-b)**2])
check('finite',[u>0,u<=Q(1,4),a==1,b==Q(9,10),1200*u*(a*(1-3*u)-b)>1])
check('unequal',[a==1,b==Q(9,10),u==Q(1,60),1200*u*(a*(1-3*u)-b)==1],True)
check('shell',[s>0,a*3==-5*s,b*3==-11*s,a<=b])
check('regulator',[s>0,a*3==-5*s,b*3==-11*t,t>0,a==b],True)
check('reservoir',
      [a>0,q==a*x-y,2*a*(q*x+c-a*x*x/2)-q*q!=2*a*c-y*y])
check('clock',[p>0,t>0,b==2*p,a*2==t,a*b==p*t],True)
check('length',[p>0,x>0,k==p/2,q==2*x,p*x==k*q],True)
