from flint import arb as A,ctx
import z3 as z
def query(name,expected,*conditions):
 s=z.SolverFor("QF_NRA");s.add(*conditions);r=s.check()
 print(name,r)
 assert r==expected
 if r==z.sat:print(s.model())
x,l,b,u,y=z.Reals('x l b u y')
query('log-derivative',z.unsat,b>=0,b<1,x==b*b,u>=0,u*u==1-x,l>=0,l*u<=2*b,
      2+10*x-8*x*x-4*b*x*l*(1-x)<0)
query('collisionless',z.sat,x==1,y==1,b==0,u==0,u==b*x*y)
query('head-on',z.sat,x==1,y==1,b==2,u>0,u==b*x*y)
query('matched-two-bin',z.sat,x>0,y>0,10*x<=1,y<2,x+y==2,1/x+1/y>10)
query('number-defect',z.unsat,x>0,b>0,100*x>=269*b,l>=0,l*100<=62*x,x-l<=b)
query('blocked',z.unsat,x>=1,b>=0,b*b==1-x*x,b>0)
query('pressure-ambiguous',z.sat,x==1,l==x/3,u==x/3,y==1,b==0,b!=y)
def calc(bits):
 ctx.prec=bits
 pi=A.pi();G=A(1500);m=A('10.7819495619');E=m/2;me=A('.000511');alpha=A(1)/137
 def K(v,Y=E,M=me):
  if v==0:return A(0)
  x=2*M**2/(v*Y*E)
  if x>=1:return A(0)
  assert x<1
  b=(1-x).sqrt()
  return pi*alpha**2/(Y*E)*((3-b**4)*((1+b)**2/x).log()-2*b*(2-b**2))
 def avg(Y=E,M=me,N=2048):
  # v=1-cos(theta) is uniform from 0 to 2. Monotone Darboux bound.
  area=sum(K(2*A(i)/N,Y,M) for i in range(1,N))
  edge=K(A(2),Y,M)
  return ((area+edge/2)/N)+A(0,edge.upper()/2/N)
 def show(name,*vals):print(name,*[v.str(9) for v in vals])
 print('precision',bits)
 maxK=K(A(2));iso=avg()
 show('head-on isotropic GeV^-2',maxK,iso)
 for line in open('columns.dat').read().splitlines()[1:]:
  i,end,R,J,R0=line.split()
  # Relative stress ±2e-9 exceeds the printing error in the two density inputs.
  J=A(J)*A(1,'2e-9');R=A(R)*A(1,'2e-9');R0=A(R0)*A(1,'2e-9')
  norm=J*G**4/(m*E);tau=norm*maxK
  show('case '+i+' tauHead tauIso pHead',tau,iso*norm,1-(-tau).exp())
  if i=='7':assert tau>A(10).log()
  if i=='2':n=norm;rho=R*G**4;N=rho/E;seed=R0;assert tau<A(10).log()
 assert K(A(0))==0
 soft=avg(E/20);hard=avg(39*E/20)
 mixed=(soft+hard)*n/2
 show('split tau and probability',mixed,1-(-mixed).exp())
 assert mixed>A(10).log()
 for name,M in [('mu',A('.10566')),('tau',A('1.777'))]:
  show(name+' tauIso',avg(E,M)*n)
 show('all-three head-on depth',sum(K(A(2),E,M) for M in (me,A('.10566'),A('1.777')))*n)
 e=(4*pi*alpha).sqrt()
 Te=(30*rho/(pi**2*A('5.5'))).sqrt().sqrt()
 eq=5*A(3).zeta()/pi**2*Te**3
 show('rho N T nEq over excess Smax',rho,N,Te,eq,N/eq,1-eq/N,4*rho/(3*Te))
 show('QED Debye plasma cutoff and blocked temperature',e*Te/A(3).sqrt(),e*Te/3,3*m/(2*e))
 show('opacity regulator m=eT/2',avg(E,e*Te/2)*n)
 g=m**2/(64*pi*A('1180484.28888')**2)
 show('width/mI and 1000 vacuum release',g,1-(-1000*g).exp())
 show('seed fraction and source-only head depth',G**4*seed/rho,maxK*(n-A('1026.85919865')*seed*G**4/(m*E)))
 for threshold in ['9.805036174059613e-16','0.005692366290522654']:
  show('required fraction at '+threshold,A(threshold)*G**4/rho)
for bits in [128,192]:calc(bits)
