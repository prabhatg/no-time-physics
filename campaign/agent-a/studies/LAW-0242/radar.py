import numpy as np
from math import pi,sqrt
import mpmath as mp
def out(name,*v):print(name,*('%.11g'%x for x in v))
for n,offset in [(2,[.1,-.1]),(3,[5/200,-32/200,27/200])]:
    om=np.arange(1,n+1,dtype=float)
    y=om
    B=y@y
    center=om**2/B
    for q in [0.,.25]:
        f=1/(om**2-q)
        vals=[]
        for sign in [-1,1]:
            l=center+sign*np.array(offset)
            assert np.all(l>0) and abs(l.sum()-1)<1e-14
            z=l/om
            J=z@z
            R=l@f
            direct=l@np.linalg.solve(np.diag(om**2)-q*np.eye(n),np.ones(n))
            assert abs(R-direct)<1e-12
            mean=center@f
            radius=sqrt((J*B-1)*(center@(f-mean)**2))
            assert abs(R-mean)<radius+1e-12
            if n==2:assert abs(abs(R-mean)-radius)<1e-12
            if n==3:
                f0=om**-2
                g=f0-center@f0
                remain=f-mean-g*((g*center)@f/((g*center)@g))
                refined=sqrt((J*B-1)*(center@remain**2))
                assert abs(abs(R-mean)-refined)<1e-12
                radius=refined
            vals.append((J,R))
            out('arms q sign J R mean radius',n,q,sign,J,R,mean,radius)
        assert abs(vals[0][0]-vals[1][0])<1e-12
        assert (abs(vals[0][1]-vals[1][1])<1e-12)==(n==3 and q==0)
# Half length L=.2, sound speed .5. Resonance in independent reference units.
mp.mp.dps=50
L=mp.mpf('.2'); c=mp.mpf('.5')
for N in [1,4,64,512]:
    odd=np.arange(1,2*N,2)
    p=8/(pi*odd)**2
    omega=odd*pi*float(c/L)/2
    for beta in ([0,.75] if N==512 else [0]):
        weight=p.copy()
        weight[1:]*=1-beta
        R0=np.average(1/omega**2,weights=weight)
        duration=sqrt(3*R0)
        for z in [.01,.1,.5]:
            w=c*z
            n=4*(12/w**2-24*(1-mp.cos(w))/w**4-mp.sin(w)/w)
            Y=mp.sin(w)/w-mp.tan(z)/z
            ratio=float(Y/n)
            # matched half-gate equals arm light time
            length=sqrt(6*R0/(-16*ratio/5-1))
            out('modes loss z acoustic_time inferred_length ratio',N,beta,z,duration,length,ratio)
            if N==512 and beta==0 and z==.01:
                assert abs(duration/float(L/c)-1)<.01 and abs(length/float(L)-1)<.01
            # finite frequency relation evaluated independently with true normalization
            spectral=sum(p/(omega**2-float(w/L)**2))
            if N==512:
                assert abs(float(Y)-(float(mp.sin(w)/w)-1-float(w/L)**2*spectral))<1e-9
