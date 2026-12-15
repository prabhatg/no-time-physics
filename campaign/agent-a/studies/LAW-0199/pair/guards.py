from z3 import *
from csv import DictReader
def check(title,*bad,expected=unsat):
 s=SolverFor('QF_NRA');s.add(*bad)
 q=s.check();print(title,q);assert q==expected
x,y,u,z,r,a,b,c,d,e=Reals('x y u z r a b c d e')
check('PSD star', x*x+y*y-2*x*y<0)
check('off diagonal only', a*a>0, x==1,y==a, -2*a*x*y>=0)
check('normalization slope', r>=0,b>x,b>y,x<y,(b-y)*u==1,(b-x)*z==1,r*u<r*z)
check('cluster reciprocal', b>e,(b+x-(e+x))*u==1,(b-e)*z==1,z!=u)
check('Schur margin', r>=0, r<=RealVal('.7'), d<=RealVal('.01'),-1+r+d*(1+r)>=RealVal('-.28'))
check('implicit bracket ticks', x<=20, y>0,100*y<=101*x,RealVal('.28')*100<=y)
check('trial upper ticks', RealVal('.9')*x<=20,RealVal('.28')*100<=x)
check('projection norm',x>0,y>=0,r>=0,u>=0,u<=r*(x+y),(1+r)*(x+y)<x+y+u)
check('omitted bath bound', d>0, b>=d, b*u==a*a, d*u>a*a)
check('equal line unseen bath', d==2, a==1, b==4, b>e, e==2, u==d+a*a/(b-d)-a*a/(b-e),u==e,1+a*a/((b-e)**2)>1, expected=sat)
for f in ['scores.csv','wscores.csv']:
 rows=list(DictReader(open(f)))
 assert all(r['common']=='0' or int(r['normLo'])>8400000 for r in rows)
 def get(l,g,p,h):
  r,=[r for r in rows if [r[s] for s in ['L','g','P','common']]==list(map(str,[l,g,p,h]))]
  assert int(r['klLo'])>100000000
  return [int(r[k]) for k in ('Slo','Shi')]
 if f=='scores.csv':
  for g in [1,2]:
   assert get(384,g,2,0)[0]>10100000
   for p in (1,2):
    lo,hi=get(384,g,p,1);assert 9900000<lo<hi<10100000
   assert get(384,g,3,1)[0]>10300000
  assert get(288,2,2,1)[0]>10200000
 else:
  assert get('192w1',4,2,1)[1]<10100000
  assert get('192w2',4,2,1)[0]>10200000
  for label in ('192w1','192w2'):
   v=[tuple(map(int,l.split()[2:])) for l in open('width.log') if l.startswith(label+' work')]
   _,(n,a,b),(m,c,d)=v;assert n==4 and m==5 and c>b
   print('work 4 and increment, 1e-10 ticks',label,4*a,4*b,4*(c-b),4*(d-a))
