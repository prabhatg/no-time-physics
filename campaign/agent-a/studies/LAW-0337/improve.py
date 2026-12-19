"""Two independent integrations and a moment-canceling layer extension."""
from stable import regular,Cheb
from trace import form,rule
from scipy.special import gamma
from scipy.integrate import quad
from numpy.polynomial import chebyshev as ch
import numpy as np
from math import pi,sqrt
c=pi/24
def moment(p,k):
    return -gamma(p)*(p-1)*(2*p-3)*(2*p-1)/3*(4-2*p)**k
def symbol(p,k,m,channel):
    if channel=='T':
        poly=np.array([1,-12,55])/180 if m==1 else np.array([-15,795,-1265,-4459])/1512000
    else:
        poly=(np.array([0,-2*p*p+2*p,p*p+9*p-20])*4/15 if m==1 else
              np.array([0,505*p*p+55*p,-530*p*p-2830*p,241*p*p-1809*p+16800])/63000)
    radial=sum(v*gamma(j+.5)*gamma(1-2*p)/gamma(j+1.5-2*p)/2 for j,v in enumerate(poly))
    return -4*pi/sqrt(6)*moment(p,k)*c**(-p)*radial/((4+2*m-4*p)*(5+2*m-4*p))
def contour(rho,k,m,channel):
    # initial Mellin contour is 0<Re p<1/2. Shift after crossing the known poles.
    def along(re):
        def f(t):
            p=re+1j*t
            return (symbol(p,k,m,channel)*rho**(1.5-p)).real/pi
        return quad(f,0,60,epsabs=1e-11,epsrel=2e-13,limit=300)[0]
    def pole(u):
        d=.08*np.exp(2j*pi*(np.arange(64)+.5)/64)
        return -(d*np.array([symbol(u+h,k,m,channel) for h in d])*rho**(1.5-u-d)).mean().real
    val=along(2.16)+pole(2)+pole(1.5)+pole(1.75)
    if rho==4096:
        raw=along(.32)
        assert abs(raw-val)<1e-6,(raw,val)
    return val
def weights(z,k):
    # W, z W', z² W''. v_n multiplies z^n/n! inside exp(−z).
    v=np.array([1,-9,16,-8],float) if not k else np.array([4,-56,164,-176,64],float)
    e=np.exp(-z)
    out=[]
    for j in range(3):
        u=0
        for i in reversed(range(len(v))):u=v[i]+u*z/(i+1)
        out.append(e*u*z**j)
        v=np.r_[v[1:],0]-v
    return out
def run(N):
    A=regular(22,19,17)
    w=Cheb([.5,.5])
    t,a=rule(N)
    T=t[:,None]
    v=t[None,:];r=T*v
    dv=T**3*(1-T)*a[:,None]*a
    angle=2*t**2-1
    R=np.stack([(B+4*w*B.deriv())(angle) for B in A])
    def tt(h):return 24*ch.chebval(h*h/32-1,R).T
    h=.15
    P=v*v
    shape1=(55*P**2-12*P+1)/180
    shape2=(-15+795*P-1265*P**2-4459*P**3)/1512000
    err=np.max(abs(tt(h)/pi-h*h*shape1-h**4*shape2))
    print('small-q shear error',err)
    assert err<1e-6
    mu,g=rule(16)
    b0=(T*T-r*r)[:,:,None]
    rz=(r[:,:,None]*mu)**2
    ds=[1,16,256,4096,65536,262144,1048576]
    profiles=[]
    for q in [1,2,4,8]:
        y=q*q*rz/4
        f=form(y,y+q*q*b0/4)
        C=np.cos(np.sqrt(y))
        profiles.append([q,tt(t*q),*((v*v*4*pi*np.sum((i-1)*g,axis=2)) for i in (16*C*C-15,16*C*f-15,4*f*f-3))])
    rows=[]
    for rho in ds:
        z=rho*c*(T*T-r*r)**2
        pref=-4*rho**1.5/sqrt(6)*dv
        for k in (0,1):
            W,D,E=weights(z,k)
            for q,tt0,x,y,z2 in profiles:
                tensor=np.sum(pref*W*tt0)/(-q*q/2)
                scalar=np.sum(pref*(x*W+y*D+z2*E))/(1.5*q*q)
                rows.append([rho,k,q,tensor,scalar])
            if N>=400 and rho in [4096,65536]:
                # Raw z W', z² W'' weights correspond to −p, p(p+1).
                for m,S,H in [(1,shape1,4*P/15*((P-2)*E-(8*P+4)*D-20*P*W)),
                    (2,shape2,P/63000*((241*P*P-530*P+505)*E+(2050*P*P+2300*P+450)*D+16800*P*P*W))]:
                    for side,Q in [('T',S*W),('C',H)]:
                        direct=np.sum(pref*pi*T**(2*m)*Q)
                        alt=contour(rho,k,m,side)
                        print('rho rule m side direct Mellin',rho,k,m,side,'%.10g %.10g'%(direct,alt))
                        assert abs(direct-alt)<1e-6
                        if m==1 and rho==65536:
                            target=(-.5 if side=='T' else 1.5)+(1-k)*(6 if side=='T' else 24)*sqrt(6)/(5*pi*sqrt(rho))
                            assert abs(alt-target)<.001
    return np.array(rows)
def asymptote():
    for k in (0,1):
        r=[]
        for side,lead in [('T',-.5),('C',1.5)]:
            a,b=[contour(float(2**j),k,2,side)*2**(j/2)/lead for j in (60,80)]
            r.append((b-a)/np.log(2**20))
        print('relative log',k,*r)
        if not k:
            print('ratio',r[1]/r[0])
            assert abs(r[1]/r[0]-32)<.32
        else:print('auxiliary 1e-4 check',max(abs(np.array(r)))<.0001)
if __name__=='__main__':
    asymptote()
    X=run(320);Y=run(480)
    np.savetxt('shapes.dat',Y,fmt='%.11g')
    print('refinement primary',abs(X[X[:,0]<=65536]-Y[Y[:,0]<=65536]).max())
    print('refinement all',abs(X-Y).max())
    for rho in [65536,262144,1048576]:
        for k in (0,1):
            y=Y[(Y[:,0]==rho)&(Y[:,1]==k),3:]
            print('rho rule',rho,k,'max miss and split',abs(y-1).max(),abs(y[:,0]-y[:,1]).max())
    for coeff in [[1,-9,16,-8],[4,-56,164,-176,64]]:
        v=np.array(coeff)
        print('layers cost',coeff,v@v)
        for z in [.1,1,4]:
            p=np.exp(-z)*z**np.arange(len(v))/np.array([1,1,2,6,24][:len(v)])
            print('z and variance',z,p@(v*v)-(p@v)**2)
