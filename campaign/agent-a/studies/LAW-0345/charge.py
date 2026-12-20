"""Charged square. Calibrated response, independent spectral and Haar checks."""
import numpy as np
from math import exp, cos, sin, acosh, sinh, cosh, log, pi
I=np.eye(3,dtype=complex)
def full(m2,links):
    K=(m2+2)*np.eye(12,dtype=complex)
    for j,U in enumerate(links):
        a,b=np.s_[3*j:3*j+3],np.s_[3*((j+1)%4):3*((j+1)%4)+3]
        K[b,a]=-U
        K[a,b]=-U.conj().T
    return K

rate=.7
R=np.linalg.inv(full(.09,[I]*4)+rate**2*np.eye(12))
m2=np.linalg.inv(R)[0,0].real-rate**2-2
alpha=acosh(1+m2/2)
q=exp(-4*alpha)
print('mass2 alpha q',*(f'{x:.10f}' for x in [m2,alpha,q]))
def spectral(t):
    K=full(.09,[I,I,I,np.diag(np.exp(1j*t*np.array([1,-1,0])))])
    return np.array([np.sqrt(np.linalg.eigvalsh(K)).sum(),np.linalg.slogdet(K)[1]])
for t in [0,.4,1.2]:
    theta=(2*pi*np.arange(4)+t)/4
    current=-np.sum(np.sin(theta)/np.sqrt(m2+2-2*np.cos(theta)))/2
    score=-2*sin(t)/(cosh(4*alpha)-cos(t))
    print('angle current score',*(f'{z:.9f}' for z in [t,current,score]))
    for h in [1e-4,1e-5]:
        direct=(spectral(t-h)-spectral(t+h))/(2*h)
        err=max(abs(direct-[current,score]))
        print('step direct',h,*(f'{z:.8f}' for z in direct))
        assert err<1e-7
def rot(j,t):
    X=I.copy()
    X[j:j+2,j:j+2]=[[cos(t),sin(t)],[-sin(t),cos(t)]]
    return X
X,Y=rot(0,.4),rot(1,.7)
links=[X,Y,X.T,Y.T]
U=Y.T@X.T@Y@X
K=full(.09,links)
print('commutator normalized trace',f'{U.trace().real/3:.10f}')
for s in [0,rate]:
    a=acosh(1+(m2+s*s)/2)
    M=K+s*s*np.eye(12)
    F=2*cosh(4*a)*I-U-U.conj().T
    pred=np.array([np.linalg.det(F),4*sinh(4*a)/sinh(a)*np.linalg.inv(F).trace()])
    obs=np.array([np.linalg.det(M),np.linalg.inv(M).trace()])
    assert max(abs(pred/obs-1))<1e-10
    print('rate det trace_R',s,*(f'{z.real:.8f}' for z in obs))
def haar(n,copies=1):
    a,b=np.meshgrid(np.exp(2j*pi*np.arange(n)/n),np.exp(2j*pi*np.arange(n)/n))
    c=(a*b).conj()
    eig=np.stack([a,b,c])
    w=abs((a-b)*(a-c)*(b-c))**2/6
    # Four coupled oscillator eigenvalues per color from full twisted square
    for j in range(4):
        w/=np.prod(.09+2-2*np.cos((np.angle(eig)+2*pi*j)/4),axis=0)**copies
    return w.mean(),(w*(a+b+c)).sum()/(3*w.sum()), (w*(abs(a+b+c)**2-1)).sum()/(8*w.sum())
for n in (96,192):
    Z,p,_=haar(n)
    print('Haar n Z p area6',n,f'{Z:.12f}',f'{p.real:.12f}',f'{p.real**6:.11e}')
    assert abs(p-q/3)<1e-8 and abs(Z*(1-q*q)/q**3-1)<1e-8
for eps in [0,.5]:
    print('center_mixture tension',eps,f'{-log((1-eps)*q/3):.10f}')
for n in (96,192):
    Z,p,_=haar(n,2)
    print('double n Z p',n,f'{Z:.12f}',f'{p.real:.12f}')
    assert abs(p-(2*q+q*q)/3)<1e-8
for j in range(5):
    a=2**(-j)
    u=exp(-3*a*a/4)
    tension=-log((2*u+u*u)/3)/a**2
    print('a double_tension',a,f'{tension:.9f}')
assert abs(tension-1)<.001
def adj(q):
    A=q**4*(2/q+q*q)**2+(1-q**4)*(1+4*q**3/(1+q*q)+q**4)
    return (A-1)/8
for n in (96,192):
    for k,target in [(1,q*q/8),(2,adj(q))]:
        obs=haar(n,k)[2]
        print('n copies adjoint',n,k,f'{obs:.10f}')
        assert abs(obs-target)<1e-8
for j in range(7):
    u=exp(-3*4**(-j)/4)
    ratio=log(adj(u))/log((2*u+u*u)/3)
    print('a ratio',2**(-j),f'{ratio:.8f}')
assert abs(ratio-15/8)<.001
