from ambient import *
import ambient as amb
import sympy as s
M=Model((0,1,1,1))
V,dec=compute(M,False)
orig=basis
def dual(end):
 B=defaultdict(list)
 for i in range(13):
  for k in range(8):
   a=-G[i][1]-3*(k&1)-(k>>2)
   b=-G[i][2]-3*((k>>1)&1)-(k>>2)
   for x,y in product(hline(a),hline(b)):
    u=(i,-1,k,x+y)
    B[degree(u)].append(u)
 return dict(sorted(B.items()))
amb.basis=dual
W,_=compute(M,False)
amb.basis=orig
def lift(v):
 d={}
 for i,c in v.items():add(d,M.transfer(i,True),c)
 return d
Y=list(map(lift,V[2].values()))
C=list(map(lift,W[1].values()))
A=list(map(lift,V[1].values()))
def mul(v,w):
    out=defaultdict(int)
    buckets=defaultdict(list)
    for (i,j,k,x,a,b),c in w.items():
        buckets[j,a&-a,b&-b].append((i,k,x,a,b,c))
    for (i,j,k,x,a,b),c in v.items():
        d=G[j][0]-G[i][0]-k.bit_count()
        for s,l,y,r,t,e in buckets[i,1<<(a.bit_length()-1),1<<(b.bit_length()-1)]:
            if k&l:continue
            power=(b.bit_count()-1)*(r.bit_count()-1)+d*(r.bit_count()+t.bit_count()-2+l.bit_count())
            power+=sum((k&(bit-1)).bit_count() for bit in (1,2,4) if l&bit)
            out[s,j,k|l,join(x,y),a|r,b|t]+=c*e*sign(power)
    return {u:c for u,c in out.items() if c}
def cech(v):
    out=defaultdict(int)
    for (i,j,k,x,a,b),c in v.items():
        for t in [1,2,4,8]:
            if not t&a:out[i,j,k,x,a+t,b]+=c*sign((a&(t-1)).bit_count())
            if not t&b:out[i,j,k,x,a,b+t]+=c*sign((b&(t-1)).bit_count()+a.bit_count()-1)
    return {u:c for u,c in out.items() if c}
def closed(M,v):
    z=cech(v)
    add(z,M.delta(v))
    assert not z
def residue(w):
 return sum(sign(G[i][0])*c for (i,j,k,x,a,b),c in w.items() if i==j and k==7 and x==(-1,)*8 and a==b==15)
def pair(v,w):
 y=residue(mul(v,w))
 assert y==residue(mul(w,v))
 return y
T=s.Matrix([[pair(c,y) for y in Y] for c in C])
print('duality',T.todok())
def combine(chains, coeffs):
 r={}
 for v,c in zip(chains,coeffs): 
  if c:add(r,v,Q(c))
 return r
C=[combine(C,T.inv()[j,:]) for j in range(len(Y))]
G[-2]=G[-1]
def aux(v,j):
 return {(j if a==-1 else a,j if b==-1 else b,k,x,m,n):c for (a,b,k,x,m,n),c in v.items()}
im=Span()
for u in basis(True)[1]:
 if not char(u):im.push(M.transfer(u),{u:-1})
def primitive(v):
 closed(M,v)
 rem,coef=im.reduce(M.retract(v),{})
 assert not rem
 z=lift(coef)
 for j in range(7):
  h=H(vv if j else v)
  if not h:break
  add(z,h,sign(j))
  vv=M.delta(h)
 boundary=cech(z)
 add(boundary,M.delta(z))
 assert boundary==v
 return z
def wt(u):
 i,j,k,x=u[:4]
 return (*phase(u[:4]),(x[0]+G[i][3][0]-G[j][3][0])%3)
def plus(a,b):return tuple((x+y)%3 for x,y in zip(a,b))
# Check dual normalization on all 14 classes, including charged deck sectors.
assert s.Matrix([[pair(c,y) for y in Y] for c in C])==s.eye(14)
for a in (*C,*A):closed(M,a)
G[-3]=G[-1]
I0=[i for i,e in enumerate(V[1]) if not char(e)]
J0=[j for j,e in enumerate(V[2]) if not char(e)]
bad=[];U={};VV={}
@cache
def anti(j,k):return primitive(mul(C[j],aux(A[k],-3)))
for i,j in product(I0,J0):
 z=mul(A[i],C[j])
 if im.reduce(M.retract(z),{})[0]:bad.append((i,j));continue
 vv=primitive(z)
 VV[i,j]=vv
 m={}
 U[i,j]=m
 for k,e in enumerate(V[1]):
  y=aux(A[k],-3)
  p=mul(vv,y)
  add(p,mul(A[i],anti(j,k)))
  closed(M,p)
  rem,r=dec[2].reduce({(-1,b,t,x):v for (a,b,t,x),v in M.retract(p).items()}, {})
  assert not rem
  for a,v in r.items():m[list(V[2]).index(a),k]=v
 if m:print("U",i,j,m)
 for l in J0:
  p=mul(aux(C[l],-3),vv)
  add(p,mul( {(-1,-3,t,x,q,r):v for (_,_,t,x,q,r),v in anti(l,i).items()},C[j]))
  closed(M,p)
  t=[pair(aux(A[e],-3),p) for e in I0]
  
  assert t==[m.get((l,e),0) for e in I0],(i,j,l,t,m)
