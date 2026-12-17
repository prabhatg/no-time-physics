"""Numerical sensitivity experiments and exact controls. Units meV, µm."""
import numpy as np
import z3
from scipy.optimize import brentq
from scipy.integrate import quad
from scipy.special import ndtr

p, hc = .0086543123993, 197.3269804593025
r = 1-2*p
a = np.array([1., r])*2/(3*p)
c = hc*np.array([1., np.sqrt(r)])
# J. G. Lee dissertation §11.4 Table 11.4, 5–50 µm. Printed grid.
# range in µm, best fit, sigma, positive contour, absolute limit
rows = np.array([
    (5,4.09e6,2.58e6,1.18e7,8.45e6),
    (5.6,8.60e5,5.29e5,2.40e6,1.75e6),
    (6.3,1.93e5,1.17e5,5.31e5,3.90e5),
    (7.1,4.76e4,2.86e4,1.29e5,9.58e4),
    (7.9,1.50e4,8.96e3,3.99e4,3.01e4),
    (8.9,4.52e3,2.71e3,1.19e4,9.10e3),
    (10,1530,923,3990,3090),
    (11,668,406,1730,1350),
    (13,176,108,465,359),
    (14,102,63,268,208),
    (16,40.3,25.3,106,83),
    (18,18.9,12,49.4,39.2),
    (20,10.1,6.47,26.3,21),
    (22,5.91,3.83,15.4,12.4),
    (25,3.03,2,7.90,6.40),
    (28,1.75,1.17,4.51,3.73),
    (32,.963,.661,2.56,2.08),
    (35,.663,.464,1.77,1.45),
    (40,.394,.286,1.06,.877),
    (45,.257,.194,.699,.585),
    (50,.179,.142,.494,.419)])
lam, best, sigma, positive, absolute = rows.T
def numbers(x):
    return ' '.join(f'{v:.7g}' for v in np.ravel(x))

print('NUMERICAL. strengths, sum, short total', numbers([*a,a.sum(),1+a.sum()]))
err = abs(ndtr((absolute-best)/sigma)-ndtr((-absolute-best)/sigma)-.95)
print('table max Gaussian integral error',numbers(err.max()))
print('table implied probability range',numbers([.95+err.min(),.95+err.max()]))
assert np.all(ndtr((absolute-best)/sigma)-ndtr((-absolute-best)/sigma)>.95)
assert err.max()<.006
for label,grid in [('printed',lam),('log control',10**(.7+.05*np.arange(len(lam))))]:
    for col,limit in [('absolute',absolute),('positive',positive)]:
        def crossing(A):
            return np.exp(np.interp(np.log(A),np.log(limit[::-1]),np.log(grid[::-1])))
        def fraction(m):
            return a / np.exp(np.interp(np.log(c/m),np.log(grid),np.log(limit)))
        root=brentq(lambda m: fraction(m).sum()-1,10,19)
        print(label,col,'unit µm, combined strength µm, endpoint meV, two-range meV',
              numbers([crossing(1),crossing(a.sum()),*sorted(c/crossing(a.sum())),root]))
        for m in (6.3,20):
            f=fraction(m)
            print(m,'ranges, fractions, sum',numbers([*(c/m),*f,f.sum()]))
            assert (f.sum()>1)==(m==6.3)
        assert 12<root<14

# Whitened common response. A unit Yukawa induces column u(lam).
# Include exactly the same signed one-mode fits for all non-null completions.
def data(w):
    return np.array([0 if w is None else 2,0,0])
def design(m,w):
    x=np.log(c/m)
    s=np.exp(np.interp(x,np.log(lam),np.log(sigma)))
    if w is None:
        return np.array([[1.,1.],[0.,0.],[0.,0.]])/s
    b=np.exp(np.interp(x,np.log(lam),np.log(best)))
    h=b/(2*s)
    perp=np.sqrt(1-h*h)
    return np.vstack((h,perp*np.cos(w*x),perp*np.sin(w*x)))/s
def moments(m,w):
    U=design(m,w)
    D=U@a
    v=np.linalg.norm(U,axis=0)*a
    t=data(w)@D
    rho=U[:,0]@U[:,1]*a.prod()/v.prod()
    return rho,t-D@D/2,(2*t+6.17-v@v)/(2*v.prod())
def evidence(upper,w):
    def f(logm):
        return np.exp(moments(np.exp(logm),w)[1])
    cuts=np.log(np.outer(c,1/lam)).ravel()
    lo,hi=np.log([4,upper])
    return quad(f,lo,hi,points=cuts[(cuts>lo)&(cuts<hi)],limit=120,
                epsabs=1e-10,epsrel=1e-10)[0]/(hi-lo)
def fisher(m,w,d):
    g=((design(m*np.exp(d),w)-design(m*np.exp(-d),w))@a)/(2*d)
    J=np.column_stack((g,design(m,w)))
    return J.T@J,np.linalg.svd(J,compute_uv=False)
for w in [None,0,10]:
    print('Gaussian completion',w)
    for m in [6.3,13.4,20]:
        rho,ll,crit=moments(m,w)
        print(m,'rho, logLR, rho above which Dchi2 vs Einstein > 6.17',numbers([rho,ll,crit]))
        if m!=13.4:
            assert (ll < -3.085)==(m==6.3)
        if w is not None:
            U=design(m,w)
            assert np.allclose(data(w)@U/(U*U).sum(axis=0),
                np.exp(np.interp(np.log(c/m),np.log(lam),np.log(best))))
        F,sv=fisher(m,w,1e-6)
        assert np.allclose(F,fisher(m,w,2e-6)[0],rtol=2e-7,atol=1e-13)
        print('F(ln m,a1,a2) upper',numbers(F[np.triu_indices(3)]),'sv(J)',numbers(sv))
    print('Z/Z_E for upper=39,40',numbers([evidence(i,w) for i in (39,40)]))

def solve(tag,constraints,expected):
    s=z3.SolverFor('QF_NRA')
    s.add(*constraints)
    status=s.check()
    print('Z3',tag,status)
    assert status==expected
x,y,h,k,u,v=z3.Reals('x y h k u v')
q=x*x+y*y+2*h*x*y
solve('mixed norm outside triangle bounds',[x>0,y>0,h>=-1,h<=1,
      z3.Or(q<(x-y)**2,q>(x+y)**2)],z3.unsat)
solve('two unequal mixed curvatures, same two one-mode norms and projections',
      [u>0,v>0,u*u+1==4,v*v+1==4,1+u*v!=1-u*v],z3.sat)
# For one projection onto a nuisance with a Gaussian prior, form W=I-b b' / d.
# Unit templates e1,e2. d = ||b||² + k. Cross term changes when sign(y) flips.
d=x*x+y*y+k
solve('profiled strength Gram determinant identity fails',
      [(d-x*x)*(d-y*y)-(x*y)**2!=k*d],z3.unsat)
solve('nuisance sign changes cross curvature without changing diagonals',
      [x==1,y==1,k==1,d>0, -x*y!=x*y],z3.sat)
