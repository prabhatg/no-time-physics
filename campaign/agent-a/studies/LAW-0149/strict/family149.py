"""Exact eight-shape polynomial family at 0111. Requires LAW-0147 audit modules."""
from sympy import QQ
from sympy.polys.rings import ring
from ambient import Model, char, add, mon, join
from obstruction import cech, mul
from variation import Base

R, X, Y, S, T, b, c, h, k = ring("X,Y,S,T,b,c,h,k", QQ)
M = Model((0, 1, h, k))
for i, row, p, q, e in [(0,10,X,S,b), (4,11,Y,T,c)]:
    # In the sheared coordinates the old second variable is z1-e*z0.
    # Assign each cubic term to a linear Euler coordinate times a quadric.
    for j, quad, w in [
        (i, mon(i,i), -e**3), (i, mon(i+1,i+1), -3*e),
        (i+1, mon(i,i), 3*e**2), (i, mon(i+2,i+3), p-e*q),
        (i+1, mon(i+2,i+3), q),
    ]:
        M.D.append((j+2,row,0,quad,w))
        M.eq[1 << (row-10)].append((join(quad,mon(j)),w))

# Verify the equations and Euler identities symbolically in the sheared chart.
P, *z = ring("z0,z1,z2,z3,z4,z5,z6,z7", R)
def polynomial(terms):
    out = P.zero
    for exponent, coeff in terms:
        out += P.term_new(exponent, R(coeff))
    return out

x = z.copy()
x[1] -= z[0]*b
x[5] -= z[4]*c
assert polynomial(M.eq[4]) == (x[1]+x[0]*b)*(x[5]+x[4]*c)+x[2]*x[6]*h+x[3]*x[7]*k
for i, bit, p, q in [(0,1,X,S), (4,2,Y,T)]:
    assert polynomial(M.eq[bit]) == (sum(t**3 for t in x[i:i+4]) +
                                     (x[i]*p+x[i+1]*q)*x[i+2]*x[i+3])
for row, bit, starts in [(10,1,[2]), (11,2,[6]), (12,4,[2,6])]:
    for start in starts:
        assert polynomial(M.eq[bit]) == polynomial(
            (join(m, mon(j-2)),w) for j,r,_,m,w in M.D if r == row and start <= j < start+4)

def xx(*indices):
    return tuple(-1-int(q in indices) for q in range(4))

K, N, L = 1+8*c**3, 1-c**3, 3*c**2
D = T*N-(Y-c*T)*L
seed = {}
for i,j,m in [(2,3,h), (3,2,-k)]:
    seed[10,11,5,xx(0,1,j)+mon(1,i)[:4]] = m*K
    for dest,idx,coeff in [(7,i,-N), (6,i,L), (i+6,j,D)]:
        seed[10,dest,1,xx(0,j)+mon(idx)[:4]] = m*coeff
a = {}
for u,w in seed.items():
    assert not char(u)
    add(a, M.transfer(u, True), w)
assert all(not char(u[:4]) for u in a)
residual = cech(a)
add(residual, M.delta(a))
assert not residual and not mul(a,a)
order = [0,2,3,4,5,10,1,6,7,8,9,11,12]
assert all(order.index(i) < order.index(j) for i,j,*_ in M.D)
assert all(order.index(u[0]) < order.index(u[1]) for u in a)
print('Euler rows and equations checked. Seed',len(seed),'cochain',len(a),
      'differential and square zero, strictly triangular')
origin = {}
for u,w in a.items():
    value = w(0,0,0,0,0,0,1,1)
    if value:
        origin[u] = value
reference = Base('0111')
assert origin == reference.A[16]
print('Origin equals a16 on cochains, length', len(origin))

def xs(*indices):
    return tuple(-1-indices.count(q) for q in range(4))

H, U, V = 1+8*b**3, X+2*S*b, S+2*S*b**3-3*X*b**2
others = {}
for i in [0,1]:
    s = {(10,1,7,xs(i,*q)+(-1,)*4):w for q,w in
         [((2,3),H), ((0,0),-U), ((1,1),-V)]}
    s[10,8,1,xs(i,2)+mon(0)[:4]] = L*k*H
    s[10,9,1,xs(i,3)+mon(0)[:4]] = -L*h*H
    s[3,12,0,mon(4)] = L*h*k*H*(U if i else -3*S*b**2)
    if not i:
        s[2,12,0,mon(4)] = L*S*h*k*H*(b**3-1)
    others[12+i] = s
s = {(10,11,5,xs(0,*q)+mon(2,3)[:4]):h*K*w for q,w in
     [((2,3),H), ((0,0),-U), ((1,1),-V)]}
s[10,11,5,xs(0,1,2)+mon(1,3)[:4]] = K*V
s[10,6,1,xs(0,2)+mon(3)[:4]] = L*V
s[10,7,1,xs(0,2)+mon(3)[:4]] = -N*V
s[10,9,1,xs(0,2)+mon(2)[:4]] = V*D-h*k*H*K
s[10,8,1,xs(0,3)+mon(3)[:4]] = -h**2*H*K
others[17] = s
def forward(v):
    return all(u[0] in [0,2,3,4,5,10] and u[1] in [1,6,7,8,9,11,12] for u in v)
assert forward(a)
for i,s in others.items():
    w = {}
    for u,f in s.items():
        add(w,M.transfer(u,True),f)
    print(i,len(w))
    assert forward(w)
    assert all(not char(u[:4]) for u in w)
    r = cech(w)
    add(r,M.delta(w))
    assert not r
    origin = {u:f(0,0,0,0,0,0,1,1) for u,f in w.items() if f(0,0,0,0,0,0,1,1)}
    assert origin == reference.A[i]
    add(a,w)
assert all(u[0] in [0,2,3,4,5,10] and u[1] in [1,6,7,8,9,11,12] for u in a)
assert not mul(a,a)
print('Balanced 12,13,16,17 family verified')
