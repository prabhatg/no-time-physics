"""All descending line extensions, with no charge bound supplied."""
import z3 as z
print('Z3',z.get_version_string())
def test(label,status,*args):
 s=z.Solver();s.set(timeout=30000);s.add(*args)
 r=s.check();print(label,r)
 assert r==status
a,b=z.Ints('a b')
base=[a>0,b>0,b*(2*a-b)<=6,a*(2*b-a)<=6]
test('outside box',z.unsat,*base,z.Or(a>3,b>3))
pairs=[(i,j) for i in range(1,4) for j in range(1,4) if j*(2*i-j)<=6 and i*(2*j-i)<=6]
for i,j in pairs:
 print('L',-i,j,'gap',18-3*j*(2*i-j),18-3*i*(2*j-i),'descent',(i+j)%3==0,'slope sign',(j>i)-(j<i))
 test('budget',z.sat,*base,a==i,b==j)
test('no descending jump',z.unsat,*base,(a+b)%3==0,a>=2,b>=2)
test('only slope-negative orientation',z.unsat,*base,(a+b)%3==0,a>b,z.Or(a!=2,b!=1))
# Canonical charged hidden pair in a single conjugate fundamental and antifundamental.
# D-flat forces equal rank-one projectors. F fixes inner product to zero.
x,y,t=z.Reals('normU normV normInnerSquared')
test('F and trace D2',z.unsat,x>=0,y>=0,x+y>0,x*x+y*y==2*t,t==0)
test('D alone',z.sat,x==1,y==1,t==1,x*x+y*y==2*t)
# No scalar normal linear relation
r,s=z.Reals('weak defect')
test('joint normals',z.unsat,r*(-770160537941)==0,-167660775508*r+s==0,z.Or(r!=0,s!=0))
# Field EOM from off-diagonal pair with optional diagonal mass delta
A,B,C,J,K,D,E,F=z.Reals('T1 T2 bar1 source1 source2 diag bar2 off')
# take off-diagonal entries 2,3, right rows/cols as in the audit
eq=[J+2*E==0,3*C+D*E==0,K+3*B==0,2*A+D*B==0]
test('induced source identity',z.unsat,*eq,z.Or(6*A!=D*K,6*C!=D*J))
test('missing diagonal',z.unsat,*eq,D==0,z.Or(A!=0,C!=0))
test('restored exchange',z.sat,*eq,D==1,K==1,J==1,A!=0,C!=0)
