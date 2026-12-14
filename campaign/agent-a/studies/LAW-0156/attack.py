"""Adversarial exact tests on the mass locus, flavor support and the chosen Wilson embedding."""
import csv,z3 as z,itertools,collections
def tag(x):return x['h']
def coeff(x):return int(x['a']),int(x['b'])
data=list(csv.DictReader(open('planes.csv')))
modes={k:list(map(coeff,v)) for k,v in itertools.groupby(data,tag)}
cnt=collections.Counter()
def check(s,r):
 a=s.check()
 assert a==r,a
 cnt[str(r)]+=1
def jump():
 # arbitrary complex structure. Expand x+zeta*y coordinates with x,y real.
 p=z.Reals(' '.join('p'+str(i) for i in range(12)))
 q=z.Reals(' '.join('q'+str(i) for i in range(12)))
 vanish=[]
 for L in modes.values():
  u=sum(a*x-b*y for x,y,(a,b) in zip(p,q,L))
  v=sum(b*x+(a-b)*y for x,y,(a,b) in zip(p,q,L))
  vanish.append(z.And(u==0,v==0))
 for bits in itertools.product(range(2),repeat=4):
  s=z.Solver()
  s.add(*(v if b else z.Not(v) for b,v in zip(bits,vanish)))
  check(s,z.unsat if sum(bits)==3 else z.sat)
 print('linear incidence 16 patterns. Exactly three of four impossible. No geometry assumed')
def flavor():
 # One nonzero entry of a restricted A column, leftmost independent pair of B columns.
 a,c,b,d,e,f=z.Reals('a c b d e f')
 for v in [a,c]:
  s=z.SolverFor('QF_NRA');s.add(v!=0,b*f!=d*e,a*e==c*b,a*f==c*d)
  check(s,z.unsat)
  for drop in [v!=0,b*f!=d*e]:
   s=z.SolverFor('QF_NRA');s.add(drop,a*e==c*b,a*f==c*d)
   check(s,z.sat)
 # Even arbitrary independent up and down two-planes cannot be orthogonal.
 x=z.Reals('x0 x1 x2 x3 x4 x5 x6 x7 x8')
 a,b,c,d,e,f,g,h,i=x
 det=a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
 s=z.SolverFor('QF_NRA');s.add(a==0,b==0,d==0,e==0,det!=0)
 check(s,z.unsat)
 print('two-plane annihilation impossible. Aligned and zero controls SAT')
def split():
 # Compare a single upstairs ten with a pair and allow arbitrary three-torsion eigenvalues.
 n=z.IntVector('n',9)
 for k in range(1,9):
  j=3*((-int(k//3))%3)+(-k)%3
  for total in [1,2]:
   s=z.Solver()
   s.add(*(x>=0 for x in n));s.add(sum(n)==total,n[k]>=1,n[j]>=1)
   check(s,z.sat if total==2 else z.unsat)
 print('eight nonzero Wilson weights: one ten fails, two can work')
def five():
 t,f,g=z.Ints('ten five Higgs')
 for i in range(5):
  s=z.Solver();s.add(t>=0,f>=0,g>=0,t+f+g==1)
  if i==4:s.add(t==0,f==1,g==0)
  else:s.add(t+f+g==0)
  check(s,z.sat if i==4 else z.unsat)
 # Representation level only: ordinary parity and neutral vevs do not remove d5.
 m,n=z.Ints('matter oddVEVs')
 for v in [2,3,4]:
  s=z.Solver();s.add(m==v,n==0,(m+n)%2==0)
  check(s,z.unsat if v==3 else z.sat)
 print('SU(5) slot exclusion controls and ordinary matter parity')
if __name__=='__main__':
 jump();flavor();split();five()
 print('queries',sorted(cnt.items()))