def test(i,j,e):
 U=([0,2,3,4,5,10] if e==1 else [1,6,7,8,9,11])+[-1]
 a= A[i] if i else include((-1,11,0,mon(7,7,7)))
 assert dec[1].reduce(M.retract(a),{})==({}, {list(V[1])[i]:1})
 c=C[j]
 s=wt(next(iter(a))); t=wt(next(iter(c)))
 w=plus(s,t)
 h={(0,)*5,w,plus(w,w)}
 def el(u):
  i,j,k,x=u[:4]
  return j not in (0,1) and i in U and (j in U or j==12) and (k|e)==e and tuple((r+b*((j==-1)-(i==-1)))%3 for r,b in zip(wt(u),s)) in h
 assert all(el(u) for u in (*a,*c))
 B=basis(True);B1=basis(False);B2=dual(False)
 dims=[];ranks=[]
 for d,L in B.items():
  S=[u for u in L+B1.get(d,[])+B2.get(d,[]) if el(u)]
  if d==0:S.append((-1,-1,0,Z))
  P=Span()
  for u in S:
   z=M.transfer(u)
   assert all(el(q) for q in z)
   P.push(z,{})
  dims.append(len(S));ranks.append(len(P.piv))
 assert dims[2]==ranks[1]+ranks[2]
 print('VERIFIED commuting block',i,j,dims,ranks,'H2=0')
for triple in [(3,2,1),(0,8,2),(14,7,1),(21,13,2)]:test(*triple)
assert not [u for u in basis(False)[2] if not u[2]&4]
print('VERIFIED no degree-two module entries without bilinear bit')
# N=neutral closed order-two additions minus the transferred insertion.
import csv, z3
from itertools import permutations,combinations
sing=s.symbols('s0:26')
N=s.zeros(14,23)
for row in csv.DictReader(open('couplings.csv')):
 if row['f']!='0111':continue
 n,i,j,d=map(lambda q:int(row[q]),('eta','row','col','entry'))
 N[i,j]+=d*sing[n]
assert len(bad)==8 and {(k,h) for h,k in bad}=={(h,k) for h,k in N.todok() if h in J0}
assert len(U)==46
I={p:s.Symbol('I%d_%d'%p) for p in U}
for p,terms in U.items():
 for (h,k),q in terms.items():N[h,k]-=I[p]*q
a,b,c,d=[I[p] for p in ((10,13),(14,13),(17,7),(21,7))]
assert N[7,17]==a/2 and N[7,21]==-b/3 and N[13,10]==c/2 and N[13,14]==-d/3
assert [(l,N[l,14]) for l in J0 if N[l,14]]==[(13,-d/3)]
assert [(l,N[l,21]) for l in J0 if N[l,21]]==[(7,-b/3)]
assert {k for k in I0 if N[7,k]}=={17,21,22}
assert (22,7) in bad
# Q,Qc color rows require four nonzero rows in each 4 x 7 block.
mats=[]
for e in (2,1):
 J=[j for j,u in enumerate(V[2]) if char(u)==e]
 K=[j for j,u in enumerate(V[1]) if char(u)==e]
 mx=N.extract(J,K)
 print('sector',e,J,K,mx.tolist())
 assert mx.shape==(4,7)
 for sub in ({a:0,b:0},{c:0,d:0}):assert any(not any(mx.xreplace(sub)[j,:]) for j in range(4))
 mats.append(mx)
aa,bb,cc,dd=z3.Bools('a b c d')
for label,terms,expected in [('support only',[],z3.sat),('with charged F',[z3.Implies(z3.Or(cc,dd),z3.Not(bb)),z3.Implies(z3.Or(aa,bb),z3.Not(dd)),z3.Implies(z3.Not(bb),z3.Not(z3.And(aa,cc)))],z3.unsat)]:
 z=z3.Solver();z.add(z3.Or(aa,bb),z3.Or(cc,dd),*terms)
 print('Z3',label,z.check());assert z.check()==expected
def control(p,q,ss=()):
 subs=dict.fromkeys([*sing,*I.values()],0)
 subs.update({sing[t]:1 for t in ss});subs[I[p]]=subs[I[q]]=1
 num=N.xreplace(subs)
 f=[num[h,t] for i,j in (p,q) for h,t in [*((j,r) for r in I0),*((r,i) for r in J0)]]
 return tuple(T.xreplace(subs).rank() for T in mats),not any(f)
for p,q,ss,want in [((0,8),(3,2),(),((0,0),True)),((14,7),(21,13),(),((0,0),True)),((10,13),(0,8),(16,24),((3,3),True)),((10,13),(17,7),(24,25),((4,4),False))]:
 got=control(p,q,ss);print('VERIFIED',p,q,'singlets',ss,'(Q,up), charged F',got);assert got==want
counts=Counter(control((i,j),(k,l)) for i,k in combinations(I0,2) for j,l in permutations(J0,2) if (i,j) in I and (k,l) in I)
assert sum(counts.values())==783
print('VERIFIED 783 equal-product tests with no closed repairs',sorted(counts.items()))
# A positive Hermitian flavor metric. Canonical equal amplitudes do not work in a fixed gauge.
X=s.Matrix([[2,1],[1,2]])
B0=s.Matrix([[5,1],[1,3]])
Z0=X*X
A0=Z0*B0*Z0
assert A0.is_positive_definite and B0.is_positive_definite and A0!=B0
assert X.inv()*A0*X.inv()==X*B0*X
print('VERIFIED mixed metric counterexample and orbit repair',A0.tolist(),B0.tolist())
