"""From the transverse transfer pole to a real-time aperture."""
import numpy as np
from math import factorial,comb
m=.1
beta=1/(np.cosh(8*np.arcsinh(m/2))-1)
for L in (32,64):
    a=np.arange(L//2+1)*2*np.pi/L
    x,y,z=np.meshgrid(a,a,a,indexing='ij',sparse=True)
    def mult(s):return np.where((s==0)|(s==np.pi),1.,2.)
    d=mult(x)*mult(y)*mult(z)/L**3
    D=4*np.sin(x/2)**2+4*np.sin(y/2)**2
    w=2*np.arcsinh(.5*np.sqrt(D+4*np.sin(z/2)**2))
    G=D*d/np.sinh(np.where(w,w,1))*w
    def sinc(u,n):
        return np.sinc(n*u/(2*np.pi))/np.sinc(u/(2*np.pi))
    for n in (1,5):
        F=np.cos(x/2)*sinc(y,n)*sinc(z,n)
        for r in (6,7):
            h=G*F*np.cos((r+.5)*x)
            ts=np.r_[np.arange(65)/32,12.]
            signal=np.array([np.sum(h*np.cos(w*t)) for t in ts])
            t=np.arange(9)/8
            B=np.array([comb(8,i)*t**i*(1-t)**(8-i) for i in range(9)]).T
            coef=np.linalg.solve(B,np.stack([signal[i:i+57:8] for i in range(9)]))
            bound=np.max(abs(coef))+abs(h).sum()*(.25*w.max())**9/(9*8**9)
            for b in [beta,beta+.04229090343]:
                var=(G*w*F**2).sum()/(2*b)+.01
                print(L,n,r,'beta %.8g early %.8g bound %.8g late %.8g RMS %.8g N %.6g pass'%(b,max(abs(signal[:-1]))/b,bound/b,signal[-1]/b,np.sqrt(var),var*1e14),bound/b<1e-7 and abs(signal[-1]/b)>=.001)
