"""Response normalized by G m^2, one coordinate unit per arm. Convention exp(-i omega t)."""
import numpy as np, csv, math
from numpy import pi,sqrt,exp,cos,sin
from scipy.special import roots_legendre
from functools import lru_cache
m=1.e-5;hub=1.6*m;om=.4;A=.001;h=1e-15
gaps=np.array([.00015624694812288453,.00042603428175664107])
def table(file,names):
    f=open(file+'.csv','w',newline='')
    w=csv.writer(f,lineterminator='\n');w.writerow(names.split())
    return f,lambda *x:w.writerow(x)
def data(file):
    with open(file+'.csv') as f:return list(csv.DictReader(f))
def sinc(x):return np.sinc(x/pi)
def smear(x):return sinc(.06*x)**6
@lru_cache(None)
def rule(n):return roots_legendre(n)
def grid(K,step):
    N=round(K/(step*8));x,w=rule(8);a=K/N
    return ((np.arange(N)[:,None]+(x+1)/2)*a).ravel(),np.tile(w*a/2,N)
def profiles(t,e):
    S=sinc(t)
    return 2*(1-e*e)*S,2*e*S-1j*t*sinc(t/2)**2
def local(k,n,e=.2):
    v,b=rule(n);w=b/2
    out=[]
    for a in np.array_split(k,1+len(k)//256):
        u,t=profiles(a[:,None]*v,e)
        shape=smear(a)[:,None]**2
        mat=np.stack([u**2,abs(t)**2,u*t.real],axis=1)*shape[:,None]
        out.append(mat@np.stack([w,w*v*v,w*v**4,w*(1-v*v)**2],axis=1))
    return np.concatenate(out)
def angular(k,n,D):
    v,b=rule(n)
    F=b*(1-v*v)**2*2
    vals=[]
    for a in np.array_split(k,1+len(k)//128):
        y=a[:,None]*v
        vals.append((cos(y*D)*sinc(y)**2)@F*smear(a)**2)
    return np.hstack(vals)
def pv(k,d,w,val,fw):
    a=d.sum()
    y=((val-fw)/(k*k-w*w))@d+fw*np.log((a-w)/(a+w))/(2*w)
    return y*2/pi+1j*fw/w
def realspace(w,D,n=64):
    # convolution of two uniform equilibrium link profiles gives 2-|s|.
    x,b=rule(n)
    r=D+np.r_[x-1,x+1]
    weight=np.r_[b*(1+x),b*(1-x)]
    return np.sum(weight*exp(1j*w*r)*(24-24j*w*r-8*(w*r)**2)/r**5)*smear(w)**2
def static(D):
    x,b=rule(72)
    r=D+np.r_[x-1,x+1];W=np.r_[b*(1+x),b*(1-x)]
    C=W@(24/r**5)
    return C,W@(4/r**3)-2*.06**2*C
def dispersion():
    f,put=table('self','K step mu component w stiffness mass direct real imag difference portImag')
    g,row=table('cross','D K step mu w staticDisp staticDirect inertiaDisp inertiaDirect real imag exactReal exactImag error')
    for K,step,n in [(48,.08,192),(72,.04,320),(96,.04,448),(192,.04,768),(288,.02,1152)]:
        k,d=grid(K,step)
        L=local(k,n)
        local_w=np.arange(1,5)/5
        for w in [*local_w,.5]:
            Lw=local(np.array([w]),128)[0]
            for j,name in enumerate(['EE','HH','EH']):
                t0,t1,t2,C=L[:,j,:].T
                k0=d@(k**4*t2)*2/pi
                mass=d@(k**2*(t2-2*t1))*2/pi
                z=w*w;fw=w**6*Lw[j,3]
                direct=pv(k,d,w,k*k*(k**4*t2-2*k*k*z*t1+z*z*t0),fw)
                remainder=pv(k,d,w,z*z*k*k*C,fw)
                defect=abs(direct-k0-z*mass-remainder)
                put(K,step,n,name,w,k0,mass,direct.real,remainder.real,remainder.imag,defect,om**4*w*Lw[j,3])
                if K==288 and name=='EE':print('self',w,k0,mass,remainder,defect)
        for D in [4,5]:
            C=angular(k,n,D)
            a,b=static(D)
            ca=d@(k**4*C)*2/pi;cb=d@(k*k*C)*2/pi
            for w in [.2,.4,.5,.6,.8]:
                direct=realspace(w,D)
                z=pv(k,d,w,k**6*C,w**6*angular(np.array([w]),96,D)[0])
                row(D,K,step,n,w,ca,a,cb,b,z.real,z.imag,direct.real,direct.imag,abs(direct-z))
                if w==.6:print('cross',K,D,ca-a,cb-b,z,abs(z-direct))
    f.close();g.close()
if __name__=='__main__':dispersion()
