"""LAW-0497 independent photon audit. Deterministic. Frequencies are angular."""
from math import exp, log, sqrt, pi, erfc, sin, cos
from statistics import NormalDist,mean,stdev,pstdev
Z=NormalDist().inv_cdf(1-.05/6)
print('two-sided .05/3 threshold %.8f'%Z)
def check(obs,sd,m):
    z=(obs-m)/sd
    print('prediction %.5f difference/scale %+.5f log-relative-if-normal %.6g'%(m,z,-.5*z*z))

# Tomm et al. Nature Phys. 19, DOI 10.1038/s41567-023-01997-6
print('Tomm QD ps mean and SD over heterogeneous durations')
for m in [0,2*37.5,4*37.5]:check(144.02,26.90,m)
print('Tomm empty cavity ps')
check(29.2,sqrt(.4**2+2.4**2),31.7)
T=37.5
def angular(ghz):return 2*pi*ghz*.001
k=angular(20.1)
g=angular(4.62)
print('Tomm k/g^2 %.6f ps 4T %.6f ps'%(k/g**2,4*T))
# Fig.1, Eq.1 at zero QD-cavity detuning.  sigma = field-amplitude
# time-domain Gaussian width. u = sigma * angular detuning.
def qd(w,n,cavity=True):
    sigma=w*T
    a=[]
    for j in range(n+1):
        u=10*j/n
        f=u/sigma
        if cavity:
            r=(f*f-g*g-.5j*k*f)/(f*f-g*g+.5j*k*f)
            dt=k*(f*f+g*g)/((f*f-g*g)**2+(.5*k*f)**2)
        else:
            r=(f-.5j/T)/(f+.5j/T)
            dt=(1/T)/(f*f+(.5/T)**2)
        b=(.5 if j in (0,n) else 1)*exp(-.5*u*u)
        a.append((f,b*r,b*b,dt))
    # unnormalized centroid via Parseval on positive half-axis
    den=sum(b for f,c,b,d in a)+.25
    centroid=(sum(b*d for f,c,b,d in a)+.25*a[0][-1])/den
    def amp(t):
        v=d=0.
        for f,c,_,_ in a:
            x=f*t
            y=cos(x)
            z=sin(x)
            v+=c.real*y+c.imag*z
            d+=f*(c.imag*y-c.real*z)
        return v,d
    # Find dominant intensity maximum by grid then derivative root.
    step=4
    t=max(range(-200,600,step),key=lambda t:amp(t)[0]**2)
    lo,hi=t-step,t+step
    for _ in range(50):
        mid=(lo+hi)/2
        v,d=amp(mid)
        if v*d>0:lo=mid
        else:hi=mid
    return mid,centroid
for w in [1.3,2.2,4.1,9.6,26.]:
    for flag in (False,True):
        x=qd(w,256,flag)
        y=qd(w,512,flag)
        assert max(abs(a-b) for a,b in zip(x,y))<1e-8
        print('sigma*Gamma %.1f %s peak %.5f centroid %.5f ps'%(w,'QD+cavity' if flag else 'simple',*y))
# N. Tomm et al., Zenodo 7610568 Fig1c___estimatedDelays+FWHM_g1.txt
# Columns 1 and 2, ps. Source file MD5 0f57be0e28fef4281a7a5fd298ec37df.
data=[(81.8569878027293,94.5435882246505),(137.089435787889,160.028182299145),
(198.036902547026,172.639325082630),(256.720492729556,107.894410557745),
(315.113383845872,141.694903454521),(365.231301517403,136.683555016698),
(430.044138281820,130.320873292752),(519.860616135255,169.104090576729),
(597.826241293903,168.444252994700),(803.821968963980,165.787794688930),
(1625.69661538768,164.649437016884),(135.092436435821,116.474812093449)]
Y=[y for _,y in data]
print('mean %.5f sample sd %.5f population sd %.5f'%(mean(Y),stdev(Y),pstdev(Y)))
print('FWHM in ps, measured peak, one-pole peak, cavity peak, cavity centroid, measured minus cavity peak')
rows=[]
for pulse,y in data:
    w=pulse/(2*sqrt(log(2))*T)
    p0=qd(w,512,False)[0]
    p,c=qd(w,512)
    assert max(abs(a-b) for a,b in zip(qd(w,256),(p,c)))<1e-8
    rows.append([y,y-75,y-150,y-p0,y-p])
    print('%.4f %.4f %.4f %.4f %.4f %+.4f'%(pulse,y,p0,p,c,y-p))
for name,err in zip(['0','2T','4T','single pole','cavity'],zip(*rows)):
    print('forecast %s mean residual %+.4f rms %.4f ps'%(name,mean(err),sqrt(mean(x*x for x in err))))
print('Rb ns long-pulse mismatch only')
for m in [0,52,104]:check(42,2,m)
# Bourgain et al. Eqs 2-3. Dimensionless u=t/T, T=26 ns.
# real and imaginary parts of rho_eg and excited-state population.
# Include off-resonance subtraction as a sensitivity test (reference unspecified).
def rb(s,alpha,h,det=0,port=False):
    T=26.
    w=66/T
    o=sqrt(s/2)
    a=2*pi*alpha*1e-6*T*T
    def G(t):return exp(-.25*(t/w)**2)
    def rhs(t,x,y,p):
        d=det-a*t
        v=G(t)*o
        return (-.5*x-d*y,d*x-.5*y+v*(p-.5),-p-v*y)
    def advance(Y,k,h):
        return tuple(x+u*h for x,u in zip(Y,k))
    X=(0.,0.,0.)
    pts=[]
    for i in range(round(96/h)+1):
        t=i*h-32
        x,y,p=X
        z=(G(t)**2+4*G(t)*y/o+4*p/o**2) if port else p
        pts.append((t,z))
        k1=rhs(t,*X)
        k2=rhs(t+.5*h,*advance(X,k1,.5*h))
        k3=rhs(t+.5*h,*advance(X,k2,.5*h))
        k4=rhs(t+h,*advance(X,k3,h))
        X=tuple(u+h*(b+2*c+2*d+e)/6 for u,b,c,d,e in zip(X,k1,k2,k3,k4))
    centroid=sum(t*z for t,z in pts)/sum(z for _,z in pts)
    # Unweighted L2 Gaussian with free amplitude and standard deviation.
    # Stationarity equations for center and variance on the real line.
    m,v=centroid,w*w
    for it in range(120):
        A=B=C=0.
        for t,z in pts:
            y=z*exp(-.5*(t-m)**2/v)
            A+=y;B+=y*t;C+=y*t*t
        p=B/A
        q=2*(C/A-p*p)
        if max(abs(p-m),abs(q-v))<1e-12:break
        m,v=p,q
    else:raise RuntimeError('fit stalled')
    return T*p,T*centroid
for s,alpha,det,port in [(1e-7,0,0,False),(.1,0,0,False),(.1,5,0,False),(.1,5,.12,False),(.1,5,-.12,False),(.1,5,2,False),(.1,5,-2,False),(1e-7,0,0,True),(.1,5,0,True)]:
    coarse=rb(s,alpha,1/64,det,port)
    fine=rb(s,alpha,1/128,det,port)
    assert max(abs(x-y) for x,y in zip(coarse,fine))<1e-8
    print('Rb s %.2g chirp %.1f det %.2f port %s fit %.7f centroid %.7f ns'%(s,alpha,det,port,*fine))
