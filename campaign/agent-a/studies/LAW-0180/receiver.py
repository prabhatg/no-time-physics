"""Gauge-invariant output loop after an open hop. J=N=e=1."""
import numpy as np
from math import factorial,cosh,sqrt
from modes import modes
def bounds(C):
    # E is a finite cosine series. Absolute coefficient sum ≤ sqrt(3*9)<9
    dx=.001
    t=np.arange(6001)/3000
    samples=C@np.stack([(-1)**i*t**(2*i)/float(factorial(2*i)) for i in range(25)])
    inv=np.linalg.inv(np.vander(np.arange(4)/3,4,increasing=True))
    a,b,c,d=inv@np.stack([samples[i:i+6000:3] for i in range(4)])
    top=np.max(abs(np.array([a,a+b/3,a+2*b/3+c/3,a+b+c+d])))
    return np.max(abs(samples)),top+9*4**4*dx**4/24+54*8**50/factorial(50)
W=np.arange(1,16,2)
for L in [32,64]:
    rows=list(modes(L))
    noise=np.zeros(8)
    for x0 in (6,7):
        coef=np.zeros((8,25))
        late=np.zeros((8,13))
        control=np.zeros(8)
        for k,q,w,A,d in rows:
            # loop coefficient i(q_x A_y - q_y A_x), impulse at mid y link
            j=q[:,0,None]*A[:,:,1]-q[:,1,None]*A[:,:,0]
            g=j*j*d[:,None]
            def average(t):
                return np.sinc(W[:,None]*t/(2*np.pi))/np.sinc(t/(2*np.pi))
            F=average(k[:,1])*average(k[:,2])*np.cos(k[:,0]/2)
            if x0==6:noise+=F**2@(w*g/2).sum(axis=1)
            control+=(F*np.cos((x0+.5)*k[:,0]))@(g*np.cos(w*12)).sum(axis=1)
            mask=-F*np.sin((x0+1)*k[:,0])
            H=j*A[:,:,1]*d[:,None]
            for i in range(13):
                late[:,i]+=mask@(H*np.cos((8+i)*w)).sum(axis=1)
            for i in range(25):
                coef[:,i]+=mask@H.sum(axis=1)
                H*=w*w
        print('L',L,'x',x0,'width lower envelope signal12 peak peak_t |ctrl| RMS n1 n2 pass')
        for m,C,S,V,c in zip(W,coef,late,noise,control):
            lo,hi=bounds(C)
            vmax=np.argmax(abs(S))
            ok=hi<1e-7 and abs(S[4])>=.001
            print(m,'%.9g %.9g %.9g %.9g %d %.9g %.9g %.5g %.5g'%(lo,hi,S[4],S[vmax],8+vmax,abs(c),sqrt(V+.01),(V+.01)*1e14,4*(V+.01)*1e14),ok)
        if x0==6:assert abs(control[2]-.01244687316)<1e-9
