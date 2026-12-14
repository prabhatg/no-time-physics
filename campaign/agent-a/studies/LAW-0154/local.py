"""Projected groups on the partial intersection, support and integer certificates."""
import flow as fl, z3 as z
from cech import *
import csv
from collections import Counter
T=['2','3','3'];F=['24','35','45'];h='25'
S='13 15 25 31 34 35 41 42 52 54'.split()
A='13 15 25 41 42 54'.split()
def groups():
 dim=Counter()
 w=csv.writer(open('partial.csv','w'),lineterminator='\n')
 w.writerow('name Xeven Xodd Yeven Yodd kernelEven kernelOdd'.split())
 adj={}
 pairs=['F'+a+b for a,b in combinations(fl.I,2)]
 for name in ['O','U',*['T'+i for i in fl.I],*pairs,*['S'+a+b for a in fl.I for b in fl.I if a!=b]]:
  entries=basis(degree(name))
  for k,e,t,c in entries:
   assert not any(l&k==l and l!=k and u==t+1 for l,_,u,_ in entries)
   dim[name,'X',t,c]+=1
   dim[name,'K' if k&4 else 'Y',t+int(bool(k&4)),c]+=1
  if name.startswith('S'):
   i,j=name[1:]
   a=dim[name,'X',1,int('5' in (i,j))]
   if a:adj[i+j]=a
  w.writerow([name]+[' '.join(str(dim[name,Y,t,c]) for t in range(5)) for Y in 'XYK' for c in [0,1]])
 assert sorted(adj)==S
 print('projected neutral fields',adj)
 for c in [0,1]:
  for name in ('O','S25','S52','T2','T5'):
   assert dim[name,'Y',1,c]==dim[name,'X',1,c] and not dim[name,'Y',2,c]
   assert not dim[name,'K',1,c] and not dim[name,'K',2,c]
  assert not dim['F25','Y',2,c]
  assert all(dim['T2','K',t,c]==dim['T5','K',t,c]==0 for t in range(5))
  assert sum(dim[f,'X',2,c] for f in pairs)==dim['U','X',1,c]==1-c
  assert all(dim[f,'X',3,c]==0 for f in pairs)
 print('Y: H2 End(B0), H2(det B0) vanish; H1 End restriction bijective; T2,T5 restriction kernel acyclic')
def screen():
 from itertools import combinations_with_replacement
 single=[(t,f,g,e) for t in sorted(set(T)) for f,g in combinations_with_replacement(F,2) for e in S if not any(fl.net(t+f+g+e[0],e[1]))]
 assert single==[('2','35','45','15'),('3','24','35','13')]
 print('single-insertion TFF labels',single)
 W=csv.writer(open('supports.csv','w'),lineterminator='\n')
 W.writerow('active U D'.split());n=0;stats=Counter()
 forms={k:fl.flows(tuple(S),q) for k,q in fl.targets(T,F,h)}
 for a in fl.allsets(S):
  v=fl.active(forms,a)
  up,d,r,b=fl.state(v)
  stats['tested']+=1
  if up==d==3:
   W.writerow([' '.join(a),fl.fmt(v,'U'),fl.fmt(v,'D')])
   if n==0:assert list(a)==A
   assert set(['13','25','41','54'])<=set(a) and b and r
   n+=1;stats[len(a)]+=1
 assert n==40 and stats[6]==5
 print('full rank by cardinality',dict(stats))
 for k in ('R1','B212','U22'):
  print(k,fl.show(forms[k]))
def check():
 count=Counter()
 def test(expected,*constraints):
  s=z.Solver();s.add(*constraints)
  r=s.check();assert r==expected
  count[str(r)]+=1
 for active in (A,S):
  x={e:z.Int('m'+e) for e in active}
  def q(a,b):
   return [*[v>=0 for v in x.values()],*[sum(((y==j)-(w==j))*v for (y,w),v in x.items())==a.count(j)-b.count(j) for j in fl.I]]
  for a,b,prop in [('5','4','54'),('2','4','25 54'),('5','1','41 54'),('4','3','13 41'),
                    ('25','33','13 25 41 54'),('25','23','13 41 54')]:
   u=q(a,b)
   test(z.sat,*u)
   for e in prop.split():test(z.unsat,*u,x[e]<(2 if b=='33' and e!='25' else 1))
  for i,j in product('25','134'):test(z.unsat,*q(i,j),x['54']==0)
  test(z.unsat,*q('1','3'),x['13']==0)
  test(z.unsat if active==A else z.sat,*q('1','3'),sum(x.values())>1,
       z.Or(x['41']==0,x['13']==0),z.Or(x['41']==0,x['54']==0),z.Or(x['25']==0,x['54']==0))
  test(z.unsat if active==A else z.sat,*q('25','22'),x['54']==0)
 print('Z3 unbounded',dict(count))
if __name__=='__main__':groups();screen();check()
