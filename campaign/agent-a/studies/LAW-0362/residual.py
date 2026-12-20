"""Two phase settings. General angular acceptance and independent arms."""
from meter import setup,stats,g,np
from math import cos
u,phi,j,h,a,b=setup(10)
A=.68+.18*np.sin(phi)+.09*np.cos(2*phi)+.04*np.sin(5*phi)
M=(A*j)@u**2
def trial(H,V=1,orth=0):
    T=A*h*(abs(H)**2+orth**2)
    P=g*g*T.sum()
    C=A*(a+1j*b)*H*V
    base=A*j+g*g*T
    arms=[]
    for rot in (1,1j):
        for sign in (1,-1):
            p=base+2*g*sign*(rot*C).real
            assert p.min()>=0 and p.sum()<1
            arms.append((p/4,sign*u*(rot*np.exp(1j*phi)).real))
    score,var=stats(tuple(np.concatenate(v) for v in zip(*arms)))
    assert abs(score-g*M*(H*V).real)<1e-12
    res=(P+g*g*M-2*g*score)/(g*g*M)
    assert abs(res-(1+abs(H)**2+orth**2-2*(H*V).real))<1e-12
    # SE for unnormalized contrast divided by the design M, fixed reference
    se=np.sqrt(P*(1-P)+g**4*stats((A*j,u*u))[1]+4*g*g*var)/(1e4*g*g*M)
    print(' '.join('%.9g'%x for x in (H.real,H.imag,V,orth,P,score,res,se)))
print('ReH ImH V orth shear score residual design_SE_at_1e8')
for t in [(1,),(1.75,),(1j,),(np.exp(0.3j),),(1,0),(1,.98),(1,1,.2)]:trial(*t)
# M uses measured current-arm efficiency and squared momentum. One common momentum factor.
lo=.99/1.01*.99/1.01*.98*.98*cos(.03)
hi=1.01/.99*1.01/.99
print('harmonic ratio envelope minimal vs curvature',lo,hi,1.75*lo,1.75*hi)
assert hi<1.75*lo
# Calibrated reference cancels common complex visibility, including unknown gain.
def quadrature(H,V,eff):
    B=eff*(a+1j*b)*V*H
    central=eff*(j+g*g*h*abs(H)**2)
    z=0j
    for rot in (1,1j):
        for sign in (1,-1):
            prob=central+2*sign*g*(rot*B).real
            assert prob.min()>=0 and prob.sum()<1
            z+=prob@(sign*u*np.exp(-1j*phi)*rot.conjugate())/4
    return z/(g*((eff*j)@u**2))
H=.7*np.exp(-.1j)
V=.63*np.exp(.7j)
ref=quadrature(1,V,1-A/2)
for shift in [0,.1]:
    ratio=quadrature(H,V*np.exp(1j*shift),A)/ref
    print('relative source drift, magnitude, recovered phase',shift,round(abs(ratio),8),round(np.angle(ratio),8))
    assert abs(ratio-H*np.exp(1j*shift))<1e-12
