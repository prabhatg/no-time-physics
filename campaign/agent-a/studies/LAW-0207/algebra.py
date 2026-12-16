import z3 as z
import sympy as p
s,t,r,a,h,x,y,k,u,v,c,d=z.Reals('s t r a h x y k u v c d')
def check(name,*constraints,result=z.unsat):
 b=z.SolverFor('QF_NRA')
 b.add(*constraints)
 assert b.check()==result,name
 print(name,result)
check('cut sign',v>0,t>0,d*((t-u)**2+v*v)==v,d<=0)
check('residue times derivative',a*a+h*h>0,x*(a*a+h*h)==a,y*(a*a+h*h)==-h,z.Or(x*a-y*h!=1,x*h+y*a!=0))
check('contact moves derivative',s==r,t==k*(s-r),k>0,t==0,a+k!=a,result=z.sat)
check('translation stress',s*a+h==x,r*a+h==y,(s-r)*a!=x-y)
check('omit contact',h!=0,s*a+h==x,s*a==x)
check('constant curvature rival',k>0,v!=0,c==a+k*v*v,c!=a,result=z.sat)
check('boost imaginary part',a>0,h>0,a*h==x*y,x>0,y>0,a>x,h>=y)
check('disk contraction',a>=0,a<1,x>0,k>=0,k+a*x<x,k>=x)
check('two channels',x>0,y>0,h==x+y,h<=x)
check('mixing discontinuity',t>0,x>0,y>0,(t+x)*a==1,(t+y)*h==1,a-h!=(y-x)*a*h)
def zero(x):assert p.cancel(x)==0,x
s,r,t,a,b,v,L,k,j=p.symbols('s r t a b v L k j')
P=(t-a)*(t-b)**2
def at(s):return (s-a)*(s-b)**2
zero(P/(t*(t-s))-(t+s-a-2*b+a*b*b/(s*t)+at(s)/(s*(t-s))))
T=(a-b*v*v)/(1-v*v)
zero(v*T.diff(v)/(T-s)-2/(1-v*v)-2*(s-a)/((s-b)*v*v-(s-a)))
zero(p.diff(v/(1-v*v)-p.atanh(v),v)-2*v*v/(1-v*v)**2)
zero((1/(t-s)-1/(t-r))/(s-r)-1/((t-s)*(t-r)))
zero((t-r-s)/((t-s)*(t-r))+s/((t-s)*(t-r))-1/(t-s))
# spin-zero k.p=k, l=p1-p2, l²=s+r-2k
zero((s-k)*j+j*k-s*j)
zero((k-r)*j-j*k+r*j)
zero((s+r-2*k)*j-((s-k)-(k-r))*j)
print('spectral partial fractions, Jacobian, vertex contractions exact')
