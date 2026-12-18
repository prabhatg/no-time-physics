"""LAW-0301 raw Poisson histograms. Outputs dimensionless action and joint test."""
import numpy as np,lzma,sys
from pathlib import Path
from scipy.special import j1,expit
from math import pi,sqrt,comb
from inverse import D,U,c,S,mass,P0,P1,C
D,U,c,S,mass,P0,P1=map(float,(D,U,c,S,mass,P0,P1))
# logistic quadrature over the continuous mass, plus the isolated pole
def mu(step):
    q=np.arange(-40,40,step)
    s=U*expit(q)
    k=D-1/s-c*q
    w=step*c*s*expit(-q)/(k*k+(pi*c)**2)
    return np.r_[s,S],np.r_[w,mass]
def tail(t,step=.125):
    s,w=mu(step)
    x=t[:,None]*np.sqrt(s)
    return -((j1(x)/np.where(x>0,x,1))*s)@w/(4*pi)
if __name__=='__main__':
    s,w=mu(.125)
    for j,ref in zip(range(-2,2),[1,1/D,P0,P1]):
        val=w@s**j
        print('moment',j,'%.11g'%val)
        assert abs(val-ref)<1e-10
    for m in (128,512,2048):
        rows=[np.fromstring(x,sep=' ') for x in lzma.open(Path(sys.argv[1])/('raw%d.xz'%m),'rt')]
        assert len(rows)==1024
        n=max(map(len,rows))-1
        dat=np.array([np.pad(x,(0,n+1-len(x))) for x in rows])
        j=np.arange(n)
        B=np.array([[comb(k,i) for k in range(n)] for i in range(11)],dtype=np.longdouble)
        for r in [1,1.375,1.5,2,4,8]:
            eps=r**-4
            T=(24*j/pi)**.25/r
            approx=tail(T)
            assert max(abs(approx-tail(T,.0625)))<1e-10
            approx[0]=-P1/(8*pi)+P0*r*r/(2*pi*sqrt(6))
            table=B*np.array([eps**i*(1-eps)**np.maximum(j-i,0) for i in range(11)])
            fit=np.array([np.longdouble(t.str(24,radius=False)) for t in C])@table
            for name,v in [('direct',approx),('eleven',fit/D)]:
                actions=(dat[:,0]/D-eps*(dat[:,1:]@v))/r**2
                mean=actions.mean()
                var=actions.var(ddof=1)
                ratio=mean/sqrt(24*pi*m)
                print(m,r,name,'mean var ratio','%.8g %.8g %.8g'%(mean,var,ratio),bool(sqrt(var)<mean and abs(ratio-1)<.2))
                if '--save' in sys.argv:
                    np.savetxt('sample%d_%s_%s.txt'%(m,r,name),actions)
