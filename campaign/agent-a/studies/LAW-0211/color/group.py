# Exact complex numbers a+b omega in integer pairs.
from itertools import product
from functools import reduce
from math import comb
from collections import Counter
def add(x,y):
    a,b=x;c,d=y
    return a+c,b+d
def mul(x,y):
    a,b=x;c,d=y
    return a*c-b*d,a*d+b*c-b*d
def conj(x):return x[0]-x[1],-x[1]
def scale(n,x):return n*x[0],n*x[1]
def total(a):return reduce(add,a,(0,0))
def w(n):return [(1,0),(0,1),(-1,-1)][n%3]
G=list(product(range(3),repeat=3))
def compose(g,h):
    a,b,c=g;u,v,t=h
    return (a+u)%3,(b+v)%3,(c+t-b*u)%3
def on(g,i):
    a,b,c=g
    return (i+b)%3,(c+(i+b)*a)%3
for g,h in product(G,repeat=2):
    for i in range(3):
        j,d=on(h,i)
        l,e=on(g,j)
        assert on(compose(g,h),i)==(l,(d+e)%3)
def times(x,y):return [mul(a,b) for a,b in zip(x,y)]
def plus(*xs):return [total(a) for a in zip(*xs)]
I=['%d%d'%(u,v) for u,v in product(range(3),repeat=2)]
ir={label:[w(int(label[0])*a+int(label[1])*b) for a,b,c in G] for label in I}
ir['T']=[total(w(e) for i in range(3) for j,e in [on(g,i)] if j==i) for g in G]
ir['A']=[conj(x) for x in ir['T']]
def parts(x):
    out={}
    for key,f in ir.items():
        a,b=total(mul(conj(k),u) for k,u in zip(f,x))
        assert b==0 and a%27==0 and a>=0
        if a:out[key]=a//27
    assert sum(n*ir[k][0][0] for k,n in out.items())==x[0][0]
    return out
for k,u in ir.items():assert parts(u)=={k:1}
assert sum(u[0][0]**2 for u in ir.values())==27
# check exterior powers via character polynomial
S=[ir[k] for k in ['00','T','A','00']]
for g,f,s,d in zip(G,S[1],S[2],S[3]):
    tr2=ir['T'][G.index(compose(g,g))]
    tr3=ir['T'][G.index(compose(compose(g,g),g))]
    assert add(mul(f,f),scale(-1,tr2))==scale(2,s)
    assert total([mul(f,mul(f,f)),scale(-3,mul(f,tr2)),scale(2,tr3)])==scale(6,d)
T=[plus(*(times(S[i],S[n-i]) for i in range(4) if 0<=n-i<4)) for n in range(7)]
for n,r in enumerate(T):assert r[0]==(comb(6,n),0)
print('order 27, eleven irreps, two-spin decomposition')
for n,r in enumerate(T):print(n,parts(r))
for name,inrep,outrep in [('screen',S,S),('erase',T,T)]:
    maps=[]
    for ext in ['T','A']:
        xi=ir[ext] if name=='erase' else ir['00']
        xo=ir[ext] if name=='screen' else ir['00']
        targets=[parts(times(xo,r)) for r in outrep]
        moves=[]
        for n,r in enumerate(inrep):
            for label in parts(times(xi,r)):
                m=min((m for m,t in enumerate(targets) if label in t),key=lambda m:abs(m-n))
                moves.append((n,label,m,m-n))
                assert abs(m-n)<=2
        maps.append(moves)
        print(name,ext,'(in,irrep,out,shift)',moves)
    shifts=Counter(a[-1]+b[-1] for a,b in product(*maps))
    print(name,'pair shift counts',sorted(shifts.items()))
    assert set(shifts)<=set([-3,0,3])
