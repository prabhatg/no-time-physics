from pairing import *
import math
import stable,bench,os,subprocess
v=(1,1,0,0,0,1,2,1,1,1,1,1,2,2)
w=(-1288180,300266,900798,1201064,600532,1351197,300266,600532,-1651463,150133,-1351197,-1050931)
def normal(t):
 q,=dual(v,t)
 a=[hypersurface(t,q,polynomial([int(k==j) for j in range(12)]))[0] for k in range(12)]
 return [i/a[0] for i in a]
t,h=(1,0),(0,1)
T,H=map(normal,[t,h])
assert T==normal(opp(t)) and H==normal(opp(h))
def dot(a):return sum((x*y for x,y in zip(a[2:],w[2:])),zero)
y=(dot(H)-dot(T))/(T[1]-H[1]); x=-dot(T)-y*T[1]
print(pair(x),pair(y))
assert pair(x)[1]==pair(y)[1]=='0'
from fractions import Fraction as F
p=[F(pair(a)[0]) for a in (x,y)]+list(w[2:])
L=math.lcm(*(a.denominator for a in p))
p=[int(a*L) for a in p]
print(p)
assert set(bench.shape(p).values())==set(polynomial(p).values())
assert polynomial(p)=={tuple(m.count(i) for i in range(6)):a for m,a in bench.shape(p).items()}
print('jumps',[restriction(v,u,polynomial(p)) for u in chars])
print('dirac ranks',[q.rank() for q in list(yuk(v,h,t).values())[:4]])
stable.structural();stable.certify('rival',stable.make(*v))
assert [restriction(v,u,polynomial(p)) for u in chars]==[0,1,1,1,0,0,1,0,0]
assert all(m.rank()==3 for m in list(yuk(v,h,t).values())[:4])
from bench import *
def test(v,w,q=10009):
 p=shape([c%q for c in w])
 z=next(n for n in range(2,q) if pow(n,3,q)==1)
 assert all(w[j]%q for j in [0,2,3])
 tests=[]
 for j,k,h in product(range(3),repeat=3):
  vals=[0,j,2*j-h,0,k,2*k+h]
  r=sum(c*pow(z,sum(vals[i] for i in m)%3,q) for m,c in p.items())%q
  tests.append(r)
 assert all(tests),tests
 script=['ring R='+str(q)+',(a,b,c,d),dp;poly P; ideal I;matrix M[2][6];']
 for l,r in product(x,y):
  n=iter('abcd')
  ns=['1' if i in [l,r] else next(n) for i in range(6)]
  expr=lambda u:('+'.join(str(c)+'*'+'*'.join(ns[i] for i in m) for m,c in u.items()) or '0').replace('+-','-')
  script.append('P='+expr(p)+';')
  for i,a in enumerate(monad(v)):
   for j,b in enumerate(a):script.append(f'M[{j+1},{i+1}]='+expr(b)+';')
  def form(r,d):return expr({(a,3+(a+d)%3):pow(z,r*a%3,q) for a in range(3)})
  pairs=[form(r,d)+','+form(-r,-d) for r,d in [(1,0),(0,1),(1,1)]]
  tests=['ideal(P)+jacob(P)','ideal(P)+minor(M,2)']+['ideal(P,'+a+','+b+')' for a,b in ((pairs[0],pairs[1]),(pairs[0],pairs[2]),(pairs[1],pairs[2]))]
  for t in tests:
   script.append('I=std('+t+'); if(I[1]==1){print("YES");}else{print("NO");}')
 script.append('quit;')
 out=subprocess.run([os.environ.get('SINGULAR','Singular'),'-q'],input='\n'.join(script)+'\n',text=True,capture_output=True,check=True)
 result=[line.strip() for line in out.stdout.splitlines() if line.strip() and not line.startswith('//')]
 print(q,result)
 assert result==['YES']*45
for q in [10009,10039]:
 test(v,p,q)
 test(v[:8]+(0,)+v[9:],w,q)
