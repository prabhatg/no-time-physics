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

a,b,c,d,e,f,g,h,x,y,w,p,t,u,v,r,s=z.Reals('a b c d e f g h x y w p t u v r s')
check('diagonal',[x!=y,x*a==a*y,a!=0])
check('shared',[x==1,y==1,x*a==a*y,a==2],True)
check('opposite',[a>0,(a+b)**2+(a-b)**2<2*a*a])
check('cancel_one',[a==1,a+b==0],True)
check('time_vertex',[a==1,a+c+b==0,a+c-b==0],True)
check('speed',[b>0,s>=0,b*b+v>=s+g,v<g,s>=b*b])
check('triangle',[a>=0,b>0,c>a+b,c*c==a*a+b*b+2*d,d*d<=a*a*b*b])
check('support',[u>=0,u<=1,f>=0,x>=u*a+c,y>=u*b+d,p<=a+b+f,(1-u)*p<c+d,p>=x+y+f])
check('higher_pairs',[c+d>0,x>=0,x+c+d<=0])
check('mass',[x>=0,x<8,y>0,y*y==1+x,y>=3])
check('sharing',[a>0,b>0,(a+b)*x==b*p,t!=x,a*t*t+b*(p-t)**2<=a*x*x+b*(p-x)**2])
check("chord",[s>=0,s<=1,d>=0,d<1,(1-d)>(1-d+d*s)*(1-d*s)])
check('sat',[a>0,b>0,a<=1,b<=1,2*a*b==a+b,z.Or(a<1,b<1)])
check('origin',[e==z.Q(4,3),f==z.Q(2,3),c*3==-1,e+c==1,f-c==1],True)
check('recoil',[g>0,b>0,g*a==1,g*b==1,a!=b])
check('strain',[g==1,x==z.Q(3,4),y==z.Q(9,10),g*x==g*y])
check('strain_rival',[g==1+z.Q(1,9)+3*x,g==1],True)
check('preferred',[a==z.Q(3,4),b==z.Q(9,10),g*a==1,g*b==1])
check('refresh',[a==2,b==3,c==2*a,2*d==b,c*d==a*b],True)
check('label',[x==2,y==3,2*a==x,b==2*y,a*b==x*y],True)
# Cross-study closure and rival witnesses.
check('closure',[3*a/4>=1-x,9*b/10>=1-x,(a+b)/2<=1+x,10*x<1])
check('sharp',[10*x==1,3*a/4==1-x,9*b/10==1-x,(a+b)/2==1+x],True)
check('common',[3*a/4>=1-x,a<=1+x,7*x<1])
check('common_sharp',[7*x==1,3*a/4==1-x,a==1+x,9*a/10<=1+x,9*a/10>=1-x],True)
check('offset',[3*a/4==1,9*b/10==1,(a+b)/2+d==1,9*d==-2],True)
check('paired_grid',[a==6,b==11,11*a==6*b,15*a*a+18*(b-a)**2!=990])
