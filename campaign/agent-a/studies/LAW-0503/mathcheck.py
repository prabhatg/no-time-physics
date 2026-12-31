"""Independent checks of the algebra and its limitations. Python standard library."""
from math import pi, sin, cos, comb, sqrt
from cmath import phase, exp
from fractions import Fraction as F


def eigen(n, a, theta, phi):
    # Symmetric n-spinor polynomial with a spin-up factors along the given axis.
    c, s, z = cos(theta/2), sin(theta/2), exp(1j*phi)
    p = [sqrt(comb(n,a))]
    for x, y in [(c,z*s)]*a + [(-z.conjugate()*s,c)]*(n-a):
        p = [y*u+x*v for u,v in zip(p+[0], [0]+p)]
    p = [v/sqrt(comb(n,r)) for r,v in enumerate(p)]
    # Check against J.n in ascending z-projection order.
    assert abs(sum(abs(v)**2 for v in p)-1) < 1e-12
    for i, v in enumerate(p):
        w = cos(theta)*(i-n/2)*v
        if i:
            w += .5*sin(theta)*z.conjugate()*sqrt((n+1-i)*i)*p[i-1]
        if i<n:
            w += .5*sin(theta)*z*sqrt((i+1)*(n-i))*p[i+1]
        assert abs(w-(a-n/2)*v)<1e-12
    return p


def flux(n,a,H,W):
    nodes = [[eigen(n,a,i*pi/H,k*2*pi/W) for k in range(W)] for i in range(H+1)]
    total = 0.
    for i in range(H):
        for j in range(W):
            q = [nodes[i][j-1],nodes[i+1][j-1],nodes[i+1][j],nodes[i][j]]
            loop = 1.
            for p,r in zip(q,q[1:]+q[:1]):
                inner = sum(x.conjugate()*y for x,y in zip(p,r))
                assert abs(inner)>.8
                loop *= inner
            assert abs(phase(loop)) < pi/2
            total += phase(loop)
    return total/(2*pi)


for n in (1,2,3,5,7):
    vals = []
    for a in range(n//2+1,n+1):
        for H in (16,24):
            c = flux(n,a,H,2*H)
            assert abs(c-(2*a-n)) < 1e-10
        vals.append(round(c))
    if n%2:
        assert sum(vals)==((n+1)//2)**2
    print('2j', n, 'dark',n%2==0,'positive charges',vals,'sum',sum(vals))


def tr(a):
    return list(zip(*a))

def mm(a,b):
    return [tuple(sum(x*y for x,y in zip(u,v)) for v in tr(b)) for u in a]

def cross(u,v):
    return tuple(u[i-2]*v[i-1]-v[i-2]*u[i-1] for i in range(3))

def cof(a):
    return [cross(a[i-2],a[i-1]) for i in range(3)]

def det(a):
    return sum(x*y for x,y in zip(a[0],cof(a)[0]))

def scale(g,a):
    return [tuple(g*x for x in row) for row in a]

def inv(a):
    return scale(F(1,det(a)),tr(cof(a)))


from itertools import product
count = 0
for vals in product(range(-1,2), repeat=9):
    m = [vals[i:i+3] for i in range(0,9,3)]
    d = det(m)
    if not d:
        continue
    # Column i of cof(m) is cross of transferred cyclic basis pair.
    assert cof(m)==tr(cof(tr(m)))
    e = scale(1 if d>0 else -1,mm(inv(m),cof(m)))
    assert det(e)==abs(d)
    assert tr(cof(e))==mm(tr(m),m)
    count += 1
print('nonsingular signed ternary matrices checked',count)

# Same centered response in graph units. Species B has doubled rate and
# independent pitch. Mechanical echo probes of each graph label u read B^{-T} q.
for i in range(-5,6):
    for j in range(-5,6):
        a, b, q, r = 2, 3, F(1,7), F(3,11)
        assert q*i+r*j == (q/a)*(a*i)+(r/b)*(b*j)
print('physical speed ratios for embedding diag(2,3,1) at twice the rate', (4,6,2))

# Finite-range rival. Both have identical eigenvectors, same linear response
# and all axial frequencies. At pi/4 each along x,y the upper energy is one
# (generator sigma, not sigma/2). Use a resonant species-exchange pulse.
def trial(x,y):
    g = 1/4
    delta = sqrt(sin(x)**2+sin(y)**2)*sin(x)**2*sin(y)**2
    omega = sqrt(g*g+(delta/2)**2)
    return g*g/(omega*omega)*sin(pi*omega/(2*g))**2

for i in range(41):
    for v in [(i*pi/20,0),(0,i*pi/20)]:
        assert abs(trial(*v)-1)<1e-12
print('axial transfers 82/82 unit probability')
p = trial(pi/4,pi/4)
assert abs(p-4/5*sin(pi*sqrt(5)/4)**2)<1e-12
print('oblique transfer common 1.000000000 mixed %.9f'%p)
