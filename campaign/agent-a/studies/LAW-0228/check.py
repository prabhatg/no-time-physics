import z3 as z
from fractions import Fraction as F
from flint import arb as A,ctx
ctx.prec=160
s,x,y,a,b,c,q,t,r,h,p,j,m,n=z.Reals("s x y a b c q t r h p j m n")
def verify(label,*pred,sat=False):
    d=z.SolverFor('QF_NRA')
    d.set(timeout=8000)
    d.add(*pred)
    v=d.check()
    print(label,v)
    assert v==(z.sat if sat else z.unsat)
    if sat:
        model=d.model()
        print('witness',' '.join(str(k)+'='+str(model[k]) for k in sorted(model,key=str)))
verify('moment identity',s>=0,16*3*(1+s)-3*(1+16*s)!=45)
verify('factor inequality',a>=0,b>=10,x>=0,2*a*a*(x+F(1,2))*b*b>(a*b+a*a)*(b*b+a*a*x*x))
verify('product slope',b>=10,7*b+21>b*b)
verify('residue sign',s>0,q>0,x>0,-q*x!=s*x-(q+s)*x)
verify('born expansion',1-(2-x)*x!=(1-x)**2)
verify('inverse error',y-4*x==F(4439,10000),x*x<F(4439,50000)**2,y*y<F(4439,50000)**2)
verify('two port positivity',a*a+b*b==1,x*x+y*y==1,(a*x+b*y)**2>1)
verify('two port rotation',a==1,b==0,x*x+y*y==1,a*x+b*y==0,sat=True)
verify('finite derivative order one',a*a==1,4*a*a==2)
verify('moving marker',x==2*h*t-r*r,y==2*h*(q-t+c)-r*r,x+y+2*r*r!=2*h*(q+c))
verify('counterbalanced radius',a==F(1,4),r==F(1,4),b>0,b*b==r*r*(1-a/2),b==r)
verify('unseen phase',x==1,p==1,y==x+q,q==1,p*y!=p*x,sat=True)
verify('tracking power',s==7,b==s,(s+b)/2==s,sat=True)
verify('massive compensator',q>=0,m>=0,t>0,p>0,m*m==2*p*q,m*m*t*t<2*p*s,q*t*t>=s)
verify('single total energy insufficient',p==1,q==1,a==1,b==16,p*a*a!=q*b*b,sat=True)
verify('amplitude gate',x>=0,y>=0,t>0,x+y<=t,x>t)
# Extended detector. 7 bank units, all included. Each path ratio is strictly below 6.
P,H,J=A('.443923313481635'),A('.0296930900839314'),A('.00189014247736816')
cap=lambda l,u:(16*u*A('1.01')-l*A('.99'))/45
for k in [cap(P,H),cap(H,J)]:
    bound=A('1.5')*7*A.pi()/(3*A(2).log())*(A('1.001')**2)*k*A(6).log()
    minV=A('.550215')+bound
    print('force, extra phase cost, sufficient visibility above',*(round(float(v),10) for v in [k,bound,minV]))
    assert minV<A('.65')
# Source and marker detector cost controls in same c=hbar=1 frame
G=2*A.pi()/(8*A(2).log()/3)
E=1/(4*G)
assert 1/(2*A('.25')*E)>27
print('momentum-ratio times angular rms lower bound',float(2/E))
