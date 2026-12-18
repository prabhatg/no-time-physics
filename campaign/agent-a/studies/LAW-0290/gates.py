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
check('passive',[p>0,(1+p)*v==1,z.Or(v>=1,v<=0)])
check('signed',[a==1,b==-1,(1+a+b)*v==1,v==1],True)
check('stationary',[w>0,a<=0,v*(2*w-a)<=2*w,v>1])
check('at_limit',[w>0,a<=0,p>=0,2*w-a==2*w*(1-p),z.Or(a!=0,p!=0)])
check('mixed',[a>0,b>0,d>0,x>=0,y>=0,h>=0,a*y==b*x,12*x*h==a*a*d,y==0])
check('lighter',[a==2,b==1,d==3,x==1,h==1,a*y==b*x,12*x*h==a*a*d,16*y*b*b*b==8],True)
check('min_width',[x>0,32*x*x-193*x+8<0,x*24<=1])
check('allowed',[x==1,32*x*x-193*x+8<0,168*x*x-451*x+16<0],True)
check('boundary',[x>0,32*x*x-193*x+8==0,x<1,z.Or(28*x<=1,168*x*x-451*x+16>=0)])
check('decay',[x>=0,y>=0,y+x==2,y*y==x*x+2,x*2!=1])
check('root',[x>=z.Q(536,1000),c*(4*x-2)==x,b<=z.Q(4,15),b+c==4])
check('shell_silent',[2*w==1,x==0,w*w+x*x==0])
check('recoil',[x-y==a,b-c==-a,x+b!=y+c])
check('harmonic',[f>0,f*f*(x-y)==0,x!=y])
check('ward',[x>0,x+y==0,y==0])
check('cubic',[a>=0,b>=0,c>=0,a+b+c==1,s==a*a+b*b+c*c,z.Or(3*s<1,s>1)])
# collinear a=photon, b=matter squared-energy suppression. t=photon fraction
check('universal',[t>0,t<1,a>0,a*t*t*t>a*(1-(1-t)**3)])
check('photon_only',[t>=0,t<=1,27*t*t*(1-t)>4])
check('emission',[t*3==2,b==0,a==1,t*t*t*a>b*(1-(1-t)**3)],True)
check('equal_rate',[x>0,y>0,a*x==t*x,b*y==t*y,a!=b])
check('exchange',[t==1,a==1,b==2,x==1,y==-1,a*t+x+b*t+y==(a+b)*t,a*t+x!=a*t],True)
check('clock_rival',[x==2,y==3,u==2*x,v*2==y,u*v==x*y],True)
check('ruler_rival',[x==5,y==7,u*2==x,v==2*y,u*v==x*y],True)
check('lag_rival',[x==1,y==2,a==0,b==1,x*a+2==x*b+c,y*a+2==y*b+d],True)
check('cone_fast',[g>0,v>=0,v*v==1+g,v<=1])
check('danger',[x==-1,y==1,x*x+y*y+3*x*y<0],True)
