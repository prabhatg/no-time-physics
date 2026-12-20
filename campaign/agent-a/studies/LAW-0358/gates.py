"""Exact rational inputs and checked models. Bounded controls, not field-theory axioms."""
from z3 import Reals,RealVal,Or,And,SolverFor,sat,unsat,is_true,simplify,get_version_string
print('Z3',get_version_string())
N=[0,0]
def case(label,expected,*clauses):
    s=SolverFor('QF_NRA')
    s.set(timeout=12000)
    s.add(*clauses);v=s.check()
    print(label,v,end='')
    if v==sat:
        model=s.model()
        assert all(is_true(simplify(model.eval(c,model_completion=True))) for c in s.assertions())
        print(' '+','.join('%s=%s'%(x,model[x]) for x in sorted(model,key=str)),end='')
    print()
    assert v==expected
    N[int(v==sat)]+=1
a,b,c,d,e,f,h,k,m,p,q,r,s,t,u,v,x,y,z=Reals('a b c d e f h k m p q r s t u v x y z')
R=RealVal
# pole with normalized g=1 and M²=4. e is the independent quadratic contact.
for w in [-1,-.25,0,.125,.25,1]:
    case('positive-curvature-'+str(w),sat,d==R(str(w)),e==1,(1+4*d)**2+e>0)
case('negative-pole',unsat,t>0,t**3*x==(a+d*t)**2,x<0)
case('pole-subtracted-negative',unsat,e>=0,e<0)
case('bad-local-coefficient',sat,e<0,d==R('.25'),(1+4*d)**2+e>0)
case('full-step',sat,a==1,d==a/4,a+4*d==2,e>0,e==R('.01'))
case('invisible-zero',sat,d!=0, a==1, a+d*0==1,a+4*d==0)
def remainder(t):return -2*d*(a+4*d)+d*d*(4-t)
case('affine-curvature',unsat,remainder(x+y)+remainder(x-y)!=2*remainder(x))
case('pole-residual',unsat,(a+d*s)**2!=(a+4*d)**2+(4-s)*remainder(s))
# Matrix information and hidden poles
case('invalid-gram',unsat,a>0,a*b>=c*c,a*x*x+2*c*x*y+b*y*y<0)
case('zero-norm-mix',unsat,a==0,b>=0,a*b>=c*c,c!=0)
case('missed-cross',sat,x==1,y==1,z==2,x*y<z*z)
case('third-mass',unsat,16<=m,m<=64,(m-4)*x==m+2,Or(10*x<11,2*x>3))
case('constant',unsat,16<=m,m<=64,(m-4)*x==m+4,Or(15*x<17,3*x>5))
case('lost-gap',sat,m>4,m<5,(m-4)*x==m+2,x>100)
case('failed-affine-escape',unsat,c==0,c-4*d+e==0,c+4*d-e>0)
case('quadratic-escape',sat,c==0,c-4*d+e==0,c+4*d+e>0)
case('quadratic-fit',unsat,a==0,a-2*b+4*c==0,a-4*b+16*c==0,a+4*b+16*c!=0)
case('cubic-escape',sat,a==0,a-2*b+4*c-8*d==0,a-4*b+16*c-64*d==0,a+4*b+16*c+64*d==1)
case('minimum-rank',unsat,h>0,b>0,a>0,h*a==b*b,h*a>b*b)
# With a single intermediate calibration at y=.8, reciprocal endpoints.
case('collapsed-rival',sat,x+y==1, x>=0,y>=0,3*x/5+15*y/17==R('.8'),5*x/3+17*y/15>R('1.25'))
case('contraction-sign',unsat,p>0,q>0,r*r<=p*q,x>0,x*x>p*q,r+x<=0)
case('outside-projection',unsat,x>0,y==t*x,(y-b-t*(x-a))**2<=r*(u-2*t*v+t*t*q),
    (a*a-r*q)*t*t+2*(r*v-a*b)*t+b*b-r*u>0)
case('slope-sign-symmetry',sat,x==1,y==-1,x*x==y*y)
case('branch-error',unsat,x>0,y>0,x<=y, x*(1+y)>y*(1+x))
case('metric-bound',unsat,x>=R('.8'),x<=16/R(17),(1-R('.8')-16/R(17))*x+R('.8')*16/17>x*(1-x))
case('gauge-phase',unsat,u==v,u-v!=0)
case('contact-noise',sat,e-f==0,x-y==0,f!=y,f>=0,y>=0)
case('known-contact',unsat,e-f==x-y,e==x,f!=y)
case('uncharged-scale',sat,x>0,x!=1,x**4*y==1,y>0)
case('clock-gradient',sat,b==R('.4'),a==R('.2'),r*(1-b*b)==1-a*a,r!=1)
case('short-chord',unsat,x==R('.394798'),y>=1,y<=x*R('1.15')**4)
case('unknown-efficiency',sat,p==R('.44'),q==R('.76'),r>0,r*p*(1-q)==q*(1-p))
for n in [2,3,4,6]:
    W=Reals(' '.join('w%d'%i for i in range(n)))
    # fixed scalar support evenly spaced. w is the difference of two laws.
    Y=[R('.6')+R('.28')*i/(n-1) for i in range(n)]
    case('same-calibration-'+str(n),unsat if n==2 else sat,
         sum(W)==0,sum(w*y for w,y in zip(W,Y))==0,
         *[w*w<=R(1)/(n*n) for w in W],sum(w/y for w,y in zip(W,Y))>0)
print('totals',N[0],'UNSAT',N[1],'SAT')
