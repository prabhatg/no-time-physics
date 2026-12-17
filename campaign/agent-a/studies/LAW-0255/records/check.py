from flint import arb as R, ctx
from itertools import product
import z3 as z
def cut(vals):
 x,*rest=vals
 for y in rest:x=x.intersection(y)
 return x
def show(v):return '%.8g..%.8g'%(float(v.lower()),float(v.upper()))
def bounds(bits):
 ctx.prec=bits
 Q={};blanks=0;lines=0
 for row in open('counts.log'):
  p,m,b,h,j,q,right,wrong,blank=row.split()
  key=int(p),m,int(b),int(h),int(j),int(q)
  a,c,n=map(int,(right,wrong,blank))
  assert key not in Q and min(a,c,n)>=0 and a+c+n==160_000_000 and a+c>=128_000_000
  Q[key]=R(a-c)/(a+c)+R(0,'.00065')
  blanks+=n
  lines+=1
 assert lines==64
 alpha=2*lines*(-128_000_000*R('.00065')**2/2).exp()
 print(bits,'shots',160_000_000*lines,'blanks',blanks,'failure',alpha.str(8))
 angle={};times=[[],[]]
 signs=(-1,1)
 C=R('.975','.002');G=R('.2','.001')
 # Extract visibility and phase at each setting
 for key in product(range(2),('0.15','0.6'),signs,signs,range(2)):
  x,y=[Q[key+(q,)] for q in range(2)]
  angle[key]=R.atan2(y,x)
  assert angle[key].rad()<R('.003')
  v=(x*x+y*y).sqrt()
  times[key[-1]].append((C/v).log()/G)
 D0,D1=map(cut,times)
 assert D0.contains(R('1.12')) and D1.contains(R('1.12'))
 print('D storage',show(D0),'D travel + storage',show(D1),'perimeter cap',(D1*R('1.005')).upper().str(9))
 pi=R.pi()
 P=pi/2
 moment=[]
 for p in range(2):
  prior=R(0).union(R('1.5')**(2+2*p))
  for m in ('0.15','0.6'):
   mu=R(m)*R(1,'.001')
   monitor,signal=[sum(b*h*angle[p,m,b,h,j] for b,h in product(signs,signs))/4 for j in range(2)]
   assert monitor>R('.035') and monitor<R('.055')
   obs=signal-monitor+R(0,'.0005')
   # A signed phase difference is known modulo pi/2. Enumerate feasible aliases.
   assert abs(obs)<1 and abs(mu*prior)<4
   modes=[]
   for k in range(-4,5):
    v=(obs+k*P)/mu
    if v.overlaps(prior):modes.append(v.intersection(prior))
   assert len(modes)==1
   prior=modes[0]
   print(p,m,'monitor mod pi/2',show(monitor),'observed',show(obs),'moment',show(prior))
  assert prior.contains(1)
  moment.append(prior)
 A,M=moment
 ratio=M/(A*A)
 # Sector-independent symmetric difference with equal-area centered disk
 assert ratio.contains(1) and ratio<R('1.04')
 print('normalized',show(ratio),'fraction mismatched (upper)',(2*(ratio.upper()-1)).sqrt().str(8))
 a=R(4)/5;d=9*pi/40
 J=a**4/2+a*d**3/(6*pi)+a*a*d*d/4+2*d*a**3/pi
 assert 2*J>ratio.upper()
 print('stadium M', (2*J).str(10),'phase split at .60',((2*J-1)*R('.6')).str(10))
 print('equal area alternative M',R('1.0018').str(7))
 assert M.contains(R('1.0018'))
 # Hold out an adversarial synthetic prediction for the equal-area stadium
 # at a fixed known unit area, injecting orientation x field phase into signal only.
 for m in [R('.15'),R('.6')]:
  added=m*(1-2*J)
  print('bypass',added.str(8))
  assert (m*2*J+added-m).contains(0)
 # Uniform inequalities in n>=4 and epsilon=.24/n for two lobed rivals.
 e=R('.06')
 upper=lambda ne:(1+ne*ne/(8*(1-e))).sqrt()
 lower=1-e**2/(4*(1+(1-e).sqrt())**2)+R('.96')**2/(16*(1+e)*(1+e+R('.96')**2/(4*(1-e))).sqrt())
 print('L_n upper',upper(R('.24')).str(9),'L_4n',lower.str(9),upper(R('.96')).str(9),'ratio floor',(lower/upper(R('.24'))).str(8))
 assert lower>R('1.04')*upper(R('.24')) and upper(R('.96'))<R('1.12')
 print('fields uT',*[ (b*R('1.054571817e-34')/(R('1.602176634e-19')*pi*R('1e-12'))*10**6).str(8) for b in [R('.15'),R('.6')]])
for bits in (128,192):bounds(bits)
def query(label,want,*constraints):
 solver=z.SolverFor("QF_NRA");solver.add(*constraints)
 got=solver.check()
 print(label,got)
 assert got==want
 if got==z.sat:print('witness',solver.model())
n,y=z.unsat,z.sat
A,M,H,K,J,u,v,t,p=z.Reals('A M H K J u v t p')
query('exact',n,A>0,2*H**2<=M-A*A,M==A*A,H!=0)
query('fraction',n,A>0,2*H**2<=M-A*A,M<=1.01663*A*A,2*H>.183*A)
query('translate',n,A>0,M>=1.0602*A*A,J==M+2*A*(u*u+v*v),J<=1.01663*A*A)
query('unknown_storage',y,M==1.060266515,t==.05,p==.6,t+p*M+v==t+p)
query('stationary',n,M>=1.0602,t==.05,p==.6,t+p*M+v==t+p,v>=-.0005)
query('matched',y,H==1.003,J==1.05,u>=0,v>=0,H+u==1.12,J+v==1.12)
query('saturated',n,J>=1.04733,v>=0,J+v==1)
query('coarse',y,M==1+.06**2/2,M>=.99460,M<=1.00539)
query('no_notice',y,A==1,H==1,J==1.025,H+u==J+v,H+u==1.12)
query('bound',n,H<=1.003823,J>=1.047333,J<=1.0433*H)
for bits in (128,192):
 ctx.prec=bits
 e=R('.24')/8
 shape=1+e**2/2
 assert R('.60')*(shape-1)<R('.0005')
 print(bits,'explicit residual alternative, n=8',shape.str(9),(R('.60')*(shape-1)).str(9))
