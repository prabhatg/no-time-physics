from z3 import Ints, Solver, sat, unsat
from flint import arb as A,ctx
from fractions import Fraction as F
import csv
ctx.prec=160
lo=A(8).sqrt().sqrt()/A('1.25').gamma()
hi=A(192).sqrt().sqrt()*A(1).exp()/4
print('m4 lower, upper',lo.str(16),hi.str(16))
assert lo>A('1.8554592171') and hi<A('2.5296462780')
def load(name):
 with open(name+'.csv') as f:
  return [list(map(int,row)) for row in list(csv.reader(f))[1:]]
cal=load('cal')
test=load('test')
assert len(set(row[1] for row in cal+test))==len(cal)+len(test)==1184
V=F()
for n,factor in [(32,4),(8192,1)]:
 h=[r[-1] for r in cal if r[0]==n]
 m=F(sum(h),len(h))
 V+=factor**2*sum((x-m)**2 for x in h)/(9*len(h)*(len(h)-1))
print('SE b from disjoint trials', (A(V.numerator)/V.denominator).sqrt().str(10))
print('observed height range',min(row[3] for row in test),max(row[3] for row in test))
assert max(row[3] for row in test)<39
H,x,y=Ints('H x y')
for b,h in ((0,20),(61,39)):
 s=Solver()
 s.add(x>0,y>=x,H>=y)
 for w,p in ((x,7),(y,12)):
  s.add(99*p*(72*H+b)<=2000*(72*w+b),2000*(72*w+b)<=101*p*(72*H+b))
 s.push()
 s.add(H<h)
 assert s.check()==unsat
 print('b numerator',b,'H below',h,'unsat')
 s.pop()
 s.add(H==h)
 assert s.check()==sat
 # Show every allowed pair independently, with no solver tie breaking.
 pairs=[(u,v) for u in range(1,h+1) for v in range(u,h+1)
        if all(99*p*(72*h+b)<=2000*(72*w+b)<=101*p*(72*h+b) for w,p in ((u,7),(v,12)))]
 print('H at threshold',h,'sat',pairs)
for line in open('test.log').read().splitlines()[2:]:
 n,where,method,*rest=line.split()
 n=int(n)
 i={'bottom':4,'center':8}[where]
 def hit(row,q):
  for j,p in ((i,7),(i+2,12)):
   if method=='count':
    if not ((100-q)*p)**4*row[2]<=2000**4*row[j]<=((100+q)*p)**4*row[2]:return False
   else:
    b=0 if method=='raw' else 61
    if not (100-q)*p*(72*row[3]+b)<=2000*(72*row[j+1]+b)<=(100+q)*p*(72*row[3]+b):return False
  return True
 assert [sum(hit(row,q) for row in test if not n or row[0]==n) for q in (25,1)]==list(map(int,rest[-3:-1]))
print('VERIFIED all 48 integer hit counts')
