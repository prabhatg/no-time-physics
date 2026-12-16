from sympy import symbols,expand
import csv
import z3 as z
# Formal noncommutative series through second order.
K,D,U,W,Y=symbols('K D U W Y',commutative=False)
s=symbols('s')
O=1+s*K+s**2*K*K/2
R=1-s*K+s**2*K*K/2
def C(A,B):return A*B-B*A
def test(name,expr):
 for j in range(3):assert expand(expr).coeff(s,j)==0
 print(name,'exact through second order')
test('orthogonal',O*R-1)
test('Cayley',(1-s*K/2)*O-(1+s*K/2))
test('rotated',O*(D+s*U+s*s*W)*R-
 (D+s*(U+C(K,D))+s*s*(W+C(K,U)+C(K,C(K,D))/2)))
a,b,c,d,f,g=z.Reals('a b c d f g')
def smt(name,*terms,expect=z.unsat):
 q=z.SolverFor('QF_NRA')
 q.add(*terms)
 assert q.check()==expect
 print(name,expect)
smt('trace',a+b*f==0,a+c*f==0,b!=c,a!=0)
smt('off shell',a!=b,(a-b)*c==f,(a-b)*d==f,c!=d)
smt('on shell',a==b,(a-b)*c==f,f!=0)
smt('free rotation',a==b,(a-b)*c==0,(a-b)*d==0,c!=d,expect=z.sat)
r=list(csv.DictReader(open('mass.csv')))
assert len(r)==44
for t in r:
 assert int(t['trLo'])>0
 if t['k']=='128':
  assert t['gap']==t['res']=='1'
 if t['k']=='0' and t['mode']=='two' and t['n']=='10':
  assert max(abs(int(t[i])-10**9) for i in ('SLo','SHi','RLo','RHi'))<1300
b=list(csv.DictReader(open('../fermion/boost.csv')))
for t in r:
 p,=[x for x in b if all(x[k]==t[k] for k in ['n','k','P','R','m']) and x['mode']=='lab']
 if t['P']=='2' and t['mode']=='two' and t['m']=='199':
  print(t['k'],t['n'],'lab',p['Slo'],p['Shi'],'two',t['SLo'],t['SHi'])
