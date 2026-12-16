import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad
from transfer import k,vec,ratios
from scipy.special import erfcinv
import sympy as sp
# independent contraction, spatial trace and imaginary radiation integral
u,x,y,h,w=sp.symbols('u x y h w',real=True)
e=sp.diag(-1,1,1,1)
T=sp.Matrix([[x*x-y*y,w*x,-w*y,0],[w*x,w*w,0,0],[-w*y,0,-w*w,0],[0,0,0,0]])
assert (sp.Matrix([[-w,x,y,h]])*T).expand()==sp.zeros(1,4)
assert sp.expand(sp.trace(T*e*T*e)-(x*x-y*y)**2+2*w*w*(x*x+y*y)-2*w**4)==0
# d^4 coefficient and radiation damping
g=sp.symbols('g')
F=sp.exp(-g*sp.sqrt(1+x*x+y*y))/sp.sqrt(1+x*x+y*y)
D=lambda f: f.diff(x,2)-f.diff(y,2)
assert sp.simplify(D(D(F)).subs({x:0,y:0})-4*sp.exp(-g)*(g*g+3*g+3))==0
print('conservation contraction and axial fourth derivatives passed')
for omega in [.25,2.5,3.5]:
 for j in [1,-1]:
    v=np.array(vec(1,omega,j))
    rad=lambda r: omega**5*quad(lambda c: (1+6*c*c+c**4)/8*np.cos(omega*r*c),0,1)[0]
    assert max(abs(v.imag-np.array([rad(i) for i in [1,2,3]])))<1e-10
    q,r=ratios(v)
    def error(R):
        a,b,c=np.imag(vec(R,omega,0))
        return (b-a*q.real)*r.imag-(c-a*r.real)*q.imag
    grid=np.linspace(.25,8,1501)
    roots=[brentq(error,a,b) for a,b in zip(grid,grid[1:]) if error(a)*error(b)<0]
    x1=(v[1].imag-v[0].imag*q.real)/q.imag
    assert abs(x1-v[0].real)<1e-7
    print('w,site,rad inverse,noise amplification,roots',omega,j,'%.8g'%x1,'%.6g'%(1/abs(q.imag)),np.round(roots,5))
    if omega!=2.5:continue
    # all local channels have common bare matrix, plus channels couple to one unpumped mode
    A=np.diag([7.,9.,10.]).astype(complex)-.5j*np.eye(3)
    eps=.001
    for i in range(3):
        for l in range(3):
            A[i,l]-=eps*(1j*rad(0) if i==l else k(abs(i-l),omega,1))
    H=np.block([[A,-eps*v[:,None]],[-eps*v[None,:],np.array([[1-.7j]])]])
    assert np.min(np.linalg.eigvalsh(-H.imag))>0
    def response(Q):return np.linalg.solve(Q,np.eye(Q.shape[0]))[:3,:3]
    # infer A-only dynamic stiffness by three independent forced responses
    def inverse(Q):return np.linalg.inv(response(Q))
    E=inverse(A)-inverse(H)
    assert np.max(abs(E-eps**2*np.outer(v,v)/(1-.7j)))<1e-13
    assert np.max(abs(E[:,0]/E[0,0]-v/v[0]))<1e-9
    null=np.array([q,-1,0])
    print('echo norm, null, reverse B, isotropic',*(f'{np.linalg.norm(x):.6g}' for x in [E,E@null,H[:3,3]**2-(-H[:3,3])**2,inverse(H)-inverse(H)]))
    # A-side stiffness anisotropy is an exact adversary at this frequency
    fake=A-E
    assert np.linalg.eigvalsh(-fake.imag).min()>0
    assert np.linalg.norm(response(fake)-response(H))<1e-12
    print('local mimic minimum damping %.7g'%np.linalg.eigvalsh(-fake.imag).min())
    # independent rank one background imperfection
    leak=E+np.diag([abs(E[0,0])*.01,0,0])
    print('1 percent leak, closure, ratio bias %.6g %.6g'%(abs(1-leak[0,1]**2/(leak[0,0]*leak[1,1])),abs(leak[1,0]/leak[0,0]-q)))
    # conditional force comparison in a clamped array
    for G in [1e-12,1e-30]:
        M=1e-9/G
        a=.01
        X=.001
        eta=G*M*a*a
        gamma=1e-3
        gr=.4*eta*omega**4
        det=abs(1-1j*(gamma+gr)*omega)
        F0=M*X*eta**2*abs(v[0])**2/det
        # six quadratures, independent polarization runs, Gaussian per marginal
        frac=.0003
        z=np.sqrt(2)*erfcinv(.01/6)
        T=4*M*(gamma+gr)*omega*(z*np.sqrt(2)/(frac*F0))**2
        print('G,N,gr,F0,T,cycles,free drift time',*(f'{f:.6g}' for f in [G,M*X*X*omega/2,gr,F0,T,T*omega/(2*np.pi),np.sqrt(2e-5/(G*M))]))
