# Coefficients of total parameter degree <= 2 come from full.cpp.
# cu3 supplies the remaining cubic by the universal degree-three tensors.
from fast import *
seen=[]
S2=s.zeros(26,1)
for line in open('full.log'):
 head,*p0=line.split()
 if head!='trace':
  i,j,d=map(int,p0)
  seen.append((i,j))
  term=s.prod(u[k] for k in (i,j) if k>=0) if max(i,j)>=13 else 0
 else:
  n,l,m,k1,k2=map(int,p0)
  assert not k1 and not k2
  S2[l]+=s.Rational(m,d*12**n)*term
cquad=c3.subs({e:e*10 for e in u})/90-c3/9
cu3= -p.xreplace(dict(zip(x,b2))) - s.Matrix([(b2.T*h*cquad)[0] for h in H])+R.xreplace(dict(zip(x,b2))) + R.jacobian(x).xreplace(a)*cquad+B.xreplace(dict(zip(x,b2)))
pr('cu3',D.T*cu3)
pr('extra',D.T*S2)
assert seen==[(-1,-1)]+[(i,-1) for i in range(22)]+[(i,j) for i,j in cwr(range(22),2) if j>=13]
def zero(m):return not any(m.applyfunc(s.expand))
assert zero(D.T*cu3)
assert zero(K.T*P5k) and zero(K.T*P5) and zero(K.T*S[:,:8])
assert zero(C.T*L*C-s.diag(*([0]*8+[s.Rational(64,55)])))
assert zero(J*L*C-C) and zero(A.T*C) and zero(A.T*B.xreplace(a))
T=z[9]
delta=w[8]-w[4]*w[5]
lin=(-31*z[1]+31*z[2]-32*z[10]+24*z[11])/55
E8=s.expand(E+lin*delta-w[1]*T**2/3)
assert zero(D.T*S2-s.Matrix([s.diff(E8-E,k) for k in z]))
assert s.expand(E8.diff(T)-18-2*T*(z[1]+z[2]-w[1]/3))==0
wt=[1,2,2,1,1,1,1,1,1,1,2,2,1]+[1,2,1,2,1,1,2,2,2]
assert s.expand(4*E8-sum(i*k*s.diff(E8,k) for i,k in zip(wt,u)))==54*T
print('E8 known z terms',E8)
cost=[2]*8+[4]
def degree(t):return sum(wt[13+j] for j in t)
def accepted(t,n):return sum(cost[j] for j in t)<=n and (n-degree(t))%3==1
for n in (6,7,8):
 for r in range(1,5):
  terms=[t for t in cwr(range(9),r) if accepted(t,n)]
  print('ordinary order',n,'degree',r,'Euler weights',sorted({degree(t) for t in terms}))
  if n==8 and r in (2,3):assert all(degree(t)==4 for t in terms)
  if n==7 and r<=2:assert all(degree(t)==3 for t in terms)
for j in (1,3,6,7):
 assert zero(R.diff(w[j])) and zero(B.diff(w[j])) and zero(v.diff(w[j])) and zero(P5.diff(w[j]))
assert zero(P5+g*w[4]*w[5])
for i,row in enumerate((R+B).xreplace(a)+g*w[8]):
 if i in (3,19,13,22):print('velocity row',i,row)
assert [(R+B).xreplace(a)[i] for i in (3,19,13,22)]==[-2*w[5],4*w[4],-s.Rational(10,3)*w[2],s.Rational(2,3)*w[0]]
print('weighted obstruction identity verified up to pure geometry terms as in moving.md')
