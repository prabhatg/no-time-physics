"""Fixed-regulator one-loop challenge to the original background."""
import numpy as np,json
from scipy.special import kv,zeta
from scipy.integrate import quad
from scipy.optimize import root
from math import pi,sqrt
D=json.load(open('candidate64.json'))
L=2.6204687982390857
a,b,c=D['coeff']
B=3
# periodic real weights, including the Faddeev-Popov ghost subtraction.
ledger={'gravity':6*7//2-2*6,'vectors':13*(6-2),'axions':2,'Higgs':8}
# N=3 chiral zero modes per internal Weyl component plus a four-state massive tower.
# Dimensionless charge one, level spacing in mass squared 4 pi N x^2.
land=-16*4*B*(4*pi*B)**2/(64*pi*pi)*zeta(3,1)/(4*pi*pi)
def heat(t):
    if t<.1:
        return -1/720+t*t/30240-t**4/1209600+t**6/47900160
    return (np.exp(-t)/(-np.expm1(-t))-1/t+.5-t/12)/t**3
def grid(N):
    i,j=np.mgrid[-N:N+1,-N:N+1];k=(i!=0)|(j!=0)
    return i[k],j[k]
def build(N):
    i,j=grid(N)
    h=(i%3)==0
    def energy(q):
        p,s,z=np.array(q)*[1,sqrt(2),sqrt(2)]
        x=np.exp(p);y=np.exp(s)
        R=(i+L*z*j)**2/(L*y)+L*y*j*j
        w=x**4/(pi*R)**3
        t=np.sqrt(R/x)
        f=lambda u:u**3*kv(3,u)/8
        tree=a*x+x*x*(b*(y+z*z/y)+c/y)+18*pi*pi*x**3
        hidden=w[h]@(D['nf']*f(3*t[h])-D['nb']*f(.3*t[h]))
        neutral=-sum(ledger.values())*w.sum()
        mediator=-w@f(t)
        return np.array([tree,hidden,neutral,mediator,land*x**4])
    return energy
def deriv(fun,h):
    e=np.eye(3)*h
    V=fun(np.zeros(3));y=np.array([fun(u) for u in e]);w=np.array([fun(-u) for u in e])
    H=np.zeros((len(V),3,3))
    for j in range(3):
        H[:,j,j]=(y[j]+w[j]-2*V)/h**2
        for k in range(j):
            H[:,j,k]=H[:,k,j]=sum(u*v*fun(u*e[j]+v*e[k]) for u in (-1,1) for v in (-1,1))/(4*h*h)
    return V,(y-w).T/(2*h),H
def richardson(fn,h):
    return [(4*u-v)/3 for u,v in zip(deriv(fn,h/2),deriv(fn,h))]
if __name__=='__main__':
    heatval=16*4*B*(4*pi*B)**2/(32*pi*pi)*quad(heat,0,np.inf,epsabs=1e-13,epsrel=1e-12)[0]
    print('ghost ledger',ledger,'charged tower',land,'heat',heatval,'relative',abs(heatval/land-1))
    assert abs(heatval/land-1)<1.e-7
    for N in [48,96]:
        f=build(N)
        V,g,H=richardson(f,.002)
        print("curvature step refinement",abs(H-richardson(f,.001)[2]).max())
        print('cut',N,'pieces',V,'grad p',g[:,0],'grad s canonical',g[:,1])
        print('inherited curvature max discrepancy',abs(H[:2].sum(0)-D['matrix']).max())
        print('new Hessian',H[2:].sum(0))
        print('trace parity',max(abs(f([.01,.01,.01])-f([.01,.01,-.01]))))
    rows={}
    for eps in [0.,-.0001,.0001,-.001,.001,-.01,.01,1.,-1.]:
        weights=np.array([1.,1.,eps,eps,eps])
        spectrum=np.linalg.eigvalsh(np.einsum('i,ijk->jk',weights,H))
        rows[str(eps)]=dict(energy=weights@V,gradient=(weights@g).tolist(),eig=spectrum.tolist())
        print('net',eps,'V',weights@V,'grad',weights@g,'spectrum',spectrum)
    print('all paired, remaining tree',V[0],g[0],np.linalg.eigvalsh(H[0]))
    # Average along each canonical axis at +/- step. Odd curvature corrections from a change
    # to geodesic coordinates are accounted for separately below.
    z=np.zeros(3)
    def avg(t):return .5*(f(t)+f(-t))
    print('averaged gradients',np.max(abs(deriv(avg,.001)[1])))
    # covariant Hessian at target in hyperbolic shape space. Gamma^s_zz=1, Gamma^z_sz=-1.
    for key,d in rows.items():
        E=H[:2].sum(0)+float(key)*H[2:].sum(0)
        E[2,2]-=sqrt(2)*d['gradient'][1]
        d['normal_eig']=np.linalg.eigvalsh(E).tolist()
    print('normal inversion projected spectrum',rows['1.0']['normal_eig'])
    # Linear response only where the gradient is small. Check local stationary solutions.
    def grad(v,eps):
        h=.00001
        def val(u):return f([*u,0])@np.array([1,1,eps,eps,eps])
        return np.array([(val(v+u)-val(v-u))/(2*h) for u in np.eye(2)*h])
    fast=build(32);orig=f;f=fast
    for eps in [0.,.0001,-.0001,.001,-.001,.01,-.01]:
        fit=root(grad,np.zeros(2),args=(eps,),tol=1.e-7)
        res=max(abs(fit.fun));q=fit.x
        ok=bool(res<1e-6 and max(abs(q))<.05)
        rows[str(eps)]['root32']=[q.tolist(),res,ok]
        print('local search',eps,q,res,ok)
    json.dump(rows,open('vacuum.json','w'),indent=2)
