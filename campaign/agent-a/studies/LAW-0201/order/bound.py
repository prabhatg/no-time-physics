from flint import arb as A,ctx
from z3 import Reals,SolverFor,sat,unsat

from itertools import combinations_with_replacement
from math import prod,factorial
from collections import Counter
ctx.prec=144
def enclose(a,n=10**9):
    u=int((a*n).floor().unique_fmpz())
    return u,u+1
def solve(label,*conditions,expect=unsat):
    s=SolverFor('QF_NRA')
    s.add(*conditions)
    r=s.check()
    assert r==expect
    print(label,r)
u,v,w,x,y,b,t=Reals('u v w x y b t')
# Induction on DAG. b bounds off-diagonal amplitudes, u bounds indirect only.
solve('indirect amplitude',5120*b==3,u>=0,u<=138*b*b,100*u>9*b)
solve('attenuation at two incomparable children',u*u+v*v<=1,u*u==1,v*v==1)
solve('rotation',u*u+v*v==1,(x*u-y*v)**2+(x*v+y*u)**2!=x*x+y*y)
solve('independent energy budgets',v!=w,t>0,u>=t,u*v==(u-t)*v+t*w)
solve('degenerate split',v==w,t>0,u>=t,u*v!=(u-t)*v+t*w)
solve('lost cover',5120*b==3,w==0,x==0,x*x==w*b*b,expect=sat)
solve('two-path beat blind',x*x+y*y==1,x==1,y!=0)
N=300000000
p=A(9)/40960000
r=p*81/10000
fn=2**15*(1-p/2)**N
fp=(1+7*r)**N/8**16
total=2*sum(n*(n-1) for n in (128,256,512,1024))
err=total*(fn+fp)
assert err<A(1)/20
print('ordered hypotheses',total,'error 1e-12',*enclose(err,10**12))
tau=A.pi()/8
def band(i):
    return (3*(2+tau.cosh())/(2+(A.pi()*i/32).cos())-2).acosh()**2/tau**2-1
f=[band(i) for i in range(33)]
assert f[0].contains(0) and all(x>0 for x in f[1:])
# p=(1,0,0)
a=tau*(1+f[4]).sqrt()
q0=A(3)/6400
prob=lambda z: (1+q0*q0-2*q0*z.sin())/4
diff=prob(tau)-prob(a)
assert diff>0
num=int((20/diff**2).floor().unique_fmpz())+1
assert num*diff**2>20
print('single cover 1e-9 ticks, x1, beat phase, p_gap, sufficient N')
print(*enclose(a/tau),*enclose(a-tau),*enclose(diff),num)
weights=[]
for seq in combinations_with_replacement(range(33),3):
    m=6*prod(1 if i in (0,32) else 2 for i in seq)//prod(factorial(y) for y in Counter(seq).values())
    x=(1+sum(f[i] for i in seq)).sqrt()
    weights.append((m,x))
assert sum(m for m,x in weights)==64**3
W=sum(m/x for m,x in weights)
C=[A(0)]*61
S=[A(0)]*61
for m,x in weights:
    y=m/x/W
    z=tau*x
    for k in range(1,61):
        s,c=(z*k).sin_cos()
        C[k]+=y*c
        S[k]-=y*s
assert all((abs(u)>0 and abs(v)>0) for u,v in zip(C[1:],S[1:]))
print('normalized band sum minima, 1e-9 ticks, |Re|, |Im|, |Im square|')
print(*enclose(min(map(abs,C[1:]))), *enclose(min(map(abs,S[1:]))),
      *enclose(min(abs(2*u*v) for u,v in zip(C[1:],S[1:]))))
# Shuttered unequal paths on the fixed histories. One flat-link witness per history.
b=A(3)/5120
null,rest,rounded=[A(16)/25*b**4*(1+b*b+2*b*z.cos()) for z in [A(0),tau,a]]
assert null>rest>rounded>0
gap=min(null-rest,rest-rounded)
trials=int((80*null/gap**2).floor().unique_fmpz())+1
assert trials*gap**2>80*null
print('height, rest, rounded, 1e-20 ticks, sufficient N')
print(*enclose(null,10**20),*enclose(rest,10**20),*enclose(rounded,10**20),trials)
