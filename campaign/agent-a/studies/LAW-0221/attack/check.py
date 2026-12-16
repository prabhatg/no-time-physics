from flint import arb as A, ctx
from z3 import Solver, Ints, Reals, And, Or, If, sat, unsat
ctx.prec=180

def verify(label, *args):
    test=Solver()
    test.add(*args)
    r=test.check()
    print(label,r)
    assert r==unsat

def emit(tag,*args): print(tag,*[v.str(14) for v in args])

p=1/A(3).zeta()
survival=1-9*p/8
excess=2*p-1
emit('Palm mass 1, mass 2, excess, signed total variation',p,p/8,excess,1+2*excess)
emit('2-step survival, loss',survival,1-survival)
assert p>A('.831') and survival<A('.065')
# For a timelike unit gain to destinations with density Lambda, the single-leg
# mean is the future volume O. For nonnegative routing the variance has lower
# bound Z/(Lambda O)−1 where Z=sum_i pi_i sum_j P_ij^2/pi_j.
density=60*A.const_catalan()/(A.pi()**3*A(4).zeta())/p
O=A.pi()/3/5**4
bill=p/(p/8)+(1-p)/p
emit('unit gate volume, density, smallest-fresh routing Z, variance floor',
     O,density,bill,bill/(density*O)-1)
assert bill/(density*O)-1 > 2000
for n in [2,10,1000,10**6]:
    emit('DAG Z lower bound via integral tail n='+str(n),(2*A(n)**2/p).log())
for n in [1,2,3,10]:
    emit('signed total variation floor for distinct vertices at n='+str(n),
         1+2*((n+1)*p-1))
# Sharp signed single-hop solution.
a=p/8
b=p/27
q=excess/2
z=2*((a+q)**2/(p*a)+(b+q)**2/(p*b)+(1-p-a-b)/p+q*q/(a*b))
emit('minimal negative traffic example Z, variance floor',z,z*(1/(density*O)-1))

i,j,k,l=Ints('i j k l')
cond=And(i>0,j>0,k>0,l>0)
for tag,hop in [('smallest',lambda i:If(i==1,2,1)), ('parity',lambda i:1+i%2)]:
    tr=And(cond,j==hop(i),k==hop(j),l==hop(k))
    verify(tag+' two-step survival',tr,(i!=k)!=(i>2))
    verify(tag+' three-step repeat',tr,l!=j)
# Symmetric row-normalized signed transfer. Group 4 denotes all sites above 3.
P,X,Y,W,U,V,Q,R=Reals('P X Y W U V Q R')
verify('no nonnegative reciprocal transfer', P>1/2, X==P, X+Y==1-P,Y>=0)
verify('signed repair margins', P+X+Y+W==1, Q==P-1/2, U==X+Q, V==Y+Q,
       Or(U+V+W!=P,U-Q!=X,V-Q!=Y))
verify('arrival marginal defect', P>1/2, X<=1-P, P-X<2*P-1)
verify('discounted matrix cost', X>=0,Y>=0,U>=0,Y<=1/8,U*U*X<=1/8,U*U*X+Y>1/4)
