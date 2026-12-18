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

a,b,c,d,e,x,y,r,s,t=z.Reals('a b c d e x y r s t')
Q=z.Q
check('harmonic',[a>0,b>0,2*a*b==a+b,a!=1,b!=1],True)
check('both_slow',[a>0,b>0,a<=1,b<=1,a+b==2*a*b,a!=1])
check('joint',[a>0,b>0,2*a*b==Q(9,11)*(a+b),r>Q(9,10),r<Q(11,10),
               a*r>Q(9,10),b*r>Q(9,10)])
check('slopes',[a==1-Q(4,16),b==1-Q(4,40),6*a!=5*b])
check('unshifted',[a==1-Q(12,88),a!=Q(19,22)])
check('strain',[r==Q(10063,7128)-Q(783,440)*x,r==1,x>0,3*x<Q(2,1)],True)
check('static_ne_dynamic',[r==1,c==Q(1873,2673),r!=c],True)
check('zero_virial',[2*t+s==0,t+s==-b,b>0,a!=1],True)
check('face',[c<0,d<0,a>0,b>0,c*b*b+d*a*a>=0])
check('closure',[x>0,y>0,d>0,r*d==y*b-x*a,a>=1-e,b<=1+e,r>=1-e,
                 e*(x+y+d)<d-y+x])
check('common',[r==Q(1873,2673)*a,r>=1-e,a<=1+e,e<Q(400,2273)])
check('balance',[r==Q(1873,2673)*a,r==1-e,a==1+e,e==Q(400,2273)],True)
check('escape',[d>0,2*d*d+3*d<1,z.Or(1-d<=0,d/3-d*d<=0)])
check('conversion',[d>0,(x+2*d)**2>=4*(1+d)**2+x*x,(x-2)*d<1])
check('breakup',[d>0,y*y==(1+d)**2+x*x,(y+2*d)**2>=9*(1+d)**2+x*x,
                  d*y<2*(1+d)**2-d*d])
check('optimal_share',[x>=0,x<=1,y==x*(1-x),12*y*(1-3*y)>1])
check('attain',[x>0,x<Q(1,2),6*x*(1-x)==1],True)
check('unstable_uv',[x>0,d>1,x>4*d*d,1+x-x*x/(d*d)<0],True)
check('positive_tail',[s>=0,d>0,(d+s)**2<=s*s])
check('subcone_group',[s>=0,d>=1,2*d*s>(d+s)**3])
check('log_cov',[a>0,b>0,c*c<a*b,a+b-2*c<=0])
check('clock_scale',[x>0,t>0,y==2*x,2*s==t,y*s==x*t,y!=x],True)
check('rod_scale',[x>0,t>0,y==2*x,2*s==t,y*s==x*t,y!=x],True)
