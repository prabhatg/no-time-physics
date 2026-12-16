from inverse import *
import z3 as z
import sympy as sp
rho=lum(5,M,G)
paired=cross(5,M,G,True)
conv=A('.0652038379215')
full=conv*rho.sqrt().sqrt()/MP
half=full*(A(1)/2).sqrt().sqrt()
pr('original rho, rho/MP^4, paired, full, half, half relative excess',rho,rho/MP**4,paired,full,half,half/paired-1)
assert abs(half/paired-1)<A('.01')
pr('paired relative excess on six-group coincidence',half/full-1)
assert half/full<A('.90')
for x in [A('.133295','.000001'),A('.132784','.000001')]:
 pr('six-group p, implied rho and rho/MP^4 under original rate',x,(x*MP/conv)**4,(x/conv)**4)
x,y,d=sp.symbols('x y d',real=True)
for law in [x*x*y-1,(x*y-1)+(x-1)]:
 # Log PGF, per unit emission expectation
 def cumul(l,i,j):
  for _ in range(i):l=sp.expand(x*sp.diff(l,x))
  for _ in range(j):l=sp.expand(y*sp.diff(l,y))
  return l.subs({x:1,y:1})
 print('marks and records means, variances, covariance',*[cumul(law,i,j) for i,j in [(1,0),(0,1),(2,0),(0,2),(1,1)]])
 assert law.subs(x,1)==y-1
# Euclidean dual action at fixed R, m_B^2 = lambda^2
q,b,r=sp.symbols('q b r',positive=True)
K=sp.Matrix([[0,sp.I*sp.sqrt(q*b)],[sp.I*sp.sqrt(q*b),b+q*b*r]])
assert sp.simplify(K.inv()[0,0]-1/q-r)==0
poles=list(roots())
assert len(poles)==3 and all(u>0 and w>0 for u,w in poles)
# Exact binary controls of external constraints.
def check(label,*conds,want=z.unsat):
 s=z.SolverFor('QF_NRA');s.add(*conds)
 ans=s.check()
 print(label,ans)
 assert ans==want
p,m,b,D,X,Y,xi,Rg=z.Reals("pi m beta D X Y xi dRicci")
check("zero exterior Ricci gradient",Rg==0,xi*Rg!=0)
check("large nonminimal term invisible",Rg==0,xi>10**12,xi*Rg==0,want=z.sat)
check("nonzero calibrated force rules out large term",Rg*Rg>=1,xi*xi>1,xi*xi*Rg*Rg<=1)
check("Ti Pt surrogate",X>=.00185,X<=.00195,Y>=.00375,Y<=.00385,
 (2*D*(X-Y)*10**13)**2<=(2+D*(X+Y))**2,D*D>z.RealVal('5.5556e-11')**2)
s=z.RealVal('206.6')**2
unit=4*p*z.RealVal('389379372.17')/(3*s*z.RealVal('137.036')**2)
for mm,fd,fs in [('53.93618',82,11),('88.34784',60,2)]:
 h=z.RealVal(mm)
 common=[p>z.RealVal('3.14159'),p<z.RealVal('3.14160'),m>=h-.00001,m<=h+.00001,b>0,b*b*s==s-4*m*m]
 check('Dirac '+mm,*common,unit*b*(1+2*m*m/s)<=z.RealVal('.024')*fd)
 check('scalar '+mm,*common,unit*b**3/4<=z.RealVal('.028')*fs)
