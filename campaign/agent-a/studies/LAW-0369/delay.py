"""Coherent scalar, photon, tensor conversion under two exactly uniform plane slabs."""
from math import cos,sin,sqrt,pi
import numpy as np
from scipy.linalg import expm

pumps=[(.8,.6),(.6,-.8)]
Q=np.array([[2.,1.],[1.,3.]])
e3=np.eye(3)
J=np.diag([1.,1.,-1.])

def segment(s,v,g,w,H,deriv):
    M=np.diag([s,v])
    B=np.zeros((3,3))
    B[:2,:2]=M@H@M/2
    G=1j*w*B
    G[1,2]=g*v
    G[2,1]=-g*v
    if deriv:
        return expm(np.block([[G,1j*B],[np.zeros_like(G),G]]))
    return expm(G)

def total(w,g,p,H=Q,deriv=False):
    U=np.eye(6 if deriv else 3)
    for s,v in p:
        U=segment(s,v,g,w,H,deriv)@U
    return U

def norm(M): return abs(M).max()
def T(M,dM):
    return np.trace(np.linalg.solve(M,dM)).imag

assert norm(total(1,.4,[(0.,0.)])-e3)<1e-14
assert np.linalg.eigvalsh(Q).min()>0
trace=sum(s*s*Q[0,0]+v*v*Q[1,1] for s,v in pumps)/2
print('expected delay',trace)
print('g omega abs_det_vis T_vis rel_error bound reversal_amplitude reversal_probability')
bias=prob=amp=0.
for g in [0,.1,.4,.7]:
    assert 2*g<pi/2 and cos(2*g)>0
    th=g*sum(abs(v) for _,v in pumps)
    assert th<pi/2
    bound=sin(th/2)**2/cos(th)
    for w in [.25,1,2,4]:
        ext=total(w,g,pumps,deriv=True)
        U=ext[:3,:3]
        dU=ext[:3,3:]
        Urev=total(w,g,pumps[::-1])
        h=1e-5
        num=(total(w+h,g,pumps)-total(w-h,g,pumps))/(2*h)
        assert norm(num-dU)<1e-8
        assert norm(U.conj().T@U-e3)<1e-10
        assert norm(Urev-J@U.T@J)<1e-10
        assert abs(T(U,dU)-trace)<1e-10
        vis=U[:2,:2]
        assert abs(np.linalg.det(vis)-np.linalg.det(U)*U[2,2].conj())<1e-10
        assert abs(np.linalg.det(vis))+1e-10>=cos(th)
        tv=T(vis,dU[:2,:2])
        delta=abs(tv/trace-1)
        dr=norm(vis-vis.T)
        dp=norm(abs(vis)**2-abs(vis.T)**2)
        assert delta<=bound+1e-10
        if g==0:
            amp=max(amp,dr)
            assert dp<1e-10
        else:
            bias=max(bias,delta)
            prob=max(prob,dp)
        print(g,w,' '.join(f'{abs(x) if abs(x)<1e-10 else x:.9f}' for x in (abs(np.linalg.det(vis)),tv,delta,bound,dr,dp)))
assert amp>.001 and min(bias,prob)>1e-5
g=pi/2
vac=total(1,g,[(0.,1.)],np.zeros((2,2)))
print('nominal full conversion, caustic indicator a_inflat, a_diverging, visible determinant',
      '%.9f %.9f %.9f'%(cos(g),cos(g)+sin(g)/g,abs(np.linalg.det(vac[:2,:2]))))
assert abs(vac[1,1])<1e-10 and abs(vac[2,1])>1-1e-10
# Follow-up. Variable brightening pump, flat incident congruence.
from scipy.integrate import solve_ivp
expneg=np.exp(-pi)
cut=1-expneg
def rhs(t,p):
    F=.5/(1.-t)
    a,ap,f,b=p
    return ap,-F*F*a,F*b,-F*f
r=solve_ivp(rhs,[0,cut],[1.,0.,1.,0.],rtol=1e-12,atol=1e-13,method='DOP853')
assert r.success and min(r.y[0,:])>0.
a,ap,f,b=r.y[:,-1]
assert abs(f)+abs(b+1)+abs(a-sqrt(expneg)*(1+pi/2))<1e-10
print('exploratory brightening endpoint, area radius, photon, tensor',
      '%.9f %.9f %.9f %.9f'%(cut,a,abs(f),b))
