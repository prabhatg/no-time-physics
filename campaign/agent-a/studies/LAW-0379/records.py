from fractions import Fraction as Q
from itertools import product,permutations
from sympy import Matrix
from flint import arb,ctx
ctx.prec=170
# logarithmic laboratory coordinates and integer observation map
# G m h c k R T N
A=Matrix([[1,1,0,0,1,-2,2,1],[0,0,0,0,1,1,0,0],
          [0,-1,1,0,2,0,1,0],[0,0,0,1,1,0,1,0],[0,0,0,0,0,0,0,1]])
target=Matrix([[1,2,-1,-1,0,0,0,0]])
assert Matrix([[1,2,-1,-1,-1]])*A==target
def visible(B,t):
 return B.rank()==B.col_join(t).rank()
assert visible(A,target)
print('rows F X P W N ; columns G m hbar c k R T N ; log rank',A.rank())
for i,b in enumerate(Matrix.eye(8).tolist()):
 assert not visible(A,Matrix([b])) or i==7
for i,key in enumerate('FXPWN'):
 B=A.copy()
 B.row_del(i)
 v=next(v for v in B.nullspace() if (target*v)[0])
 assert B*v==Matrix.zeros(4,1)
 print('omit',key,'witness',list(v),'target change',(target*v)[0])
for name,gain in [('F',[1,0,0,0,0]),('common k',[1,1,2,1,0]),('common time',[2,0,1,1,0])]:
 print('free gain',name,'target visible',visible(A.row_join(Matrix(gain)),target.row_join(Matrix([[0]]))))
G,m,h,c,N=Q(1,100),3,2,10,100
def run(k,R,T,g=G,eff=1):
 F=eff*k*g*N*m*T*T/R**2
 X=k*R
 P=h*k*k*T/(2*m)
 W=c*k*T
 out=F*X*X/(2*P*W*N)
 print('k R T F X P W estimate',k,R,T,F,X,P,W,out)
 return out
truth=G*m*m/(h*c)
for k,R,T in product([Q(2),Q(3)],[Q(4),Q(8)],[Q(1),Q(2,3)]):
 assert run(k,R,T)==truth
high=run(Q(2),4,1,G*Q(101,100))
assert high==run(Q(2),4,1,G,Q(101,100))==truth*Q(101,100)
# dimensionless feasibility, errors not fit uncertainty
for n in [100,10000,1000000]:
 for r in [4,10**8]:
  odds=[Q(2*r),Q(r,2)]
  v=sum((1+o)**2/o for o in odds)/(4*n)
  print('accepted each',n,'odds',r,'variance floor log',v,'sd',arb(str(v)).sqrt().str(8,radius=False))
assert Q(8)*Q(2)==4**2
# time & length. Union of one-sided Poisson Chernoff tails.
for u,v in product([100000,104000],[100000,105000]):
 tail=arb(0)
 for mu,d in [(u,102000),(v,102500)]:
  tail+=(arb(d-mu)-d*(arb(d)/mu).log()).exp()
 assert tail<arb('0.001')
 print('counts',u,v,'error bound below',tail.upper().str(10))
# tag rules under one competitor. adversarial missed positive up to .05
for name,p in [('uniform',Q(1,3)),('FIFO',Q(0)),('LIFO',Q(2,3))]:
 print('per preparation',name,p,'recorded positive range',max(0,p-Q(1,20)),p)
per=list(permutations(range(3)))
even=[p for p in per if (p[0]+1)%3==p[1]]
for i in range(3):
 for j in range(3):
  assert all(Q(sum(p[j]==i for p in z),len(z))==Q(1,3) for z in [per,even])
success=Q(3,4)*Q(2,3)*Q(1,2)
print('joint tag eligible',success,'even per prep',success/2,success,'other',1-success)
# strong threshold, illustrative fixed one-loop beta0=7
for a in [100,101]:
 print('inverse coupling',a,'log Lambda/M',(-2*arb.pi()*a/7).str(12,radius=False))
print('step +1 ratio',(-2*arb.pi()/7).exp().str(12,radius=False))
