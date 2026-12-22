"""Single record no-go, two-contact existence witness and retrospective tests."""
import sympy as s
import z3 as z
from scipy.stats import norm,binom
from math import hypot,log,pi
from transfer import MI
def check(name,goal,*args):
    so=z.SolverFor('QF_NRA')
    so.add(*args)
    r=so.check()
    print(name,r)
    assert r==goal
a,b,u,v,r,t=z.Reals('a b u v r t')
check('unit phase',z.unsat,a*a+b*b==1,b==-b,a!=1,a!=-1)
check('bare order reversal with inert phase',z.sat,a*a+b*b==1,b!=0)
check('common phase',z.unsat,(u*a)*(v*b)!=(u*b)*(v*a))
check('mixed trace exceptions',z.unsat,r*t==1,r>0,u==v,u*(b+t)==v*(a+r),
      u*a*t==v*r*b,u!=0,z.Or(r!=1,a!=b),z.Or(a!=-r,b!=-t))
# One odd order parameter with exact Z2. Rephase both heavy chiralities.
sig=s.symbols('sig',real=True)
M=s.symbols('M',positive=True)
m=s.Matrix(3,3,s.symbols('m0:9',real=True))
f=s.Matrix([s.symbols('b0:3',real=True)])
def full(m,B,M):
    return m.row_join(s.zeros(3,1)).col_join(B.row_join(s.Matrix([[M]])))
D=full(m,s.I*sig*f,M)
R=s.diag(1,1,1,s.I)
assert R.H*D*R==full(m,sig*f,M)
assert s.expand(D.det()-m.det()*M)==0
print('vector rephasing real, determinant factorized')
# Two contact paths. Low energy Schur complement of D D† at zero momentum.
m=s.Matrix([[1,1,0],[0,2,0],[0,0,3]])
F=s.Matrix([[1,1,0]])
G=s.Matrix([[0,1,1]])
P=s.diag(1,4,9)
for sign in (1,-1):
    B=F+s.I*sign*G
    H=s.simplify(m*(s.eye(3)-B.H*B/(1+(B*B.H)[0]))*m.T)
    C=s.simplify((P*H-H*P).det())
    print('domain, det mass, weak test',sign,full(m,B,1).det(),C)
    assert C!=0 and s.re(C)==0
    if sign==1:ref=C
    else:assert ref==-C
obs,err=.0016,.0007
bound=(175/MI)**2
def power(z):
    return norm.cdf(-1.959963985-z)+norm.sf(1.959963985-z)
print('row bound %.9g p %.7g, size .05 power %.7g'%(bound,2*norm.sf(obs/err),power(bound/err)))
for h in (1,.01,.003):
    bf=norm.pdf(obs,0,err)*h/(norm.cdf(obs/err)-norm.cdf((obs-h)/err))
    print('width %.6g BF zero/free %.8g'%(h,bf))
print('LR max/zero %.13g sigma90 at ceiling %.7g'%(norm.pdf(obs,bound,err)/norm.pdf(obs,0,err),bound/3.241515))
print('CKM phase pull %.6g log10 LR vs fitted %.7g'%(1.139/.023,-.5*(1.139/.023)**2/log(10)))
print('uniform delta BF zero/free %.7g log10'%(-.5*(1.139/.023)**2/log(10)+log((2*pi)**.5/.023,10)))
eps=MI/2.435e18
print('Planck linear quadratic %.8g %.8g'%(eps,eps**2))
for slope in (.00148,.005):
    cap=1.8e-13/slope
    print('fixed slope theta ceiling, linear c, worst imaginary entry c at y=4e-6 %.7g %.7g %.7g'%(cap,cap/eps,cap*4e-6/eps))
# Transfer two preparations into one SWAP trial, tilt control.
for n in range(1,1000):
    k=int(binom.ppf(.95,n,2/3))+1
    if binom.sf(k-1,n,.75)>=.9:
        print('SWAP pairs %d threshold %d size %.6g power %.6g'%(n,k,binom.sf(k-1,n,2/3),binom.sf(k-1,n,.75)))
        break
check('cubic product exceptional set',z.unsat,r*t==1,r>0,b>0,
      a==r*r*b,t-r-a+b==0,z.Or(r!=1,a!=b))
