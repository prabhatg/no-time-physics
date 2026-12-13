"""Exact real and integer consistency checks, explicit attacks and replay."""
import z3 as z
from collections import Counter
from fractions import Fraction
import csv
Q=z.Q
x,y,u,v,r,w,d,a,b,c,e,g,t,h,j,k,m,n,s,p=z.Reals('x y u v r w d a b c e g t h j k m n s p')
sq=lambda x:x*x
statuses=[];queries=[];models={}
def ask(name,goal,*hyp,want='unsat'):
    S=z.Solver();S.set(timeout=15000)
    S.add(*hyp,goal if want=='sat' else z.Not(goal))
    queries.append('; '+name+'\n'+S.sexpr()+'(check-sat)\n(reset)\n')
    result=str(S.check());statuses.append(result)
    print(name,result,flush=True)
    assert result==want,name
    if want=='sat':
        M=S.model();models[name]=M
        print(' '.join(sorted(str(i)+'='+str(M[i]) for i in M)))
def case(name,*conditions):ask(name,z.BoolVal(True),*conditions,want='sat')

q=z.Real('q')
ask("mass_gap",28*x+2*y-(16*x+14*y)==12*(x-y))
ask("zero_gap_iff",(28*x+2*y==16*x+14*y)==(x==y))
ask("supertrace_F4",261*x+64*x+35*x==243*x+112*x+5*x)
ask("supertrace_F6",z.And(-411*x+256*x+155*x==0,-471*x+416*x+55*x==0))
ask("mass_order",x>y,x*a**4==1,y*b**4==1,a>0,b>a)
ask("sextic_shift",3*(c+6*k*a)-(d+4*k*a+2*k*b)+k*(b-5*a)==3*c-d+k*(9*a-b))
ask("open_positive",2*(c+4*k*a)>0,c>0,a>0,k>=0)
ask("both_zero",c==0,c==2*k*a,c==-4*k*a)
ask("scalar_photon",a==0,u==0,u==2*a)
ask("normal_necessary",u*h+a*a==0,(u+x*a)*a==u*(a-x*h),x>0)
ask("normal_sign",p<0,p*r==-t*t,t>0,r>0)
ask('pure_magnetic_ray',a*c==b*b,a*d==b*c,b*d==c*c,d!=0,c!=0)
ask("chiral_square",x*y==q*q,x==q,y==q)
ask("positive_euclidean",a+b>0,a>0,b>=0)
ask("branch_saddle",z.And((1-x)**2>0,(1-x)*(1-5*x)<0),x>Q(1,5),x<1)
ask("stability_veto",y+2*x*h>=0,y>=0,h>=0,x>=0)
ask("pressure_residual",r-p-8*a+2*a==-8*a,r==-a,p==a)
# The nonparallel test uses the two orthogonal columns u=(-B,E), v=(E,B).
ask("rotation_diagonal",x*x*(a+y*y*b)+y*y*(a-x*x*b)==(x*x+y*y)*a)
ask("rotation_cross",x*y*((a+y*y*b)-(a-x*x*b))==(x*x+y*y)*x*y*b)
ask("rotation_second",y*y*(a+y*y*b)+x*x*(a-x*x*b)==(x*x+y*y)*(a+(y*y-x*x)*b))
ask("ray_determinant",(u*h-a*k)**2>0,u*h!=a*k)
ask("wave_ward",x*(t*y)-y*(t*x)==0)
ask("pulse",2*(a+q)-2*(b+q)==2*(a-b))
ask("histogram_blind",v==u,u==a+b,v==b+a)
ask("two_modes",z.And(v-u==3*a+h-e,4*u-v==3*b+4*e-h),u==a+b+e,v==4*a+b+h)
ask("end_budget",z.Abs(b-a+c)<=Q(1,32),z.Abs(b)<=Q(1,128),z.Abs(a)<=Q(1,128),z.Abs(c)<=Q(1,64))
ask("isolation",x<y,x<=Q(16,100),y>=Q(46,100))
from profiles import cert,shift_limits
rat=lambda t:Q(t.numerator,t.denominator)
for J in [1,2]:
    for N in [32,64]:
        lo,hi=map(rat,cert(J,N))
        left,right=map(rat,shift_limits(J,N))
        name=f'j{J}-n{N}'
        hypotheses=[x>0,x*x==N*N+w,lo<=w,w<=hi,u==25*N/2*(x-N)]
        ask(name+'-enclosure',z.And(u>=left,u<=right),*hypotheses)
        ask(name+'-score',z.And(y>=Q(9,100),y<=Q(16,100)) if J==1 else z.And(y>=Q(46,100),y<=Q(55,100)),
            z.Abs(y-u)<=Q(1,32),*hypotheses)
        ask(name+'-loss',z.Or(y<0,y>1),*hypotheses,z.Or(y==u+1,y==u-1))
        ask(name+'-register',x*(25*N/2)+2<65536,*hypotheses)
