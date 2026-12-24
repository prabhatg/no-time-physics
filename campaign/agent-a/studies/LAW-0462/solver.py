"""Exact real arithmetic. The TT and speed cuts are conditional, not a data likelihood."""
from z3 import Reals, RealVal, Solver, sat, unsat
x,y,r,q,u,v,t,a,b,m,g,w,c,z=Reals('x y r q u v t a b m g w c z')
counts={'sat':0,'unsat':0}
def check(name,conds,expect=unsat,show=()):
    S=Solver()
    S.set(timeout=15000)
    S.add(*conds)
    result=S.check()
    assert result==expect,(name,result)
    counts[str(result)]+=1
    print(name,result,*(str(i)+'='+str(S.model().eval(i)) for i in show))
# Sorted lower and upper branches. c=1. v and u are squared speeds here.
D=(v*q-y)*(u*q-y)-y
h=[q>0,u>0,v>0,u<=1,v<=1]
check('negative_frequency_squared',h+[D==0,y<=0])
check('lower_below_both',h+[D==0,y>0,y<v*q,y>=u*q])
check('upper_above_both',h+[D==0,y>0,y>v*q,y<=u*q])
check('positive_gap', [y*(y-1)==0,y>0,y!=1])
check('zero_gap_healthy',[b>0,c>0,b==c*y,y==0])
eps=RealVal('0.000000000000003')
def speed(s):
    return [x>0,x+s>=0,4*x*(x+s)>=(1-eps)**2*(2*x+s)**2]
for s in [1,-1]:
    check('slow_'+str(s),speed(s)+[x<=6454971])
    check('fast_'+str(s),speed(s)+[x==6454974],sat,[x])
    # Helicity 2 multiplicities for a single vector and a scalar both vanish.
    check('TT_required_'+str(s),speed(s)+[t==0+0,t>=2])
check('tensor_added',[t==2,x==7000000]+speed(1),sat,[t,x])
check('lower_weight', [a>0,b>0,m>=a,m>=b,
    w*a*(a*(1+b)+b*(1+a))==(1+a)**2*(1+b),2*m*m*w<(1+m)**2])
check('sub_GR_floor',[m>0,(1+m)**9<144*m**4])
check('static_twin',[r*r==1,r!=1,r!=-1])
check('dark_outgoing',[r*r==1,(1+r)**2==0],sat,[r])
check('dilation_dark',[r==1,(1+r)**2==0])
check('uniform_force',[(b-a)+(c-b)+(g-c)+(a-g)!=0])
check('newton_fixed',[b>0,g>0,g*g==b,g==2],sat,[g,b])
check('scale_pair',[a>0,b>0,a!=b,v>0,u>0,a*u==b*v,a==1,b==2,v==1],sat,[a,b,u,v])
check('phase_not_translation',[z*z==2,z==3*z])
check('energy_derivative',[x*x+y*y>0,x*x+x*y+2*y*y<=0])
print('exclusions',counts['unsat'],'witnesses',counts['sat'])
