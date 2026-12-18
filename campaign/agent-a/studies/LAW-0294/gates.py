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
x,y,a,b,c,d,f,g,k,l,m,p,q,r,s,t,u,v=z.Reals("x y a b c d f g k l m p q r s t u v")
Q=z.Q
check('front',[g>0,g<1,x>0,x*x==1+g,x<=1])
check('signal',[m>0,g>0,g<1,s>0,r>0,r*r==m*m+g*g*s*s,
    z.Or(m+s-r<=s*(1-g),m+s-r>=s)])
check('susy',[x>0,y>=x,y*y<x*x])
check('subadd',[x>0,y>0,x*r<(x+y)*a,y*r<=(x+y)*b,r>=a+b])
check('flipped',[p==Q(17,13),q==-Q(7,13),v==p+q-1,x>0,x*x==(p-1)*(1-q),
                v*v+2*x*x==1,v-x*x<0],True)
check('positive',[p==Q(17,13),q==Q(7,13),v==p+q-1,x>0,x*x==(p-1)*(1-q),
                 v*v+2*x*x==1,v-x*x>0],True)
P=5*t**8-20*t**7-8*t**5-74*t**4-8*t**3-20*t+5
check('speedzero',[t>Q(23357,100000),t<Q(23358,100000),P==0],True)
check('speedno',[t>0,t<Q(1,2),8*t**8-13*t**6+6*t**4-7*t*t-2>=0])
check('quartic1',[t>0,t<Q(1,2),19*t**8-24*t**4+24*t**2+13<=0])
check('quartic2',[t>0,t<Q(1,2),13*t**8-6*t**7+42*t**6+18*t**5-102*t**4+18*t**3+42*t**2-6*t+13<=0])
check('spectators',[2*g*g*x+(1-p*q)*y>0,2*x==(p*q-1)*v,y==v*g*g])
check('flow',[x>0,y*(1+x)**3==1,z.Or(y>=1,y<=0)])
check('slip',[m>0,g>0,k>0,c>0,u>0,3*(m+c*k)*(v-u)==g*g*k*u,v<=u])
check('divergence',[g==Q(120,169),c==1+g,c>1,g*g/(3*c)<g*g/3],True)
check('tidal',[g>0,g<1,2*l==-g,(g+2*l)**2==0],True)
check('permutation',[x==y,p==q,x-y!=p-q])
check('wilson',[u>0,4*u<=1,64*u*(Q(1,4)-u)>1])
check('share',[x>0,x<Q(1,2),8*x*(1-x)==1],True)
check('angular',[a>=0,b>=0,c>=0,a+b+c==1,3*(a*a+b*b+c*c)<1])
check('clock',[x>0,y>0,t==2*x,m*2==y,t*m==x*y],True)
check('length',[x>0,y>0,t==2*y,m*2==x,t*m==x*y],True)
