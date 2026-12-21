"""Exact implicit solution of the truncated two-loop QCD flow. Rounded reports with Arb guards."""
from flint import arb as A,ctx
ctx.prec=330
pi=A.pi()
mz,mt,mb,mc,mp=map(A,['91.1876','162.5','4.18','1.27','1.22089e19'])
def out(k,*x):
 print(k,*[a.str(12,radius=False) for a in x])
def bc(n):
 b=(11-A(2)*n/3)/(2*pi)
 c=(102-A(38)*n/3)/(8*pi**2*b)
 return b,c
def B(n,x):
 b,c=bc(n)
 return b*x*x*(1+c*x)
def F(n,x):
 b,c=bc(n)
 return 1/(b*x)+c/b*(b*x/(2*(1+c*x))).log()
def inv(n,y):
 l,r=A(1)/128,A(1)
 assert F(n,l)>y and F(n,r)<y
 for i in range(211):
  z=(l+r)/2
  if F(n,z)>y:l=z
  elif F(n,z)<y:r=z
  else:
   assert i>140
   break
 ans=l.union(r)
 assert F(n,ans).overlaps(y) and ans.rad()<A('1e-38')
 return ans
def run(n,x,a,b):
 return inv(n,F(n,x)+(b/a).log())
z=A('.1179')
ap=1/(1/z+bc(5)[0]*(A('172.7')/mz).log()+bc(6)[0]*(mp/A('172.7')).log())
out('B six flavor one loop, derivative, local percent',ap,4*pi/(7*ap),100*A(2).log()*7*ap/(4*pi))
out('alphaG input',(A('.93827')/mp)**2)
for z in map(A,['.1171','.1180','.1189']):
 t=run(5,z,mz,mt)
 p=run(6,t,mt,mp)
 b=run(5,z,mz,mb)
 c=run(4,b,mb,mc)
 lam=mc*(-F(3,c)).exp()
 slope=2*p/B(6,p)*B(6,t)/B(5,t)*B(5,b)/B(4,b)*B(4,c)/B(3,c)
 out('Z t P b c Lambda3 GeV',z,t,p,b,c,lam)
 out('dlog alphaG/dlog alphaP, local %',slope,100*A(2).log()/slope)
 for sign in [-1,1]:
  cc=inv(3,F(3,c)-sign*A(2).log()/2)
  bb=run(4,cc,mc,mb)
  tt=run(5,bb,mb,mt)
  pp=run(6,tt,mt,mp)
  d=100*(pp/p-1)
  out('factor-two change: percent, alphaC',d,cc)
  assert A('.95')<abs(d)<A('1.04')
 if (z-A('.1180')).contains(0):
  assert abs(slope-A('69.8239923'))<A('.0000002')
  assert abs(p-A('.01886355908195'))<A('1e-13')
  for s in [A(1)/2,A(2)]:
   out('cutoff factor, required alpha, percent change',s,run(6,p,mp,mp*s),100*(run(6,p,mp,mp*s)/p-1))
  # Below the charm switch fixed matching ratio becomes a substantial extra hypothesis.
  out('threshold elasticity ratios',B(6,t)/B(5,t),B(5,b)/B(4,b),B(4,c)/B(3,c))
