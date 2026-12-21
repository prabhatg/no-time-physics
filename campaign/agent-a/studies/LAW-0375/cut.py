"""Separated-point linear-response counterexample. Python -B, NumPy and SciPy."""
from math import exp, pi, sqrt
import numpy as np
from scipy.integrate import quad
from scipy.special import k0, k1

M, d, L = 2.435e18, 1.e-6, 3.e4                 # masses in GeV
mm = 1.e-3/1.973269804e-16                      # inverse GeV
mass = 1/mm
ug = 1.e-9/1.78266192e-27                      # GeV
R = 0.05*mm
def charge(A,Z):
    z = Z/A
    y = 1-2*z
    C = Z*(Z-1)/A**(4/3)
    S = .093-.036/A**(1/3)-.020*y*y-.00014*C+.0017*y+.00055*z
    return np.array([2/9+7*S/9, 1e-4*(-1.4+8.2*z+7.7*C)])

Be,Si,Ti,Pt = [charge(*az) for az in ((9,4),(28,14),(48,22),(195,78))]
sources = np.array([Si,Pt])
targets = np.array([Be-Ti,Ti-Pt,[0.,2.]])
np.set_printoptions(precision=9)
print("charges [Q,E] rows Be Si Ti Pt")
print(np.stack((Be,Si,Ti,Pt)))
print("m [eV] = %.9g"%(mass*1e9))
print("max z_body/(4pi R) for 1 ug, R=0.05 mm = %.9g"%(ug*Pt[1]/L**2/(4*pi*R)))
print("mR=%.5g"%(mass*R))
def F(x):
    return 2*x*k1(2*x)
def G(x):
    return 3*F(x)+(2*x)**2*k0(2*x)
def integral(f,lower):
    return quad(f,lower,np.inf,epsabs=2e-13,epsrel=2e-13,limit=200)[0]
def check(x):
    rho = lambda t:sqrt(t*t-4*x*x)*exp(-t)
    spec = integral(rho,2*x)
    spec_f = integral(lambda t:rho(t)*(1+t),2*x)
    euc = (4/pi)*integral(lambda t:(x*k1(x*sqrt(1+t*t)))**2/(1+t*t),0)
    h = 1e-5
    val = lambda b: F(x*b)/b**3
    fd = (val(1-h)-val(1+h))/(2*h)
    for v,w in [(spec,F(x)),(euc,F(x)),(spec_f,G(x)),(fd,G(x))]:
        assert abs(v/w-1)<1e-8
    print("spectral, Euclidean, analytic F",*(f"{v:.9g}" for v in [spec,euc,F(x)]))
    print("spectral, fd, analytic G",*(f"{v:.9g}" for v in [spec_f,fd,G(x)]))

def det(A):
    return A[0,0]*A[1,1]-A[1,0]*A[0,1]
for x in [.5,1.,2.]:
    r = x*mm
    H = (M/(4*pi*r*d*L*L))**2
    print(f"r/mm={x:g} H={H:.9g}")
    check(x)
    pole = exp(-x)*np.array([1+x,1+x,1.])
    cut = H*np.array([G(x),G(x),F(x)])
    A = np.outer(pole*targets[:,0],sources[:,0])
    B = np.outer(cut*targets[:,1],sources[:,1])
    aligned = np.outer((pole+cut)*targets[:,0],sources[:,0])
    assert all(np.linalg.matrix_rank(K)==1 for K in (A,B,aligned))
    C = A+B
    assert np.linalg.matrix_rank(C)==2
    for j in [1,2]:
        minor = det(C[[0,j]])
        wedge = det(np.stack([pole*targets[:,0],cut*targets[:,1]],axis=1)[[0,j]])*det(sources)
        assert minor!=0 and abs(minor/wedge-1)<1e-10
        print("minor rows 1,%d %.9g"%(j+1,minor))
    print("matrix, rows Be-Ti, Ti-Pt, fine/optical. Columns Si,Pt. Divide normalized observables by 2d^2.")
    print(C)
    pred = C[1,0]*C[0,1]/C[0,0]
    err = abs(pred/C[1,1]-1)
    print("held-out prediction %.9g actual %.9g fractional error %.9g"%(pred,C[1,1],err))
    if x==1.:
        print("frozen test >1 percent:",bool(err>.01))
        print("1 ug true differential acceleration [m/s^2] %.9g"%(
            2*d*d*C[1,1]*ug/(8*pi*M*M*r)*299792458**2/.001))
        print("1 ug Pt ideal clock fractional shift %.9g"%(
            -2*d*d*C[2,1]*ug/(8*pi*M*M*r)))
print("All analytic controls pass.")

# Post-plan extension: single-scale exponential mass continuation.
# Factor the small determinant to avoid subtracting two nearly equal products.
x = 1.
mu = d/M
a = np.array([Be[0]-Ti[0],Ti[0]-Pt[0]])
b = np.array([Be[0]+Ti[0],Ti[0]+Pt[0]])*a
s = sources[:,0]
p = exp(-x)*(1+x)
k = (mu/(4*pi*mm))**2*G(x)
minor = p*k*det(np.column_stack([a,b]))*det(np.column_stack([s,s*s]))
truth = p*np.outer(a,s)+k*np.outer(b,s*s)
error = abs(minor/(truth[0,0]*truth[1,1]))
assert minor != 0
print("post-plan: single-scale exponential continuation (density cross derivative)")
print("normalized minor=%.9g fractional deficit=%.9g"%(minor,error))

# Post-plan geometry test. Same ratio of linear and quadratic couplings
# everywhere. Relative pair coefficient set to one at this separation.
from math import expm1
def shell(t,h):
    return exp(-(0.5-h)*t)*(-expm1(-2*h*t))/(2*h*t)
def form(t):
    return np.array([shell(t,h) for h in (.1,.25)])
pole = np.outer(form(1.),form(1.))
cont = np.array([[integral(lambda t:sqrt(t*t-4)*form(t)[i]*form(t)[j],2.)
                  for i in range(2)] for j in range(2)])
gram = pole+cont
assert np.linalg.matrix_rank(pole)==1 and det(gram)>0 and det(cont)>0
print("post-plan: two thin shells, r=1/m, radii/r=.1,.25, aligned charges")
print(gram)
print("defect det/(diagonal product) = %.9g"%(det(gram)/(gram[0,0]*gram[1,1])))
