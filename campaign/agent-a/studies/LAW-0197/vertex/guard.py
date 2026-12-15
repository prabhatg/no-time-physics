"""Algebraic certificates for local corrections. No floating comparisons."""
from z3 import *
a,b,c,d,e,f,g,h,t,x,y,r,s,u,v,p,q,w,k,m,z=Reals('a b c d e f g h t x y r s u v p q w k m z')
def check(name,*prop):
    S=SolverFor('QF_NRA')
    S.set(timeout=5000)
    S.add(*prop)
    answer=S.check()
    print(name,answer)
    assert answer==unsat
# Gauge-longitudinal derivative vanishes, independently at every Fourier mode.
def curl(i,j):return q*i-p*j
check('gradient',curl(p*t,q*t)!=0)
check('transverse',p*p+q*q+r*r==z,
      p*(z*x-p*(p*x+q*y+r*w))+q*(z*y-q*(p*x+q*y+r*w))+r*(z*w-r*(p*x+q*y+r*w))!=0)
check('norm sum', (a+x)**2+(a-x)**2+2*y*y+(b+x)**2+(b-x)**2+2*y*y!=2*(a*a+b*b)+4*(x*x+y*y))
check('translation',x*x+y*y==1,(a*x-b*y)**2+(a*y+b*x)**2!=a*a+b*b)
check('repeat difference',x*x+y*y==1,((a+x)**2+y*y)**2+((a-x)**2+y*y)**2-2*(a*a+1)**2!=8*a*a*x*x)
check('positive split',a>0,b>0,(a+b)**2<=a*a+b*b)
check('outer coefficient',x*x+y*y==0,Or(x!=0,y!=0))
check('coarse no alias',r>=0,r<=15,2*(2*r+1)>=64)
check('held mesh',Or(*[And(IntVal(n)%32==0, n%16!=0) for n in (16,32,48,64)]))
check('mixed calibration',x*x==1,y*y==1,
      (1+t)**2*((a+x*b)**2+(a-x*b)**2)+(1-t)**2*((c+y*b)**2+(c-y*b)**2)
      !=2*((1+t)**2*(a*a+b*b)+(1-t)**2*(c*c+b*b)))
# Cleared resolvents for both orderings and crossed sheets.
check('ordering sum', x*y!=0,x+y!=((x+y)/ (x*y))*x*y)
check('forward plus crossed',x>0,x<1,y>0,y<1,(1-y)+y*(1-x)!=1-x*y)
check('seagull parity',c*(-(-x)*(-y))-(-s)*(-z)!=c*(-x*y)-s*z)
check('force torque', (x+y)*(e+f)+(x-y)*(e-f)!=2*(x*e+y*f))
check('stress',b==k-h,(s+t)*b-(t-s)*(k+h)!=2*(s*k-t*h))
check('residue',b>0,s>0,a>0,b*s*a*k==2*c,k!=2*c/(a*b*s))
check('recoil difference',u>0,v>0,v<u, x>0,x*u-x*v<=0)
# Seagull calibrated in the Hessian, third-order condition not required.
check('mass floor',m>0,-1<=t,t<=1,0<=f,f<=1,2*m+t*m*f<m)
check('traceless', (a+b)+(a+b)+(a-b)+(a-b)!=4*a)
check('fourth-even', (a+b-c)+(a-b-c)!=2*(a-c))
check('one sign strict',c>0,a+b-c>a-c,a-b-c>a-c)
check('diagonal lower',d>0,f>=0,g*d>=1,d*d*g*g*f*f<f*f)
check('mean square', (a-b)**2!=2*(a*a+b*b)-(a+b)**2)
check('quarter phase',x*x+y*y==1,(x-y)**2+(x+y)**2!=2)
check('zero detection', t>0,a>0,b>0,Or(t*a*b<=0,-t*a*b>=0))
def H(a,b):return a*a+b*b+2*(a*b)**2
check('face Ward', (x-y)*(x+y+(x*u+y*v)*(u+v))+(u-v)*(u+v+(x*u+y*v)*(x+y))!=H(x,u)-H(y,v))
check('time projection',a!=0,b!=0,c!=0,a*x==b*y,t==c*y,c*b!=0,c*a*x!=b*t)
check('AMGM',a>0,b>0,a!=b,4*a*b>=(a+b)**2)
check('same q',1000*x>1015,1000*x<1016,1000*y>1025,1000*y<1026,k*x==1,k*y==1)
check('external rescale', x>1, a!=0, b!=0,x*a==b,x*b==a)
check('positive branches',a>0,b>0,a*a==1+p*p,b*b==1+q*q,a*a-b*b!=(p+q)*(p-q))
check('charge continuity',a>0,b>0,a*a==1+p*p,b*b==1+q*q,(a-b)*(a+b)!=(p-q)*(p+q))
