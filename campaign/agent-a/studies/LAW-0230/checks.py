from z3 import Reals,SolverFor,sat,unsat
from flint import arb as A
from contextlib import redirect_stdout
from io import StringIO
with redirect_stdout(StringIO()):
    import fit
from math import pi,cos,sin,sqrt
from scipy.integrate import quad
a,b,c,d,h,g,k,p,q,r,s,t,u,v,x,y=Reals('a b c d h g k p q r s t u v x y')
def check(name,*rules,yes=False):
    sol=SolverFor('QF_NRA')
    sol.add(*rules)
    z=sol.check()
    assert z==(sat if yes else unsat)
    print(name,z)
    if yes:
        m=sol.model()
        print('witness',' '.join(str(i)+'='+str(m[i]) for i in sorted(m,key=str)))
check('relative kinetic positive',p>0,r>0,p*2+r==1,s>0,p*((x-y)**2+(y-h)**2)*s<0)
check('soft closure',p>0,2*p+r==1,q>0,p*q*x+s*(x-y)==a,r*q*y+s*(2*y-x-h)==b,p*q*h+s*(h-y)==c,q*(p*x+r*y+p*h)!=a+b+c)
check('screened cross exceeds diagonal',a>0,b>0,q>0,r>0,s>0,r*s>=(q+r)*(q+s)*(1+a*q+b*q))
check('nonadjacent residues',s>0,t>s,1+x+y==0,s*x+t*y==0,x>=0)
check('adjacency allows alternative',s==1,t==2,1+x+y==0,s*x+t*y<0,x!=-2,yes=True)
check('constant overlap mistaken for complete source',p==1,r==1,x==1,y==1,q==0,a!=b,p*(1+q*a)**2+r*(1+q*b)**2==2,yes=True)
check('closed opposite work',x>0,x*x+y*y+2*x*y==0,x!=-y)
check('different hard couplings excluded',x!=0,a*x-b*x==0,a!=b)
check('no transfer no selection',x==0,a*x-b*x==0,a==1,b==2,yes=True)
check('added positive hidden',p>0,q>0,g>0,p*(g*g*p+q)<=g*g*p**2)
check('opposite mixed weights',a==1,b==-1,x==1,y==1,a*x+b*y==0,a*a*x+b*b*y>0,yes=True)
check('matrix envelope',p>0,r>0,x>=0,y>=0,x<=p,y<=r,a*a<=x*y,a*a>p*r)
check('two signed modes violate naive Cauchy',a==1,b==-1,x==1,y==-1,(a*x+b*y)**2>(a+b)*(a*x*x+b*y*y),yes=True)
check('gain deficit mimic',a==1,b==1,g==.99,g*g*a*a<b,yes=True)
check('chiral cubic',x==1,a*x==3,a!=3)
check('charge does not fix D',a==1,b==1,x!=y,a+0*x==b+0*y,yes=True)
# Independent convolution. derivative response after the drive and contact check.
def fmt(*v):return ' '.join('%.11g'%float(x) for x in v)
S,T,B,C,G=map(float,[fit.s,fit.t,fit.a,fit.b,fit.g])
def drive(t):return sin(pi*t/2)**4 if 0<t<2 else 0
def ret(t,m):
    if t<=0:return 0.
    w=sqrt(m+.25)
    return quad(lambda u:drive(u)*sin(w*(t-u))/w,0,min(2,t),epsabs=1e-13)[0]
for t in [-1,1,2.9,3,3.1]:
    f=drive(t)
    for sign in [1,-1]:
        o=[(S,sign*B),(T,C)]
        m=(f+sum(d*(f-z*ret(t,z)) for z,d in o))/G
        late=-sum(d*z*ret(t,z) for z,d in o)/G
        reverse=sum(d*z*ret(t,z) for z,d in o)/G
        if t==3:assert abs(m-(-42.69323843 if sign==1 else -.327968292))<1e-7
        if t>2:assert abs(m+reverse)<1e-12
        print('time, parity, raw mixed, memory, drive polarity reversed memory',t,sign,fmt(m,late,reverse))
# Finite rise at k=0. Dressed h responses, subtract unit massless residue.
def kernel(z):
    prod=A(1)
    for n in [1,2,4,8]:
        u=A(-5).exp()
        prod*=(1+u*u-2*u*(5*n*z.sqrt()).cos())/((1-u)**2*(1+n*n*z))
    return prod
a0=fit.a*kernel(fit.s)
b0=fit.b*kernel(fit.t)
print('self, cross, absolute kick upper, full phase allowance',fmt(a0+b0,b0-a0,a0+b0,(a0+b0)*A('4.004')*A(8).log()))
assert abs(b0-a0)<a0+b0
for z in [fit.s,fit.t]:
    assert kernel(z)*((1+z)*(1+4*z)*(1+16*z)*(1+64*z))>=1
# Quadratic graviton stress matters in the common background
print('normalized diagonal mixed fraction and projected-window sign',fmt(fit.T[5]/(fit.g*(fit.odd[4]+fit.even[4]))))
