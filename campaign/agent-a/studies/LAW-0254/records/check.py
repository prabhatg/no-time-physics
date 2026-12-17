from itertools import product
from flint import arb as R,ctx
import z3 as z

def cut(allv):
 a,*vs=list(allv)
 for v in vs:a=a.intersection(v)
 return a

def show(x):return '%.7f..%.7f'%(float(x.lower()),float(x.upper()))

def infer(bits):
 ctx.prec=bits
 def span(l,u):return R(l).union(R(u))
 contrast=span('.973','.977')
 rate=span('.199','.201')
 mu=span('.179','.181')
 print('bits',bits,'sampling failure upper', (240*R(-24).exp()).str(8))
 Q={};click=[]
 for line in open('counts.log'):
  i,s,h,b,j,p,m,n=map(int,line.split())
  assert min(p,m,n)>=0 and p+m+n==16_000_000 and p+m>=12_000_000
  key=(i,s,h,b,j)
  assert key not in Q
  Q[key]=R(p-m)/(p+m)+R(0,'.002')
  click.append(p+m)
 assert len(Q)==120
 print('minimum clicks',min(click),'heralds',120*16_000_000,'blanks',120*16_000_000-sum(click))
 hpair=(-1,1)
 sl=(1,2)
 duration={};arc={};area={};gap={}
 for i in range(3):
  angle={};d={}
  for s,h,b in product(sl,hpair,range(-2,3)):
   x,y=[Q[i,s,h,b,j] for j in range(2)]
   vis=(x*x+y*y).sqrt()
   d[s,h,b]=(contrast/vis).log()/rate
   angle[s,h,b]=R.atan2(y,x)
   assert angle[s,h,b].rad()<R('.02')
  for s in sl:
   duration[i,s]=cut(d[s,h,b] for h,b in product(hpair,range(-2,3)))
  top=min((R('1.005')*duration[i,s]/s).upper() for s in sl)
  # signed flux zero check and a held-out harmonic with all possible aliases
  layers=[]
  for b in [1,2]:
   raw=[]
   for s in sl:
    # Null in this synthetic model only. Unrestricted field-even phases need not pass.
    for h in hpair:
     assert ((angle[s,h,b]+angle[s,h,-b])/2-angle[s,h,0]).contains(0)
    signed=sum(h*k*angle[s,h,k*b] for h,k in product(hpair,hpair))/4
    raw.append(signed+R(0,'.01'))
   # for these counts principal angles have no branch crossing, enumerate each separately
   prior=R(0).union(top*top)
   if b==2:prior=prior.intersection(layers[0])
   for signed in raw:
    assert abs(signed)<4 and b*mu*top*top<4
    feasible=[]
    for n in range(-6,7):
     trial=(signed+n*R.pi()/2)/(mu*b)
     if trial.overlaps(prior):feasible.append(prior.intersection(trial))
    assert len(feasible)==1
    prior=feasible[0]
   layers.append(prior)
  area[i]=layers[-1]
  arc[i]=area[i].sqrt().lower().union(top)
  gap[i]=duration[i,1]-arc[i]/R('1.005')
  print('arm',i,'D1',show(duration[i,1]),'D2',show(duration[i,2]),'A1',show(layers[0]),'A12',show(area[i]),'L',show(arc[i]))
 # Explicit calibration controls checked only after inversion
 for i,r in enumerate([R(1),R('1.5'),R('2.5')]):
  assert arc[i].contains(r) and area[i].contains(r*r)
  for s in sl:
   assert duration[i,s].contains(s*(r+R('.12')))
 t=duration[2,1]/duration[0,1]
 frac=arc[2]/arc[0]
 print('D ratio',show(t),'L ratio',show(frac))
 assert frac>2
 assert area[2]>R("6.175") and arc[0]<R("1.145") and frac>R("2.1715") and frac<R("2.7247")
 # all rival loops with L no greater than arm 0 violate the signed magnetic budget
 margin=R('.179')*area[2].lower()-R('.181')*arc[0].upper()**2
 print('positive branch margin',margin.str(8))
 # alias side is closer than the direct branch for some phases
 nearest=R.pi()/2-R('.181')*area[2].upper()
 print('reverse alias margin',nearest.str(8))
 print('field uT',(R('.18')*R('1.054571817e-34')/(R('1.602176634e-19')*R.pi()*R('1e-12'))*10**6).str(9))
 print('T0 ps',(2*R.pi()*10).str(9))
for bits in (128,192):infer(bits)
def query(name,expect,*args):
 s=z.SolverFor('QF_NRA');s.add(*args)
 got=s.check()
 print(name,got)
 assert got==expect
 if expect==z.sat:print('witness',s.model())
n,y=z.unsat,z.sat
l,v,d,w,p,q,a,t=z.Reals('l v d w p q a t')
query('stationary',y,l==1,l+w==2.62,w>=0)
query('passive',n,l>=0,l<=1.145,q>=6.175,q<=l*l)
query('time_speed',n,d>=0,v>=0,w>=0,l<=v*(d-w),l>v*d)
query('ratio',n,l>=0,l*l>=6.175,p<=1.145,l<=2.17*p)
query('enlarge_alone',n,d==1.12,w>=0,l>=2.5,l+w==d)
query('active',y,l==1,w>=0,l+w==2.62,t==.18*(6.25-l*l),.18*l*l+t==1.125)
query('stadium',y,l==2.5*1.025,w>=0,l+w==2.62,a==2,p==.5625,a*a+2*a*p==6.25,l==a+p)
query('no_speed_cap',y,l==2.5,v>1,l==1.12*v)
query('bias_alias',y,a==1,p==1.125,t==1.5708,p==.18*a+q+t,q>=-.63,q<=.63)
query('reversal',n,.179*6.175<=p,p<=.181*6.326,a>=0,a<=1.145**2,q<=.181*a+.42,q>=-.42,
      z.Or(q==p,q==p-1.57079,q==p+1.57079))
