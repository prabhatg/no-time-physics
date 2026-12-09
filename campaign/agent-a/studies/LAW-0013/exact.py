"""Exact analytic predictor certificate for the double-bath-mix third-return witness."""
import sympy as sp

z=sp.symbols("z",nonzero=True)
u=sp.sqrt(2)/2


def occupied_pair(i,j):
    gate=sp.eye(3)
    gate[i,i]=gate[j,j]=u
    gate[i,j]=gate[j,i]=-sp.I*u
    gate[3-i-j,3-i-j]=z
    return gate


M=sp.diag(u,u,1)*occupied_pair(1,2)**2*occupied_pair(0,1)
conditional=M**3*sp.Matrix([0,1,0])
# Laurent-polynomial involution for a marker coherent with the reference arm.
def squared(amp):
    amp=sp.expand(amp)
    if amp==0:
        return 0
    terms=sp.Poly(amp,z).terms()
    adjoint=sum(sp.conjugate(coeff)*z**(-degree[0]) for degree,coeff in terms)
    return sp.expand(amp*adjoint)
catch=sp.simplify(1-sum(squared(amp) for amp in conditional))
assert sp.simplify(catch-(45-2*(z**3+z**-3))/64)==0
for val,p in [(1,41),(sp.I,45),(-1,49)]:
    assert sp.simplify(catch.subs(z,val)-sp.Rational(p,64))==0
print("Exact catch probability at the third return: (45 - 4 cos(3 phi))/64.")
print("At 0, pi/2, pi: 41/64, 45/64, 49/64. Any common prediction has worst error >=1/16.")
