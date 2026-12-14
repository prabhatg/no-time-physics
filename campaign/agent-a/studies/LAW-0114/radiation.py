"""Independent transverse quadrature, slow source, conserved effective multipole."""
from common import *
qs=[0.,1e-5,.01,.25,1.]
def basis(n):
    z,w=np.polynomial.legendre.leggauss(n)
    ph=np.tile(np.arange(n*2)*pi/n,n)
    z=np.repeat(z,2*n)
    e=np.array([z*cos(ph),z*sin(ph),-sqrt(1-z*z)]).T
    b=np.array([-sin(ph),cos(ph),0*ph]).T
    def dy(u,v):return (u[:,:,None]*v[:,None,:]).reshape(-1,9)
    ee=dy(e,e);bb=dy(b,b)
    return (ee-bb).T,(dy(e,b)+dy(b,e)).T,(ee+bb).T,np.repeat(w,2*n)/(4*n)
def flux(D,n):
    plus,cross,trace,w=basis(n)
    t=[];b=[]
    x=D.reshape(-1,9)
    for j in range(0,len(x),64):
        a=x[j:j+64]
        t.extend(((a@plus)**2+(a@cross)**2)@w/4)
        b.extend((a@trace)**2@w/4)
    d=np.trace(D,axis1=-2,axis2=-1)
    F=np.sum(x*x,axis=1)-d*d/3
    err=max(abs(t-F/5).max(),abs(b-F/30-d*d/9).max())/max(1.,abs(F).max())
    assert err<1e-9
    return np.array(t),np.array(b),err
def orbit(e,n):
    # GM=1, a_orbit=1; time mean anomaly. Dimensionless shape only.
    M=2*pi*np.arange(n)/n
    E=M.copy()
    for j in range(9):E-=(E-e*sin(E)-M)/(1-e*cos(E))
    r=1-e*cos(E);z=0*E
    x=np.array([cos(E)-e,sqrt(1-e*e)*sin(E),z]).T
    v=np.array([-sin(E),sqrt(1-e*e)*cos(E),z]).T/r[:,None]
    acc=-x/r[:,None]**3
    jerk=-v/r[:,None]**3+3*x*(v*x).sum(1)[:,None]/r[:,None]**5
    dy=lambda u,v:u[:,:,None]*v[:,None,:]
    A=dy(jerk,x)+3*dy(acc,v)
    D=A+A.transpose(0,2,1)
    freq=np.fft.fftfreq(n,1/n)
    reference=np.fft.ifft(np.fft.fft(dy(x,x),axis=0)*(1j*freq[:,None,None])**3*(abs(freq[:,None,None])<n//4),axis=0).real
    err=np.max(abs(reference-D))/np.max(abs(D))
    assert err<1e-7
    return D,err
def binaries():
    f,put=table('orbit','e samples sky tensor scalar ratio analytic skyError derivativeError')
    for e in (0.,.088,.6):
        for n,g in [(512,12),(2048,52)]:
            D,err=orbit(e,n)
            t,b,y=flux(D,g)
            check=32/5*(1+73*e**2/24+37*e**4/96)/(1-e**2)**3.5
            assert abs(t.mean()/check-1)<1e-7
            put(e,n,2*g*g,t.mean(),b.mean(),b.mean()/t.mean(),check,y,err)
            if n==2048:print('binary',e,t.mean(),b.mean()/t.mean(),y,err)
            if n==2048 and e==.088:R=b.mean()/t.mean()
    f.close()
    f,w=table('benchmarks','q static light gammaMinus1 pulsarRatio cassiniPull pulsarPull speedOffset')
    for q in qs:
        B=1-q+q*R
        w(q,1,1-q,-2*q,B,(-2*q-2.1e-5)/2.3e-5,(B-.999963)/.000063,0)
    f.close()
    print('conditional upper q',(.000046-.000021)/2,(.000037+.000126)/(1-R))
def pulse(t,k):
    w=2*pi/32
    y=sum(c*(j*w)**k*cos(j*w*t+k*pi/2) for j,c in enumerate([10,-15,6,-1]))/32
    return np.where((t>0)&(t<32),y,0.)
def spectrum(n,T):
    dt=T/n
    u=pulse(dt*np.arange(n),3)
    energy=dt/n*abs(np.fft.rfft(u))**2
    energy[1:-1]*=2
    freq=2*pi*np.arange(1,len(energy))/T
    assert abs(energy.sum()-dt*u@u)<1e-12 and energy[0]<1e-20
    y=energy[1:]/(freq*h)
    return energy.sum(),y.sum(),y@(1/np.tanh(freq/.5))
def waves():
    matrices={'sphere':np.eye(3),'plus':np.diag([1.,-1,0]),'shear':np.array([[0.,1,0],[1,0,0],[0,0,0]]),'arm':np.diag([1.,0,0]),'paid':np.zeros((3,3))}
    f,w=table('radiation','source q amplitude grid span energy modeQuanta minusLogV visibility warmMinusLogV reversedMinusLogV')
    g,v=table('strain','source q retarded hplus hcross breathing xArm yArm diagonal')
    for name,M in matrices.items():
        t,b,err=flux(M[None],16)
        for q in qs:
            scale=(1-q)*t[0]+q*b[0]
            if scale<1e-25:scale=0.
            for a0 in (.1,1.,-1.):
                last=None
                for n,span in [(1024,128),(2048,128),(4096,128),(8192,256),(16384,512)]:
                    E,num,warm=np.array(spectrum(n,span))*a0**2*scale
                    if span==128 and last:assert abs(num/last-1)<1e-5
                    last=num
                    w(name,q,a0,n,span,E,num,num/2,exp(-num/2),warm/2,num*2)
                    if span==512 and a0==1 and name in ('sphere','plus'):print(name,q,E,num,exp(-num/2))
            for u in np.arange(-4.,36.25,.25):
                d=pulse(u,2)/1000
                plus=(1-q)*(M[0,0]-M[1,1])*d
                cross=(1-q)*2*M[0,1]*d
                breathe=q*(M[0,0]+M[1,1])*d
                v(name,q,u,plus,cross,breathe,(breathe+plus)/2,(breathe-plus)/2,(breathe+cross)/2)
    f.close();g.close()
if __name__=='__main__':binaries();waves()
