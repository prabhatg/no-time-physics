"""Independent, complete vacuum-move graph search from a specified L=5 seed.
No parent-study code is run.  Edges use positive lexicographic lifts."""
from itertools import combinations, product
from collections import Counter
from math import prod
import sympy as s
from flint import arb,ctx
ctx.prec=160
L=5
V=L**3
axes=range(3)
origins=list(product(range(L),repeat=3))
def shift(x,i,k=1):
    return tuple((a+k*(b==i))%L for b,a in enumerate(x))

def edge(x,y,c=0):
    d=tuple((b-a+L//2)%L-L//2 for a,b in zip(x,y))
    assert max(map(abs,d))==1 and sum(map(abs,d)) in (1,2)
    if d<(0,0,0):
        return y,tuple(-u for u in d),c
    return x,d,c

edges=[]
for x in origins:
    for i in axes:
        for c in range(2):
            edges.append(edge(x,shift(x,i),c))
        for j in range(i+1,3):
            for dz in (-1,1):
                edges.append(edge(x,shift(shift(x,i),j,dz)))
idx={b:i for i,b in enumerate(edges)}
assert len(edges)==len(idx)==12*V

def check(m):
    force,inc=Counter(),Counter()
    for r,z in m.items():
        x,d,c=edges[r]
        y=tuple((a+b)%L for a,b in zip(x,d))
        for i in axes:
            force[x,i]+=d[i]*z
            force[y,i]-=d[i]*z
        inc[x]+=z
        inc[y]+=z
    assert all(v==0 for v in force.values())
    assert all(v%2==0 for v in inc.values())

def generator(x,i,j,t):
    k=3-i-j
    def p(a,b,z=0):return shift(shift(shift(x,i,a),j,b),k,z)
    weights={}
    def put(a,b,v,c=0):
        key=idx[edge(a,b,c)]
        assert key not in weights
        weights[key]=2*v
    if t in (0,1):
        for a in (0,1):
            put(p(a,0),p(a,1),1,t)
            put(p(0,a),p(1,a),1,t)
            put(p(0,a),p(1,1-a),-1)
    else:
        for z in (-1,0,1):
            v=1 if z else -2
            put(p(0,0,z),p(1,1,z),v)
            put(p(0,1,z),p(1,0,z),-v)
            if z:
                for a,b in product(range(2),repeat=2):
                    sign=1 if a==b else -1
                    for c in [0,1]:put(p(a,b,z),p(a,b),sign,c)
                    put(p(a,b,z),p(a,1-b),-sign)
                    put(p(a,b,z),p(1-a,b),-sign)
    check(weights)
    assert sum(v*v for v in weights.values())==(176 if t==2 else 24)
    return weights

moves=[]
for x in origins:
    for i,j in combinations(axes,2):
        for t in range(3):
            w=generator(x,i,j,t)
            for sign in [-1,1]:
                moves.append(((x,i,j,t,sign),[(r,sign*z) for r,z in w.items()]))
assert len(moves)==18*V

def seed(offset):
    m=[4]*len(edges)
    for a in range(L):
        for z,sgn in ((a,1),(offset-a,-1)):
            x=(a,0,z%L)
            m[idx[edge(x,shift(shift(x,0),2,sgn))]]=2
    assert m.count(2)==2*L
    return tuple(m)

def component(initial,verbose=False):
    states=[initial]
    arrows=Counter()
    for p,m in enumerate(states):
        check(dict(enumerate(m)))
        for name,w in moves:
            if any(abs(m[r]+z)>4 for r,z in w):continue
            n=list(m)
            for r,z in w:n[r]+=z
            n=tuple(n)
            if n not in states:states.append(n)
            q=states.index(n)
            arrows[p,q]+=1
            if verbose:print('state',p,'to',q,'at origin, axes, type, sign',name)
    assert arrows==Counter({(0,1):1,(0,2):1,(1,0):1,(2,0):1})
    return states,arrows

print('sites',V,'links',len(edges),'signed shifts per state',len(moves))
states,arrows=component(seed(1),True)
for offset in range(L):
    if offset!=1:component(seed(offset))
print('all relative offsets passed',L)
energies=[sum(z*z for z in m)//2 for m in states]
assert energies==[11940,11928,11928]
print('electric diagonals in J',energies)
# For z-axis momentum, record the exact coefficients of each layer phase
# and the integrated phase on every z-crossing segment (also the seam).
def probe(m):
    P=Counter()
    for (x,d,c),v in zip(edges,m):
        lo=(x[2]+min(d[2],0))%L
        for name,g in [('P',d[0]**2-d[1]**2),('C',2*d[0]*d[1])]:
            P[name,abs(d[2]),lo]+=g*v
    return P
a,b,c=map(probe,states)
assert b==c
b.subtract(a)
delta={r:z for r,z in b.items() if z}
print('move readout change (mode, segment height, layer)',delta)
assert delta=={('P',0,0):-2,('P',0,1):-2,('P',1,0):4}
J,h=s.symbols('J h',positive=True)
H=s.diag(*[J*(u-min(energies)) for u in energies])-s.Matrix(3,3,lambda i,j:h*arrows[i,j])
D=s.sqrt(36*J**2+2*h**2)
vals=[6*J-D,s.Integer(0),6*J+D]
Id=s.eye(3)
projectors=[]
for v in vals:
    Q=prod([(H-u*Id)/(v-u) for u in vals if u!=v])
    assert s.simplify(H*Q-v*Q)==s.zeros(3)
    assert s.simplify(s.trace(Q))==1
    projectors.append(Q)
Q0,Qd,Qb=projectors
B=s.diag(0,1,1)
dark=s.simplify(s.trace(Q0*B*Qd*B))
bright=s.simplify(s.trace(Q0*B*Qb*B))
assert dark==0 and s.simplify(bright-h**2/(2*D**2))==0
print('H minus 11928 J I',H)
print('relative levels',vals)
print('dark and bright weights per squared record change',dark,bright)
u=arb.pi()/L
for ratio in [1,4,16]:
    f=(arb(36)+2*ratio**2).sqrt()
    wt=8*ratio**2/(f*f*V)*(u.cos()-u.sin()/u)**2
    assert wt>0
    print('h/J',ratio,'dark gap/J',(f-6).str(15),'bright gap/J',(2*f).str(15),'P weight',wt.str(15))
# Resolve the two parallel copies at the bottom x edge.
r0,r1=[idx[edge((0,0,0),(1,0,0),c)] for c in [0,1]]
R=s.diag(*[s.Rational(m[r1]-m[r0],2) for m in states])
assert R==s.diag(0,1,-1)
assert s.simplify(s.trace(Q0*R*Qb*R))==0
assert s.simplify(s.trace(Q0*R*Qd*R)-(1+6*J/D)/2)==0
print('copy contrast detects only dark gap with weight (1+6J/D)/2')
