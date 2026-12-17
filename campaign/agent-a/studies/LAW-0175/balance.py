import numpy as np
from math import gamma,pi,sqrt
raw=np.loadtxt('counts.dat')
M=np.loadtxt('maxima.dat')
print('N, probe, raw, corrected, spatial Einstein target, raw and corrected residuals (each with SEM)')
for N in (32768,262144):
    i=raw[:,0]==N
    _,u,v,L,U,V=raw[i].T
    R=(N*3/(2*pi))**.25
    A=L/(4*pi*R**2*sqrt(3)/10)
    vol=M[i]/(4*pi/3*R**3*(3/pi)**.25*gamma(.25)/4)
    print(N,'maximal volume flat %.7f'%vol[:64].mean())
    B=2*u/15+4*v/5
    E=np.sqrt((1+2*v)/(1+B))
    print('area normalized variation RMS per record %.6f'%np.mean((A-E)**2)**.5)
    H=A-2*vol/3
    P=.4*V
    # Independent plus/minus rows. Standard errors on differences keep within-record covariances.
    def sec(y,x):
        a=x.max()
        return (y[x>0]-y[x<0])/(2*a)
    for name in ['u','v','scalar-flat']:
        def test(y):
            if name=='u':return sec(y,u)
            if name=='v':return sec(y,v)
            return 3*sec(y,u)+sec(y,v)
        print(N,name,*['%.6f+/-%.6f'%(d.mean(),d.std(ddof=1)/8) for d in map(test,[A,H,P,A-P,H-P])])
        print('continuum raw and count secants %.6f %.6f'%(test(E).mean(),test(.4*v/(1+B)).mean()))