# Exact saturation bounds for the two-mode pressure observable and field redefinitions.
ask("first_integral",x*y==0,x*x*y==0)
ask("G_determinant",(1-k*x*x)*(1+k*y*y)==1-k*(x*x-y*y)-k*k*x*x*y*y)
ask("G_numerator",x*x*(1+k*y*y)**2-y*y*(1-k*x*x)**2==(x*x-y*y)*(1-k*k*x*x*y*y)+4*k*x*x*y*y)
ask("BI_mixed",(1-2*k*a)-k*k*b*b==x*y,x==1-k*c*c,y==1+k*d*d,2*a==c*c-d*d,b==c*d)
ask("nondegenerate",a*b-c*c!=0,a<0,b<0,a*b>c*c)
ask("EoS_velocity",v*r==-p,v*r*p==-p*p,r>0,p<0)
ask("maxwell_G_shift",(a+2*k*b)-(c+2*k*b)==a-c)
ask("spectral_width",x*(d-2*a)<=q,x>=0,d>2*a,x*(d-2*a)+b==q,b>=0)
ask("joint_fit",b==(2*y-w)/(-2),y==a+b,w==2*a+4*b)
ask("leading_gap_fit",2*a==4*y-w,y==a+b,w==2*a+4*b)
ask("neutral_limit",x==0,x*x+y*y+u*u+v*v==0)
ask("BI_split_at_sextic",c==2*a*a,3*c-c==4*a*a)
case("tuned_g",a==1,c==2,k>0,c==2*k*a)
case("two_sectors",x!=y,x+y==6,x>0,y>0,x<=2, x-y+u-v==0,u==5,v>0)
case("counterterm",a==1,b==2,b-a+t==0)
case("saddle",x==Q(1,4),y==(1-x)*(1-5*x),y<0)
case("endpoint",x==1,k==1,y*(1+k*x)==1,y!=1)
case("photon_match_scalar_miss",a==b,a==1,y==2*a,x==0,y!=x)
case("sixth_blind",a==b,a==1,c==0,k==0,2*(c-2*k*a)==0)
case("extra_p4",p==0,m>0,m<=1,m*p*p==0,m*12>1)
case("one_bias",x==1,a==1,a*x+b*x*x==0,2*a+4*b!=0)
case("gradient_blind",x==0,y==1,r==x+y-y,r==0)
def vals(name,*args):return tuple(models[name].eval(v).as_fraction() for v in args)
assert vals("tuned_g",k)==(1,)
f1,s1,f2,s2=vals("two_sectors",x,y,u,v)
assert f1!=s1 and f1+f2==s1+s2 and min(f1,s1,f2,s2)>0
assert vals("counterterm",t)==(-1,)
assert vals("saddle",y)==(-Fraction(3,16),)
assert vals("endpoint",y)==(Fraction(1,2),)
assert vals("photon_match_scalar_miss",x,y)==(0,2)
assert vals("sixth_blind",a,b,c,k)==(1,1,0,0)
assert vals("extra_p4",p)[0]==0 and 12*vals("extra_p4",m)[0]>1
assert vals("one_bias",a,b)==(1,-1)
assert vals("gradient_blind",x,y,r)==(0,1,0)
print('rechecked witnesses',len(models))
open('queries.smt2','w').write(''.join(queries))
open('expected.log','w').write('\n'.join(statuses)+'\n')
print(Counter(statuses))
