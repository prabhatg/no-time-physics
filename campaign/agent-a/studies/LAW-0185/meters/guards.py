import z3 as Z
from fractions import Fraction as Q
from itertools import product
def test(name,*terms,expect=Z.unsat):
    s=Z.SolverFor('QF_NRA');s.set(timeout=6000);s.add(*terms)
    v=s.check()
    print(name,v)
    assert v==expect
x,y,z,v,w,u,r,t,c,s,n=Z.Reals('x y z v w u r t c s n')
legal=[x>z,y>z,z>0]
test('denominator',*legal,x*y<=z*z)
test('strict derivative',*legal,2*z*(x-z)*(y-z)*(3*x*y-z*z)<=0)
test('length positive',*legal,(x-z)*(y-z)<=0)
test('boundary equal age',x>0,z==x,z*z*(3*x-z)!=x*x*(x+z))
test('declared height anisotropy',x>0,y>0,x*y==1,x!=y,x+y<=2)
test('same area different height',x==4,y==1,u==v,u>0,x*y==u*v,x+y!=u+v,expect=Z.sat)
test('boost identity',c*c-s*s==1,(c*t+s*x)**2-(s*t+c*x)**2!=t*t-x*x)
test('pairwise order bound',x>=0,x<=n,y>=0,y<=n,z<=x,z<=y,z>=x+y-n,z>=0,
     Z.Or(n-x-y+z<0,x-z<0,y-z<0))
test('empty overlap allowed',x>0,x<n,y>0,y<n,z==0,z>=x+y-n,expect=Z.sat)
test('saturated overlap allowed',x>0,x<n,y>x,y<n,z==x,z>=x+y-n,expect=Z.sat)
test('one exposure ambiguous',x==y,x>0,z>0,w>0,w<z,z<x,
     w*(x-z)**2!=z*(x-w)**2,expect=Z.sat)
test('reversal balance',v>0,w>0,x>0,y>0,v*x==w*y,v*x*y*x!=w*y*x*y)
# Equilibrium Markov chain with a noisy low-entropy preparation challenge
pi=[Q(2,3),Q(1,3)]
M=[[Q(3,4),Q(1,4)],[Q(1,2),Q(1,2)]]
def prob(p,v):
    y=v[p[0]]
    for a,b in zip(p,p[1:]):y*=M[a][b]
    return y
for v in [pi,[Q(1),Q(0)]]:
    tot=sum(abs(prob(p,v)-prob(p[::-1],v)) for p in product(range(2),repeat=8))/2
    assert (v==pi)==(tot==0)
    print('8-step records, initial',str(v[0]),'total variation against reverse',str(tot))
