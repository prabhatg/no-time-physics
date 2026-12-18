"""Algebraic negation checks, with explicit successful controls."""
from pathlib import Path
import sys
import z3 as z
def ask(name,*conditions,sat=False):
    s=z.SolverFor("QF_NRA")
    s.add(*conditions)
    path=Path('smt',name+'.smt2')
    if '--write' in sys.argv:path.write_text(s.to_smt2())
    else:assert path.read_text()==s.to_smt2()
    answer=s.check()
    assert answer==(z.sat if sat else z.unsat)
    if sat:
        model=s.model()
        assert all(z.is_true(model.eval(c,model_completion=True)) for c in conditions)
        print(name,'witness',*(str(k)+'='+str(model[k]) for k in sorted(model,key=str)))
    print(name,answer)

x,y,t,a,b,R,v,z0,h,m,n=z.Reals('x y t a b R v z h m n')
ask('two',t>0,b>0,a>0,a<1,(1-a)*(x+y)==t+b,(1-a)*x*y==t*b,b*(t-x)*(y-t)!=a*t*x*y)
ask('static',v>=0,v<3,(3-v)*R==3,R<1)
ask('scalar_bad',t==12,a==z.RealVal(1)/2,b==1,b-a*t/3<0,sat=True)
ask('cutoff',t>=0,t<=12,a>=0,a<1/4,a*t>=3)
ask('healthy_improvement',t>=0,t<=12,4-t/4*(z.RealVal(1)/3+2*(t/12)/3-(t/12)**2)<z.RealVal(8)/3)
ask('break',a==z.RealVal(1)/4,b==z.RealVal(1)/12,t==12,v==a*t/4,
    h==4-a*(t/3+2*b*t*t/3-b*b*t**3),h>0,3*h*(R-1)==a*t*(1+b*t)**2,
    (3-v)*R!=3,sat=True)
ask('mass_hop',x!=y,m>0,m*x==m*y)
ask('exchange',x!=y,m*x+n*y==m*y+n*x,m!=n)
ask('charge_swap',x==0,y==1,m==1,n==1,m*x+n*y==m*y+n*x,sat=True)
ask('moving_energy',h!=0,h*v+h*b-b*h==0,v!=0)
ask('two_step',h!=0,h*h==0)
ask('filter',x+y+t==0,y==0,t==0,x!=0)
ask('analytic_stiffness',t==0,t*a==1)
ask('unseen_gain',a==1,b==2,x==1,y==z.RealVal(1)/4,a*a*x==b*b*y,x!=y,sat=True)
ask('fixed_clock',n>0,t>0,n*t!=2*n*(t/2))
ask('fixed_rod',x>0,y>0,x*y!=(3*x)*(y/3))
ask('scalar_rival',m==1,n==2,t==4,m/t+n*n/t!=m/t,sat=True)
