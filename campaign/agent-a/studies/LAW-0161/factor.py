"""Factor the transfer matrix on all 12 invariant equation coefficients."""
from bench import orbit,sym
from geometry import w
import csv,re
from itertools import product
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):
 x,y=a;u,v=b
 return (x*u-y*v,y*u+x*v-y*v)
def sumq(gen):
 v=(0,0)
 for y in gen:v=add(v,y)
 return v
powers=[(1,0),(0,1),(-1,-1)]
def ev(vals):
 return [sumq(powers[sum(vals[i] for i in word)%3] for word in orbit(m)) for m in sym()]
flags={('vertex',):[(1,0)]+[(0,0)]*11}
for i,j,h in product(range(3),repeat=3):
 flags[i,j,h]=ev([0,i,2*i-h,0,j,2*j+h])
data={}
for r in csv.DictReader(open('jump.csv')):
 key=(r['triple'],r['pair'])
 v=data.setdefault(key,[])
 assert len(v)==int(r['coordinate'])
 v.append((int(r['real']),int(r['omega'])))
def value(row):return sumq(mul(a,(b,0)) for a,b in zip(row,w))
for tri in ['012','013','023','123']:
 rows=[v for (t,k),v in data.items() if t==tri]
 div=1 if tri=='123' else 3
 coeff=[(x[0][0]//div,x[0][1]//div) for x in rows]
 choices=[key for key,v in flags.items() if all([mul(a,b) for b in v]==row for a,row in zip(coeff,rows))]
 print(tri,'fixed points',choices,'coefficients',coeff,'slope-one sum',sumq(coeff))
 assert choices
 F=value(flags[choices[0]])
 assert F!=(0,0) and all(v!=(0,0) for v in coeff)
 unit=sumq(value(r) for r in rows)
 print('evaluation',F,'unit test',unit,'hidden tangent dimension',2+int(unit==(0,0)))
 assert (unit==(0,0))==(tri=='123')
 for p,z in [(10009,1044),(10039,3731)]:
  tag=str(tuple(map(int,tri)))
  l=next(l for l in open('transfer.log') if l.startswith(str(p)+' '+tag))
  assert (unit[0]+unit[1]*z)%p==int(l.split('orders ')[1].split()[0])
