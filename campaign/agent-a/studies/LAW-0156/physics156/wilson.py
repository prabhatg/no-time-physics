"""Wilson and B-L checks. No cup product evaluation. 3(B-L) normalization."""
from itertools import product,combinations
import z3 as z
Z=(0,0)
G=list(product(range(3),repeat=2))
def add(*v):return tuple(sum(x)%3 for x in zip(*v))
def neg(x):return add(x,x)
def spin(t,h):
 return dict(Q=t,u=add(t,t,neg(h)),e=h,d=add(h,neg(t)),L=Z,N=neg(h),
            U=h,D=neg(h),T=t,A=neg(t))
def ok(t,h):
 v=[t]*3+[h]*2
 n=sum(a==b for a,b in combinations(v,2))+sum(add(a,b)==Z for a,b in combinations(v,2))
 exact=(n==4)
 assert exact==((t[0]*h[1]-t[1]*h[0])%3!=0)
 return exact
p40=dict(Q=(2,1),u=(2,2),e=(2,0),d=(0,2),L=Z,N=(1,0))
p41=dict(U=(1,0),D=(2,0),T=(1,1),A=(2,2))
ops='QuU QdD LeD LNU QQT ueT dNT QLA udA'.split()
def charge(f,g):return add(*(f[x] for x in g))
print('printed 5.40 + 5.41 non-neutral',[(g,charge(p40|p41,g)) for g in ops if charge(p40|p41,g)!=Z])
fixed=spin((2,1),(2,0))
assert all(fixed[k]==v for k,v in p40.items())
print('fixed vector for printed 5.40', {k:fixed[k] for k in p41})
B=dict(Q=1,u=-1,d=-1,L=-3,e=3,N=3,U=0,D=0,T=-2,A=2)
def bl(s):return sum(B[i] for i in s)
for op in ops+['QQQL','uude']:
 assert bl(op)==0
good=0
for t,h in product(G,repeat=2):
 if not ok(t,h):continue
 good+=1
 f=spin(t,h)
 assert all(charge(f,g)==Z for g in ops+['QQQL','uude','LUN','uddN','LLeN','QLdN'])
 assert all(sum(1 for x in [h,neg(h)] if add(x,w)==Z)<2 for w in G)
 assert sum(1 for x in [h,neg(h)] for w in [h,neg(h)] if add(x,w)==Z)==2
 assert all(add(x,w)!=Z for x,w in product([t,neg(t)],[h,neg(h)]))
assert good==48
print('ordered independent (t,h)',good,'one upstairs character never supplies two doublets')
for g in ['udd','LLe','QLd','LU','QQQL','uude']:
 n,m=z.Ints('neutral N')
 s=z.Solver();s.add(n>=0,m>=0,bl(g)+n*0+3*m==0)
 s.push();s.add(m==0)
 res=s.check();print(g,'B-L x3',bl(g),'neutral only',res)
 assert res==(z.unsat if bl(g)!=0 else z.sat)
 s.pop()
 if bl(g):
  s.add(m==1)
  assert s.check()==z.sat
print('charged N control restores every -3 permission')
mult={g:z.Int('n%d%d'%g) for g in G}
s=z.Solver()
for g in G:s.add(mult[g]>=0,mult[g]==mult[neg(g)])
s.add(sum(mult.values())==1,mult[Z]!=1)
assert s.check()==z.unsat
print('one-dimensional self-conjugate multiplicity outside identity UNSAT')
import sympy as sy
for A,B0,expect in [
    (sy.eye(3),sy.eye(3),True),
    (sy.Matrix([1,2,3])*sy.Matrix([[1,2,3]]),sy.Matrix([1,2,3])*sy.Matrix([[3,4,5]]),False),
    (sy.diag(1,0,0),sy.diag(0,1,0),True),
    (sy.zeros(3),sy.eye(3),False)]:
 witness=any(A[i,a]*B0[j,b]!=A[j,a]*B0[i,b] for i,j,a,b in product(range(3),repeat=4))
 assert witness==expect==bool(A.rank() and B0.rank() and A.row_join(B0).rank()>1)
print('exchange controls complete (full, aligned, misaligned, absent)')
