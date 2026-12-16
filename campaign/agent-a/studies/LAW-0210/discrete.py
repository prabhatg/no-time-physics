from model import *
for k,loss in [(5,62),(6,68)]:
 m1,m2=electron,A(10)**6*GeV
 def stress(x):
  return solve(lambda y:B-score(k,x,y,False)[0],1,128,130)
 g=stress(m1).union(stress(m2))
 assert score(k,m1,g,False)[0].overlaps(B)
 def test(i,j):
  assert 0<=i<=64 and 0<=j<=2 and i+j<=loss
  R=base(m1,g)[:-1]
  for l,v in [(0,i),(2,loss-i-j),(4,j)]:
   a,u,c,d=R[l]
   R[l]=(a,u,c,A(rows0[l][1]-v)/3)
  bias=sum(at0(*r) for r in R)
  def end(m):
   return (4*m*m,4*m*m+12/g,A(2*k),A(0))
  def y(m):return bias+at0(*end(m))-Z
  m=(m1*(y(m1)/(4*k)).exp()).mid()
  l=m*(1-A('1e-14'));r=m*(1+A('1e-14'))
  assert m1<l<r<m2 and y(l)>0>y(r)
  M=l.union(r)
  R.append(end(M))
  u,v=map(sum,zip(*(weights(*r) for r in R)))
  assert sum(at0(*r) for r in R).overlaps(Z)
  return M/GeV,pi**2*v/u**2
 total=stable=0
 minimum=A(2);maximum=A(0)
 for j in range(3):
  for i in range(min(64,loss-j)+1):
   M,crit=test(i,j)
   total+=1
   pr("scan "+str((k,i,loss-i-j,j)),M,crit)
   assert crit<1 or crit>1
   if crit<1:
    stable+=1
    pr('subcritical '+str((k,i,loss-i-j,j)),M,crit)
   minimum=minimum.min(crit);maximum=maximum.max(crit)
 pr('summary '+str((k,total,stable)),minimum,maximum,g)
 if k==5:
  # squared charge interpolation
  l=A('.12');r=A('.14')
  for a in range(23):
   x=(l+r)/2
   if test(x,0)[1]<1:l=x
   else:r=x
  assert test(l,0)[1]<1<test(r,0)[1]
  pr('first-row transfer critical bracket',l,r)
eta=alpha*pi/4
pr('bare critical',eta)
for v in [A(0),eta,A('.01')]:
 M,g,R=fit(5,62,0,1-v)
 pr('bare fraction, mass GeV, g',v,M/GeV,g)
for v in [80,100]:
 m=v*GeV; g=solve(lambda x:B-score(5,m,x,False)[0],1,128,130)
 pr('mass GeV, eta',A(v),1-score(5,m,g,True)[1]/Z)
