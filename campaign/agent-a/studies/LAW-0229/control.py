import z3 as z
import numpy as np
from scipy.linalg import expm
from math import pi
a,b,c,d,e,g,m,p,r,s,t,x,y=z.Reals('a b c d e g m p r s t x y')
def test(label,*args,sat=False):
    u=z.SolverFor('QF_NRA')
    u.add(*args)
    v=u.check()
    print(label,v)
    assert v==(z.sat if sat else z.unsat)
    if sat:
        print('witness',' '.join(str(k)+'='+str(u.model()[k]) for k in sorted(u.model(),key=str)))
test('rank obstruction',r>0,g>0,s>0,s*m==-g*r,s*s*d==g*g*r,m*m<r*d)
test('orthogonal two-mode rotation',a*a+b*b==1,c*c+d*d==1,a*c+b*d==0,a==1,d==1,sat=True)
test('one bare mode matched',a>1,s>0,p>0,p*(a-1)==s,p*(p+s)-p*p*a!=0)
test('shared vertex 1 percent',g*g>=2*.99,g*g<=2*1.01,g*g>=4*.99,g*g<=4*1.01)
test('signed filter naive violation',a==1,b==-1,x==1,y==-1,(a*x+b*y)**2>(a+b)*(a*x*x+b*y*y),sat=True)
test('bounded omitted source',a>0,b>0,d>=0,m==0,m==a+c,c*c<=b*d,b*d<a*a)
test('unknown slope mimics added pole',s>0,t>0,s<t,p>0,p*p/(s+p)-p<=-t)
test('force energy gate',s>0,t>0,p>0,a>=0,b>=0,b<=1,s*b*t*t<=2,a/(s+p)<=1,a*b>p+2/(t*t))
test('phase gain and rank',m==1,r==1,d==1,g>0,g<1,g*g*m*m<r*d,g==.8,sat=True)
test('pressure only',a>0,b==a,b==0)
test('bath plus vacuum',a>0,b+c==a,b==3*c,4*c!=a)
test('balanced composition',a==4,b+c==a,c>0,b==3*c,b>=0,c>=0,sat=True)
test('chiral rank',a>=2,a<=3,3-a==0,a!=3)
test('free hypercharge',a==2,a*x==3,sat=True)
test('invariant recoil for opposite settings',x>0,y>0,x+y==4,x-y==4)
test('shared past dependent choices',a==1,b==1,a==b,sat=True)
test('spacelike choices',t>0,s>2*t,s*s<=4*t*t)
for n in [2,3]:
    q=pi*n
    j=.1
    for f,G in [(2.5,1),(0,3.5)]:
        k=j*G
        h=np.array([[0,0,1,0],[0,0,0,1],[k-q*q,k*f,0,0],[k,k*f,0,0]])
        X,Y,V,U=expm(h)@np.array([1,1,0,0])
        print('n, f, X Y V U, potential, missing pressure per unit hidden background at 10% conversion',n,f,
              *['%.10g'%v for v in [X,Y,V,U,-k*(X+f*Y)/(2*q*q),.1*Y if f else 0]])
print('TT3/TT2, cosmological cold to baryon ratio',*['%.9g'%x for x in [2518/2586,.1200/.02237]])
