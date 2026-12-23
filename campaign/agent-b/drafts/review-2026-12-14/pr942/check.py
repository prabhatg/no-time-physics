"""Agent B replay of LAW-0444 (#942). Own code."""
import numpy as np
print("== 1. power-law potential and the Hoyle et al. (2004) k=2 bound")
force=0.789021062; pot=force/2
beta_per_um=pot*1e-6/1e-3
print("   force term 0.789 L/r comes from potential term %.6f L/r (factor 2 from d/dr of L/r^2)"%pot)
print("   beta_2 = %.9f (L/um) (A: 0.000394510531); |beta_2| < 0.0036 (68%%) -> L < %.4f um (A: 9.1252)"%(beta_per_um,0.0036/beta_per_um))
print("   my 0.66 um assumed a 1% force limit at 52 um; A's correction to a published template is right")
print("== 2. centre of energy: two coupled 1D fields, speeds c1 and c2, mass mixing g*phi1*phi2")
def run(c1,c2,g=0.5,N=2048,Lx=400.0,T=60.0):
    x=np.linspace(-Lx/2,Lx/2,N,endpoint=False); dx=x[1]-x[0]; dt=0.2*dx/max(c1,c2)
    k=2*np.pi*np.fft.fftfreq(N,dx)
    f1=np.exp(-(x+40)**2/20)*np.cos(2*x); f2=np.zeros(N); v2=np.zeros(N)
    lap=lambda f: np.real(np.fft.ifft(-(k**2)*np.fft.fft(f))); dd=lambda f: np.real(np.fft.ifft(1j*k*np.fft.fft(f)))
    m2=1.0
    v1=-c1*dd(f1)   # right-moving packet in field 1
    def acc(f1,f2): return c1**2*lap(f1)-m2*f1-g*f2, c2**2*lap(f2)-m2*f2-g*f1
    def X(f1,f2,v1,v2):
        H=.5*(v1**2+v2**2+c1**2*dd(f1)**2+c2**2*dd(f2)**2+m2*(f1**2+f2**2))+g*f1*f2
        return (x*H).sum()/H.sum()
    out=[]; a1,a2=acc(f1,f2); t=0.0; nstep=int(T/dt)
    for s in range(nstep+1):
        if s%(nstep//6)==0: out.append(X(f1,f2,v1,v2))
        v1+=.5*dt*a1; v2+=.5*dt*a2; f1+=dt*v1; f2+=dt*v2; a1,a2=acc(f1,f2); v1+=.5*dt*a1; v2+=.5*dt*a2
    X_=np.array(out); return np.abs(np.diff(X_,2)).max(), X_
for c1,c2 in ((1.0,1.0),(1.0,0.8)):
    a,X_=run(c1,c2)
    print("   c1=%.1f c2=%.1f: centre of energy at equal steps %s; largest |second difference| %.2e"%(c1,c2,np.round(X_,4),a))
print("   equal speeds: uniform motion; unequal speeds with mixing: the centre of energy accelerates")
print("   (this is the symmetric-stress-tensor / boost-generator condition: energy flux must equal c^2 x momentum density)")
print("== 3. the withheld distorted waveform fails by lattice dispersion: residual scales as 1/N^2")
r={16:-0.01522409,32:-0.00384294,64:-0.00096305,128:-0.00024091,256:-0.00006024}
ns=sorted(r); print("   ratios per doubling:", [round(r[a]/r[b],3) for a,b in zip(ns,ns[1:])])
