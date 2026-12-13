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
# Background and representation constraints
ask('no hyper',h+j<4,h==0,j>=0,j<=3)
ask('no VV',h+j<4,h==1,j==1)
ask('one partner',j==3,z.Or(j==0,j==1,j==3),1+j>=4)
case('drop spin cap',h==0,j==4,h+j>=4)
ask('Hodge count',5+3*x+(x-1)+1+2*y+1+2*(y+1)==8+4*(x-1)+4*(y+1))
for title,l,E,total,zeros in [('quintic',1,-200,416,408),('bicubic',2,-162,348,336),('tetra',4,-128,296,284)]:
    ask(title,z.And(n==total,n-(8 if l==1 else 12)==zeros),2*(l-y)==E,n==8+4*(l+y))
ask('active boundary',n==4*(m+h-1),n+12==8+4*m+4*h)
ask('no primitive',j==0,3*j==1-1)
ask('mixed CFF',(3*(x+y)*x-Q(9,2)*x*x)==3*x*y-Q(3,2)*x*x)
# Polynomials
D=x*x+x*y+y*y
p3=-3*x*y*(x+y)
tau2=4*D/3
ask('cubic tide',x**3+y**3-(x+y)**3==p3)
ask('tidal discriminant',27*tau2**3-48*p3**2==16*(x-y)**2*(2*x+y)**2*(x+2*y)**2)
ask('Schur',j**3-(1+3*b)*t*j-4*b*q==0,j*(j*j-t)==b*(3*t*j+4*q))
ask('factorization',j**3-4*(1+3*b)*a*a*j-24*b*a**3==(j+2*a)*(j*j-2*a*j-12*b*a*a))
ask('axial collision',3*b==2,a!=0,(-2*a)**2-2*a*(-2*a)-12*b*a*a==0)
ask('generic nonzero',j!=0,b>0,q!=0,j**3-(1+3*b)*t*j==4*b*q)
ask('circle central',j==0,j**3-(1+3*b)*t*j==0,j*j!=(1+3*b)*t)
ask('root discriminant',4*(1+3*b)**3*t**3-432*b*b*q*q==(3*b-2)**2*(12*b+1)*t**3+243*b*b*(t**3-16*q*q/9))
ask('positive for generic tide',u>0,t>0,b>0,v>0,u==(3*b-2)**2*(12*b+1)*t**3+243*b*b*v)
ask('cyclic sign',u==v,u*u==v*v,u*v==v*v)
case('wrong relative sign',u==1,v==-1,u*v!=v*v)
case('axial double root',a==1,3*b==2,j==-2,j*j-2*a*j==12*b*a*a)
case('unshifted plus three',x==1,y==2,42*b==1,b*p3!=0)
case('shape blindness',x==1,y==-1,b>0,p3==0)
ask('small angle',(x+x)**2==4*x*x)
ask('finite mimic',d*d==1,2*d==1-2*c,z.Or(2*c==3,2*c==-1))
case('same frequency wrong trace',2*c==3,2*d==1-2*c,d*d==1,-1-2*c!=0)
ask('advance',z.Or(a*t<0,-a*t<0),t>0,a!=0)
ask('positive delay',z.And(x*x-4*a>0,x*x+4*a>0),x*x>4*a,x*x> -4*a)
case('extrapolation',a==1,x==1,x*x-4*a<0)
# 4D transfer
ask('axis orthogonality',x*y+y*(-x)==0)
ask('equal tensor powers',(x*u+y*v)**2+(y*u-x*v)**2==(x*x+y*y)*(u*u+v*v))
ask('blind direction',x*(-u*y)+y*u*x==0)
ask('holomorphic',x*x+y*y==u*u+v*v,u== -y,v==x)
case('unequal gradients',x==1,y==0,u==0,v==2,u*u+v*v!=x*x+y*y)
ask('shape symmetry',4*D-(x-y)**2==3*(x+y)**2)
ask('positive denominator',D>0,x>0,y>0)
ask('bounded split',z.And(6*b<1,b>=0),6*b*D==(x-y)**2,x>0,y>0)
ask('silent iff equal',(b==0)==(x==y),6*b*D==(x-y)**2,x>0,y>0)
ask('2 to 1',z.And(14*u==1,14*v==-9),x==2*y,y>0,2*D*u==(x-y)**2,2*D*v==-3*(x*x-y*y))
ask('mass curve',9*(x*x-y*y)**2==3*(x-y)**2*(4*D-(x-y)**2))
ask('dual shapes',(x-y)**2*(u*u+u*v+v*v)-(u-v)**2*D==3*(x*v-y*u)*(x*u-y*v))
ask('no continuous degeneracy',z.Or(x*v==y*u,x*u==y*v),(x*v-y*u)*(x*u-y*v)==0)
ask('dressed null',x/2-y==0,7*x==9,14*y==9)
case('signed ambiguity',14*x==9,y==-x,x*x==y*y,x!=y)
case('phase silent',u==0,x==0,y==0,u*x==y,42*b==1)
case('second shape',x==1,y==2,2*D*v==-3*(x*x-y*y),v>0)
open('queries.smt2','w').write(''.join(queries))
open('expected.log','w').write('\n'.join(statuses)+'\n')
print(Counter(statuses))
