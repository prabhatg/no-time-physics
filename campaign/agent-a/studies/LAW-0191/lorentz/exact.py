"""Exact Laurent polynomial determinant of Q on a saturated-path diamond."""
from sympy import Matrix,symbols,eye,expand
from itertools import permutations
from math import prod
x,y,z,l=symbols("x y z l")
A=Matrix([[1,-x,-x,-y*(1+z)],[0,1,0,-x],[0,0,1,-x*z],[0,0,0,1]])
Q=A.subs(z,1/z).T*A+l*eye(4)
target=l*(x*x+(1+l)*y)**2
# by minors and independently by direct permutation
for method in ('laplace','permutation'):
    q=0
    if method=='laplace':
        q=Q.det(method='laplace')
    else:
        for f in permutations(range(4)):
            sign=(-1)**sum(f[i]>f[j] for i in range(4) for j in range(i+1,4))
            q+=sign*prod(Q[i,f[i]] for i in range(4))
    q=expand(q)
    assert expand(q-q.subs(z,1)-target*(z+1/z-2))==0
    assert expand(q.subs(l,0)-1)==0
    print(method,'exact diamond factor PASS')
# Full rank identity on free 2-site kernel with a real edge.
D=Matrix([[1,-x],[0,1]])
G=D.inv()
assert D.T*(G-G.T)*D==D.T-D
print('two-site commutator PASS')
from z3 import Solver,Reals,Ints,unsat,sat
def reject(name,*args,want=unsat):
    s=Solver()
    s.add(*args)
    s.set(timeout=5000)
    r=s.check()
    print(name,r)
    assert r==want
i,j,k,h=Ints("i j k h")
reject("offsite bubble",i<=j,j<=i,i!=j)
reject("contact loop",i<=j,j<i)
reject("exchange loop",i<=j,j<k,k<=h,h<i)
x,y,t,l,z,u,v,w=Reals("x y t l z u v w")
reject("diamond sign",l>=0,t==x*x+(1+l)*y,l*t*t<0)
reject("diamond cancellation",l>0,x>0,y<0,x*x+(1+l)*y==0,want=sat)
# epsilon=1/8, x=r/8, y=-61r/1024. No tuned cancellation for 0<r<1.
reject("N512 diamond",l>=0,u>0,u<1,x==u/8,y==-61*u/1024,x*x+(1+l)*y>=0)
reject("fixed drive",x!=0,y==0,t==y-x,t==0)
# imaginary part of (S+iK)*(S-iK)^*
reject("state scaling", (v+t)*(u-w)-(u+w)*(v-t)!=2*(t*u-v*w))
reject("off-cone K=0", t==0,w==0,(v+t)*(u-w)-(u+w)*(v-t)!=0)
