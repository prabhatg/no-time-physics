from match import A,m,yuk,v,G,split
from math import sqrt,pi
import numpy as np
# leading heavy-doublet EW + exact real tree mixing
M=float(m);V=float(v);mn=.939;mu=mn*M/(mn+M)
print('N ratio norm gapMeV chargedMeV |gh| Higgs_cm² heavy_s_est coldR')
for n in [1250,10000,1555850]:
    Y=.32 if n==1555850 else float(yuk(A(n)))
    for t in (0,1,-1):
        u=V*Y/sqrt(2*(1+t*t));w=u*t
        h=np.array([[0,M,u],[M,0,w],[u,w,n]])
        eig,O=np.linalg.eigh(h)
        a,b,c=np.argsort(abs(eig))
        d=1e3*(abs(eig[b])-abs(eig[a]))
        g=abs(2*(O[0,a]*u+O[1,a]*w)*O[2,a]/V)
        sigma=mu**2/pi*(g*.30*mn/V/125**2)**2*3.89379e-28
        width=Y**2*n/(8*pi)*(1-(M/n)**2)**2
        ratio=(n/M)**1.5*np.exp(-(n-M)/41)/4
        if not t:
            gap,der=split(A(n),A(str(Y)))
            assert abs(d-1e3*float(gap))<1.e-6 and abs(g-float(der))<1.e-11
        print(n,t,*('%.8g'%r for r in [Y,d,355+1e3*(M-abs(eig[a])),g,sigma,6.5821196e-25/width,ratio]))
