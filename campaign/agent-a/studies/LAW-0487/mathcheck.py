"""Independent LAW-0487 audit. No dependencies outside the Python standard library."""
import cmath
from math import pi, sqrt, sin, cos

def selfenergy(z):
    # analytic square roots asymptotic to z in the upper half plane
    def f(a):
        return cmath.sqrt(z-sqrt(a))*cmath.sqrt(z+sqrt(a))
    return (z-f(6)*f(4)/f(2))/2

def solve(mat, rhs):
    n = len(rhs)
    a = [row + [r] for row,r in zip(mat,rhs)]
    for j in range(n):
        k = max(range(j,n),key=lambda i: abs(a[i][j]))
        a[j],a[k] = a[k],a[j]
        assert abs(a[j][j])>1e-12
        a[j] = [x/a[j][j] for x in a[j]]
        for i in range(n):
            if i != j:
                a[i] = [x-a[i][j]*y for x,y in zip(a[i],a[j])]
    return [row[-1] for row in a]

def reflect(x, sigma, a, b, carrier):
    # order indices (cursor A,cursor B,carrier)
    m = [[0.0]*8 for _ in range(8)]
    for j in range(8):
        m[j][j] = x - (sigma if j<2 else 0)
        m[j^4^a][j] -= 1
        m[j^2][j] -= (-1)**(b*(j%2))
    src = [int(j==carrier) for j in range(8)]
    v = solve(m,src)
    return [src[i]+2j*sigma.imag*v[i] for i in range(2)]

def check(x, s):
    r = []
    for a in (0,1):
        for b in (0,1):
            for c in (0,1):
                out = reflect(x,s,a,b,c)
                assert abs(out[1-c])<1.e-10
                assert abs(abs(out[c])-1)<1.e-10
                r.append(out[c])
    assert max(abs(y-r[0]) for y in r[:6])<1.e-10
    assert abs(r[6]-r[7])<1.e-10
    return abs(r[0]+r[-1])/2

points = [s*sqrt(x) for s in (-1,1) for lo in (0,4)
          for x in (lo+(i+.5)/64 for i in range(128))]
for x in points:
    assert selfenergy(x).imag<0
assert max(check(x,selfenergy(x)) for x in points)<1.e-10
print("engineered load passed",len(points),"frequencies x 8 basis inputs")
for x in (.2,.1,.05):
    print("energy %.2f wide %.8e uniform %.8e"%(x,check(x,-2j),check(x,(x-1j*sqrt(30-x*x))/3)))

# Independent Stieltjes integral against the proposed bath density using
# analytic changes of variable at all square-root edges.
def integrate(n):
    z = .7+.6j
    mass = transform = 0
    for i in range(n):
        t = (i+.5)*pi/(2*n)
        for u,dx in [(sqrt(2)*sin(t),sqrt(2)*cos(t)),
                     (sqrt(4+2*sin(t)**2),2*sin(t)*cos(t)/sqrt(4+2*sin(t)**2))]:
            for x in (-u,u):
                w = sqrt(abs((x*x-6)*(x*x-4)/(x*x-2)))*dx/(4*n)
                mass += w
                transform += w/(z-x)
    assert abs(mass-2)<1.e-9
    assert abs(transform-selfenergy(z))<1.e-9
    print("quadrature",n,"mass %.8f"%mass,"Stieltjes transform agrees to 1e-9")
for n in [48,192,768]:
    integrate(n)
