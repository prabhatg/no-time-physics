import itertools
from z3 import *
def test(name,*constraints,expect=unsat):
 s=SolverFor('QF_NRA');s.set(timeout=12000);s.add(*constraints);status=s.check();print(name,status);assert status==expect
a,b,c,d,r,s,u,v,w,x,y,z,k,p,q=Reals('a b c d r s u v w x y z k p q')
test('two axes',a!=b,2*a*b+2*b*a+a*a+b*b<=6*a*b)
test('kernel minor',a>=0,c>=0,b>a,b>c,b*b<=a*c)
test('Haar margin',r>=8192,b<=8,r*11*24<=r*9*25+(48*b+3)*27*25)
test('unbounded despite finite beta',b>=0,r==1000*(b+1),r*11*24<=r*9*25+(48*b+3)*27*25)
test('w range',x>=0,x<=4,y>=0,y<=4,Or(48-4*(x+y)+x*y<32,48-4*(x+y)+x*y>48))
test('gauge quartic residual',a*a+b*b==1,2*(1-a)-b*b!=(1-a)**2)
test('center Schur',k*(r-2*s*u+k*s*s)!=k*r-u*u+(k*s-u)**2)
test('Gram', (a*b+c*d)**2>(a*a+c*c)*(b*b+d*d))
test('unique 1-axis probability',a>=0,a<=1,6*a==4,3*a!=2)
test('unique product quartic',a>0,6*a*a==4*a,3*a!=2)
test('alias',a!=b,a*a==b*b,expect=sat)
test('H4 cross sign',x*x+y*y+2*a*x*y==x*x+y*y-2*a*x*y,x*y!=0,a!=0)
test('permuted rival',a>0,b>0,a!=b,a*b==1,expect=sat)
test('eliminate line',u+s*p==k*x,v+s*q==k*y,s*(y*p-x*q)!=x*v-y*u)
test('slope from simultaneous fits',u+s*p==k*x,v+s*q==k*y,u+r*p==a*x,v+r*q==a*y,y*p!=x*q,Or(s!=r,k!=a))
test('current neutral',(a+c)*b-(b+d)*a+((a+c)*d-(b+d)*c)!=0)
test('no faster relay',r>0,s>0,r*a<=s*u,r*b<=s*v,r*(a+b)>s*(u+v))
test('phase covariance',x+v-u+y+w-v!=x+y+w-u)
test('empty angular sector',a>=0,b>=0,a+b>0,b==0,expect=sat)
# Exact support: after choosing an integer reflection plane, every Wilson or corner path
# on the doubled fine lattice fits within a single unit slab, all axes.
for axis in range(4):
 count=0
 for mask in itertools.product([0,1],repeat=4):
  for side in itertools.product(*[([0,2] if bit else [0]) for bit in mask]):
   for order in itertools.permutations([i for i,z in enumerate(mask) if z]):
    pt=list(side);witness=[pt[axis]]
    for j in order:pt[j]=1;witness.append(pt[axis])
    assert pt==list(mask) and max(witness)-min(witness)<=1
    count+=1
 print('flags',axis,count)
