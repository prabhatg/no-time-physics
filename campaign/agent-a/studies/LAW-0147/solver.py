import z3 as z
from collections import Counter
from itertools import product
import csv
assert z.get_version_string()=='4.15.4'
qs=open('queries.smt2','w');logs=open('expected.log','w');count=Counter()
def test(title,*conditions,sat=False):
    s=z.Solver();s.set(timeout=15000);s.add(*conditions)
    print('; '+title+'\n(reset)\n'+s.sexpr()+'(check-sat)',file=qs)
    r=s.check();print(r,file=logs);count[str(r)]+=1
    assert str(r)==('sat' if sat else 'unsat'),(title,r)
    if sat:
        m=s.model()
        print(title,r,' '.join(sorted(str(i)+'='+str(m[i]) for i in m)))
    elif not title.startswith('invert'):print(title,r)
l,q,c=z.Ints('l q c')
bc,bl,br=3*(q+c),3*(l+q),3*(l+c)
bounds=z.And(l>=0,l<=6,q>=0,q<=4,c>=0,c<=4)
for i,j,k in product(range(7),range(5),range(5)):
    test('invert %d %d %d'%(i,j,k),bounds,bc==3*(j+k),bl==3*(i+j),br==3*(i+k),z.Or(l!=i,q!=j,c!=k))
for i in range(7):
    for j in range(5):
        test('predict %d %d'%(i,j),bounds,l==i,q==c,bl==3*(i+j),z.Or(br!=bl,bc!=6*j))
test('hidden conjugate',bounds,l==6,bl==27,c!=q,bc!=18,sat=True)
test('calorimetry degeneracy',bounds,l+q+c==12,bc!=18,sat=True)
test('relative ambiguity',bounds,bc==bl,bc==br,bc!=0,sat=True)
test('dark axis',bounds,q==c,bl==21,l==4,bc!=18)
for row in csv.DictReader(open('components0111.csv')):
    if row['contained_in']:continue
    i,j,k=[int(row[v]) for v in ['L','Q','Qc']]
    test('chart '+row['chart'],bounds,l<=i,q<=j,c<=k,l+q+c>7)
x,y,t,r,b=z.Reals('x y t r b')
test('mixed compensation',x!=0,y!=0,t+x*y==0,sat=True)
test('mixed geometry',x!=0,y!=0,t+x*y==0,2*x*y==0)
test('polar compensator',x!=0,x*y==-1,y==0)
test('uniform limit impossible',x>0,x<1/100,x*y==-1,y>=-100)
test('lepton singular',b*r==0,b!=0,r!=0)
test('joint decreased rank',b==0,r!=0,b*r==0,sat=True)
test('ghost rank',x==0,y==0,t==0,x*y!=0)
test('twist control',x==1,y==1,27*y**6*(2*x**3+27)==16*(9-2*x**3)**3)
test('singular fiber',2*x**3+1==0,x<0,sat=True)
test('first effect fixed point unique',16*x==9*y,4*y==x,z.Or(x!=0,y!=0))
test('alternative polarization',x==z.Q(5,22),y==z.Q(7,22),x+y==z.Q(6,11),16*x>=9*y,4*y>=x,sat=True)
test('unphysical extreme',x==z.Q(1,10),y==z.Q(6,11)-x,16*x>=9*y)
test('conditional switch',x==z.Q(3,11),y*(1+x)==2*x,y!=z.Q(3,7))
test('window failure',bounds,l==4,q==3,c==3,bc==bl)
test('no uncommitted success',bounds,l+q+c==14,q<4)
test("gain separation",t>=0,11*t<1,20*3*(1+t)>=8*9*(1-t))
test("gain collision",11*t==1,5*(1+t)==6*(1-t),sat=True)
for a,b in ((3,11),(9,29)):
    test("effect range %d"%b,x>=0,y>=0,b*(x+y)==2*a,z.Or(b*x>2*a,b*y>2*a))
print('count',count)
