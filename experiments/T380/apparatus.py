"""Two-state local scatterers on a finite periodic chain with a Ramsey path label."""
import math
import numpy as np

def configure(test):
    design=[(0,0.,4.,.25,.75),(8,.18,4.,.25,.75),(14,.39,6.,.28,.62),(17,-.34,4.,.28,.62),(12,.52,3.,.21,.86),(10,.33,5.,.42,.42)]
    return [dict(n=n,k=k,w=w,a=a,b=b,N=192,aperture=6) for n,k,w,a,b in design]

def launch(c):
    x=np.arange(c['N'])-c['N']//2
    env=np.exp(-x*x/(4*c['w']**2)+1j*c['k']*x)
    env/=np.linalg.norm(env)
    return env[:,None]*np.array([math.sqrt(.7),1j*math.sqrt(.3)])[None,:]

def transport(c,angles,local):
    psi=launch(c); n=c['n']
    if local:
        for theta in angles:
            co,si=math.cos(theta),-1j*math.sin(theta)
            for _ in range(n):
                right=co*psi[:,0]+si*psi[:,1]
                left=si*psi[:,0]+co*psi[:,1]
                psi[:,0]=np.roll(right,1); psi[:,1]=np.roll(left,-1)
        return psi
    # Independent spectral forecast. Cayley-Hamilton powers of each unimodular 2x2 transfer.
    q=2*math.pi*np.fft.fftfreq(c['N']); F=np.fft.fft(psi,axis=0)
    for theta in angles:
        w=np.arccos(np.cos(q)*math.cos(theta))
        A=np.sin(n*w)/np.sin(w); B=np.sin((n-1)*w)/np.sin(w)
        co,si=math.cos(theta),-1j*math.sin(theta)
        s0=np.exp(-1j*q)*(co*F[:,0]+si*F[:,1])
        s1=np.exp(1j*q)*(si*F[:,0]+co*F[:,1])
        F=A[:,None]*np.stack((s0,s1),axis=1)-B[:,None]*F
    return np.fft.ifft(F,axis=0)

def reading(test,c,measure=False):
    a,b=c['a'],c['b']
    if test in ('T380','T381','T382'):
        arms=([a],[b]) if test=='T380' else ([a,b],[b,a])
        s,t=[transport(c,arm,measure) for arm in arms]
        if measure:
            # Read amplitude differences in output ports after the final balanced splitter.
            real=(np.linalg.norm((s+t)/2)**2-np.linalg.norm((s-t)/2)**2)
            imag=(np.linalg.norm((s-1j*t)/2)**2-np.linalg.norm((s+1j*t)/2)**2)
            overlap=real+1j*imag
        else: overlap=np.vdot(s,t)
        if test=='T382': return overlap.imag,0.
        return abs(overlap),1.
    psi=transport(c,[a,b],measure)
    prob=np.sum(abs(psi)**2,axis=1); x=np.arange(c['N'])-c['N']//2
    if test=='G443':
        # Rival treats swapping the order of two equally long media as an innocuous exchange.
        reverse=transport(c,[b,a],False); alt=np.sum(x*np.sum(abs(reverse)**2,axis=1))
        return np.sum(x*prob),alt
    # A calibrated optical mask counts return probability in thirteen independently marked cells.
    origin=np.sum(abs(launch(c))**2,axis=1)
    return sum(prob[abs(x)<=c['aperture']]),sum(origin[abs(x)<=c['aperture']])
