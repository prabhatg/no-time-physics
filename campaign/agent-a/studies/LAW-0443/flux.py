"""Direct site, grouped Fourier and moment-rival calculations. No fitting to the time trace."""
import numpy as np
from scipy.special import i0e,ndtr
from scipy.integrate import quad
from scipy.optimize import brentq
from math import pi,sqrt,exp
def chi(s,order=0):
    return quad(lambda t:(-t)**order*exp(-s*t)*i0e(t/3)**3,0,np.inf,
                epsabs=2e-12,epsrel=2e-12,limit=400)[0]
X=chi(0)
z=1/(1+X)
E=2+brentq(lambda t:chi(t)-1,0,1)
w=-1/(E*chi(E-2,1))
d=6**1.5/(2*pi**2)*z
print('chi zero upper weight band d',*(f'{v:.11g}' for v in [X,z,E,w,1-z-w,d]))
assert abs(X-1.516386059)<1e-9
for s in [1e-2,1e-3,1e-4,1e-5]:
    print('IR coefficient',s,'%.8f'%((X-chi(s))/sqrt(s)))
L=3.3881458981e-35
r=52e-6
R=400e6*3.08567758149e16
q=2*pi*100/299792458
for name,v in [('force',8*d*L/(3*r)),('TT',d*L*sqrt(pi*q/(2*R))),
               ('open',d*L*q),('luminosity',25*pi*d*L*q/72),
               ('vector_scale',d*L/6.371e6)]:
    print(name,'%.10g'%v)
lum=quad(lambda b:2.5*np.cos(b)**2*(1-2*np.cos(b)**2/3+4*np.cos(b)**4/45),0,pi/2)[0]
assert abs(lum-25*pi/72)<1e-13
def arrow(l,p):
    K=np.diag(np.r_[1.,l])
    K[0,1:]=K[1:,0]=-np.sqrt(p*l)
    return K
def spectrum(K):
    a,u=np.linalg.eigh(K)
    assert min(a)>-1e-11
    a[abs(a)<1e-11]=0
    return a,u[0]**2
def site(n):
    N=n**3
    delta=np.eye(N)[:,0]
    A=np.eye(n)
    S=np.roll(A,1,axis=0)
    S[0,-1]=-1
    D=(S-A)/sqrt(6)
    dx,dy,dz=[np.kron(np.kron(a,b),c) for a,b,c in [(D,A,A),(A,D,A),(A,A,D)]]
    zero=np.zeros_like(dx)
    curl=np.block([[zero,-dz,dy],[dz,zero,-dx],[-dy,dx,zero]])
    B=np.vstack([np.column_stack([delta,-dx.T,-dy.T,-dz.T]),
                 np.column_stack([np.zeros(3*N),curl])])
    return B.T@B
def moments(a,p):
    return np.array([p@a**i for i in range(5)])
a,p=spectrum(arrow(np.arange(1,5)/2,np.array([8,12,6,1])/27))
u,v=spectrum(site(3))
print('finite energies and weights')
for x,y in zip(a,p): print('%.10f %.10f'%(x,y))
M=moments(a[1:],p[1:])
b,c=np.linalg.solve([[M[0],M[1]],[M[1],M[2]]],-M[2:4])
e=np.sort(np.roots([1,c,b]))
w2=np.linalg.solve([np.ones(2),e],M[:2])
assert min(e)>0 and min(w2)>0
print('two poles',*(f'{x:.10g}' for x in [*e,*w2]))
M2=moments(e,w2)
assert max(abs(M[:4]-M2[:4]))<1e-11
print('fourth moments %.9g %.9g'%(M[4],M2[4]))
t=np.arange(81)/4
def trace(a,p): return np.cos(np.outer(t,np.sqrt(a)))@p
f,h=trace(a,p),trace(u,v)
g=p[0]+trace(e,w2)
assert max(abs(f-h))<1e-10
assert np.all(trace(np.array([0.]),np.ones(1))==1)
print('site check <1e-10, decoupled constant')
np.savetxt('trace.csv',np.c_[t,f,h,g],fmt='%.8f',delimiter=',',header='time,flux,site,rival',comments='')
gap=f[40]-g[40]
err=ndtr(-((abs(gap)/2-.01)*sqrt(24)/.08))
print('t10 flux rival gap cut conditional_error unconditional_power',*(f'{x:.10g}' for x in [f[40],g[40],gap,(f[40]+g[40])/2,err,.998*(1-err)]))
assert gap>.1 and err<.01 and .998*(1-err)>.99
# A compact accessible plot of the two target curves.
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 385" font-family="sans-serif" font-size="15">',
'<title>Normalized impulse response in the antiperiodic side-three network</title>',
'<rect width="800" height="385" fill="white"/>',
'<text x="54" y="29" font-size="20" font-weight="bold">Visible velocity after one impulse</text>',
'<text x="477" y="29" fill="#005a86">Flux model</text><text x="612" y="29" fill="#b13819">Two-mass rival</text>']
for y in [-.5,0,.5,1]:
    Y=220-145*y
    svg.append(f'<path d="M65 {Y}h700" stroke="#ccd5dd"/><text x="23" y="{Y+5}">{y:g}</text>')
for x in range(0,21,5):
    svg.append(f'<text x="{65+35*x}" y="331" text-anchor="middle">{x}</text>')
svg.append('<text x="415" y="366" text-anchor="middle">Dimensionless time</text><path d="M415 57V307" stroke="#555" stroke-dasharray="3,4"/>')
for arr,col,dash in [(f,'#005a86','none'),(g,'#b13819','8,4')]:
    pts=' '.join(f'{65+35*x:.2f},{220-145*y:.2f}' for x,y in zip(t,arr))
    svg.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.8" stroke-dasharray="{dash}"/><circle cx="415" cy="{220-145*arr[40]:.2f}" r="5" fill="{col}"/>')
open('trace.svg','w').write('\n'.join(svg+['</svg>','']))
