"""Exact rivals for the moduli selection question."""
import z3 as z
import csv
from itertools import combinations
print('Z3',z.get_version_string())
def check(label,expect,*args):
 s=z.Solver();s.add(*args)
 r=s.check();assert r==expect
 print(label,r)
u,t,r=z.Reals('u t r')
check('invisible shift moving both loci',z.sat,t!=0,u==0,r==0,t+u!=0,r-200263524620*t!=0)
check('no nonzero invisible displacement preserves either locus',z.unsat,t!=0,z.Or(t==0,200263524620*t==0))
i,j=z.Ints('i j')
check('hidden possible destabilizing twists outside bound',z.unsat,i+j>=0,i<=2,j<=2,z.Or(i< -2,j< -2))
check('hidden H1 source Koszul',z.unsat,i+j>=0,i<=2,j<=2,z.Or(-4-i>=0,-4-j>=0))
a,b=z.Reals('a b')
for k,l in combinations(range(3),2):
 c=[a,b,a+b*t]
 check(f'two active columns {k}{l}',z.unsat,t!=0,z.Or(a!=0,b!=0),c[k]==0,c[l]==0)
v,m,k=z.Reals('v m k')
check('joint target rank',z.unsat,z.Or(v!=0,t!=0),t==0,600790573860*t+770160537941*v==0)
check('nonzero mixed force',z.unsat,u!=0,t==0,u+2*r*t==0)
check('curved single slice',z.unsat,r!=0,t!=0,2*r*t==0)
# W=s²+sv+v²/4 or W=s²+sv. Same d_s W, distinct solution sets.
check('same derivative flat',z.sat,t!=0,2*t+v==0,t+v/2==0)
check('same derivative isolated',z.unsat,z.Or(t!=0,v!=0),2*t+v==0,t==0)
check('covariant force cancellation',z.sat,u==1,k!=0,m!=0,u+k*m==0)
check('Minkowski cannot use connection',z.unsat,u!=0,m==0,u+k*m==0)
for row in csv.DictReader(open('hidden.csv')):
 p=int(row['p']);L=int(row['linear']);Q=int(row['quadratic'])
 x=z.Int('x')
 check('shear force '+str(p)+' '+''.join(row[f] for f in 'ijk'),z.unsat,x%p==0,(L+2*Q*x)%p==0)
check('relative shear alone not sufficient',z.sat,r==1,k==1,m!=0,4*r*m-k*k==0)
