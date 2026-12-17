from model import *
for j in range(5):
 for d in ['.001','.01','.1']:
  loss=A(d)
  def opt(m):
   def stress(x):return B-score(5,m,x,True)[0]+loss*exact(j,top(j,x))[0]
   g=solve(stress,1,128,138)
   assert stress(g).contains(0)
   a=base(m,g)
   t,u,c,e=a[j];a[j]=t,u,c*(1-loss),e*(1-loss)
   return g,a,sum(at0(*r) for r in a)-Z
  m=(electron*(opt(electron)[2]/20).exp()).mid()
  l=m*(1-A('1e-14'));h=m*(1+A('1e-14'))
  assert opt(l)[2]>0>opt(h)[2]
  g,R,z=opt(m)
  # Enclose g throughout the mass bracket via cost monotonicity
  g=opt(l)[0].union(opt(h)[0])
  R=base(l.union(h),g)
  t,u,c,e=R[j];R[j]=t,u,c*(1-loss),e*(1-loss)
  x,y=map(sum,zip(*(weights(*r) for r in R)))
  assert sum(at0(*r) for r in R).overlaps(Z)
  ratio=pi**2*y/x**2
  assert ratio<1 or ratio>1
  pr('row '+str(j)+' loss '+d,l.union(h)/GeV,ratio)
