"""Endpoint blindness: exact thin-lens maps, continuous inverse design and spatial tags."""
import sympy as s
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
import csv,numpy as np
Q=s.Rational
F=s.Matrix([[1,1],[0,1]])
H=[(0,Q(1,4),0,Q(1,10)),(Q(4,75),Q(1,8),Q(2,15),Q(1,20))]
def transfer(q):
    M=s.eye(2);taps=[]
    for i,w in enumerate(q):
        if i:M=F*M
        M=s.Matrix([[1,0],[-w,1]])*M
        assert M[0,0]>0
        taps.append((M[0,0],-M[1,0]))
    return M,taps
for q in H:
    M,taps=transfer(q)
    assert M==s.Matrix([[Q(1,2),Q(5,2)],[-Q(3,10),Q(1,2)]])
    print('lens',q,M,sum(q),taps)
    assert sum((taps[i][1]-(taps[i-1][1] if i else 0))/taps[i][0] for i in range(4))==sum(q)
assert sum(H[0])<Q(71,200)<sum(H[1])
# Analytic finite-interval profile and its isotransfer perturbation.
# X=1-u^3/8. g=(u(1-u))^6, q=X^-2+eps*g'. The outer extension is piecewise smooth.
u,e=s.symbols('u e')
X=1-u**3/8
G=(u*(1-u))**6
q=X**-2+e*G.diff(u)
k=q.diff(u,2)/(2*q)-3*q.diff(u)**2/(4*q**2)
assert all(G.diff(u,n).subs(u,t)==0 for t in (0,1) for n in range(5))
K=s.lambdify((u,e),k,'numpy')
def E(x):return (1-x**3/8)**-2
base=quad(E,0,1,epsabs=1e-13)[0]
target=np.array([[7/8,7*base/8],[-3/8,8/7-3*base/8]])
out=[]
for eps in (-2,0,2):
    vals=K(np.linspace(0,1,10001),eps)
    assert min(vals)>=0
    def ode(x,y):
        f=K(x,eps)
        return [y[1],-f*y[0],y[3],-f*y[2],f]
    sol=solve_ivp(ode,(0,1),[1.,0,0,1,0],method='DOP853',rtol=1e-12,atol=1e-14,dense_output=True)
    assert sol.success
    M=sol.y[:4,-1].reshape(2,2).T
    err=np.max(abs(M-target))
    assert err<2e-11
    total=sol.y[4,-1]
    print('finite profile',eps,'transfer error',err,'K',total)
    for bins in (1,4,16,64,256):
        W=np.linspace(1.,8/7,bins+1)
        tags=[0.]+[brentq(lambda t:1/sol.sol(t)[0]-w,0,1) for w in W[1:-1]]+[1.]
        p=-sol.sol(tags)[1]
        lo,hi=W[:-1]@np.diff(p),W[1:]@np.diff(p)
        assert lo<=total<=hi and hi-lo<=p[-1]/(7*bins)+1e-12
        out.append([eps,err,total,bins,lo,hi,hi-lo])
assert abs(out[0][2]-out[-1][2])>1e-5
with open('memory.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['epsilon','matrix_error','K','bins','lower','upper','width'])
    for row in out:w.writerow(['%.13g'%x for x in row])
# Positive Bernstein coefficients certify the entire interval, not just sampled points.
from math import comb
def bernstein(expr):
    poly=s.Poly(s.cancel(expr),u)
    n=poly.degree()
    coeff=[sum(poly.nth(j)*s.Rational(comb(i,j),comb(n,j)) for j in range(i+1)) for i in range(n+1)]
    assert min(coeff)>0
    return n,min(coeff)
for eps in [-2,0,2]:
    r=q.subs(e,eps)
    print('positivity certificate',eps,bernstein(r*X**2),bernstein((2*r*r.diff(u,2)-3*r.diff(u)**2)*X**6/u))
