from z3 import Reals, RealVal, Solver, sat, unsat
from z3 import Abs as abs
def run(label, expected, *args):
    s=Solver()
    s.set(timeout=10000)
    s.add(*args)
    result=s.check()
    print(label,result)
    assert result==expected
    if result==sat:
        m=s.model()
        print("  witness",*(str(x)+"="+str(m[x]) for x in sorted(m,key=str)))
x,y,u,v,c,h,a,b,d=Reals('W0 J p0 p1 C extra a b d')
P=38501200000000000000
cap=9607170000000000000
eq=2*(x-y)+u+v==-c+h
minimal=[eq,h==0,abs(x+2993)<=16,abs(y)<=RealVal('.00000321'),abs(u)<=19818]
cold=abs(v)<P
run('inherited',unsat,*minimal,c>=308150000000000000000,cold)
run('how_much_origin_adjustment',unsat,*minimal[:-1],c>=308150000000000000000,cold,abs(u)<269640000000000000000)
run('minimal_replacement',sat,*minimal,c==5760869217500000000,abs(v)<cap,x==-2993,y==0,u==2993)
run('independent_origin_term',sat,*minimal[:-1],c==308152608000000000000,cold,u+a==2993)
run('higher_local_term',sat,eq,*minimal[2:],x==-2993,u==2993,c==308152608000000000000,h==c,v==2993,y==0)
run('quadratic_repair',unsat,2*(a-(a+b+d))+b+b+2*d!=0)
run('strict_running',unsat,*minimal,c>=12651300000000000000,abs(v)<=cap)
run('scale_free',unsat,x==0,a>0,b>0,d>0,a*b==-4*d*x)
run('soft_common_positive',unsat,a>0,b>=0,(a+b)**2+b**2==b**2*2)
run('burst_shortfall',unsat,a>=0,b>=0,a+b<=RealVal('.001074'),a+b>=RealVal('.95'))
run('clock_frame',unsat,a>0,b>0,d>0,b*(a*d)!=(a*b)*d)
run('clock_alias',sat,a>0,b>0,d>0,v>0,a*b==v*d,a==2*v,a*b==11)
run('ruler_frame',unsat,a>0,x>0,v>0,(a*x)*v!=x*(a*v))
run('length_alias_at_fixed_time',sat,a>0,b>0,u>0,v>0,a*v==b*u,a*v==13,u==3*v,x==y,x==1)
run('independent_clock_breaks_alias',unsat,a>0,b>0,v>0,a*v==b*v,a!=b)
