"""Timing fit, Schwarzian and Bogoliubov tests. All averages use reception phase."""
from rays import *
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from scipy.linalg import svd
import numpy as np
ph=np.r_[four,2.40]
def detfit(om):
    y=echo(om,ph)[1]
    # Independent raw quadratures, physical gains swapped and unpermuted
    c,s=np.cos(y),np.sin(y)
    a=np.arctan2(s+.98*s,c+.98*c)
    b=np.arctan2(.98*s,c)
    def fit(y):
        M=np.array([np.outer([np.cos(q/2),-np.sin(q/2)],spin(x)).ravel() for x,q in zip(ph[:3],y[:3])])
        A=svd(M)[2][-1].reshape(2,2)
        A/=np.sqrt(np.linalg.det(A))
        r=phase(A@spin(ph))
        return A,(A*A).sum()/2,np.angle(np.exp(1j*(r[3:]-y[3:])))
    return fit(a),fit(b)
def backwards(om,y,delta=0):
    def leg1(sign,x):
        def neg(u,T):
            f,_,_,b,I,m=fields(u)
            th,j=np.split(T,2)
            return np.r_[rhs(u,th,delta)-sign*om*R*np.exp(delta*I)/(m*np.sqrt(f)),
                         -b*(np.cos(th)+delta*np.cos(2*th))]
        i=(1-sign)/2
        return np.split(iv(neg,np.r_[x,0*x],i,1-i)(i),2)
    t,a=leg1(1,y);p,b=leg1(-1,t)
    return p,np.exp(a+b)
def kmode(N):return np.fft.fftfreq(N,1./N)
def der(a):return np.fft.ifft(1j*kmode(len(a))*np.fft.fft(a)).real
def slack_spectral(p,y,r):
    # interpolate inverse at uniform emission phases
    P=p-p[0];A=np.r_[P,2*pi]
    t=CubicSpline(A,np.r_[y-P,0],bc_type='periodic')(y)
    F=CubicSpline(A,np.r_[r,r[0]],bc_type='periodic')(y)
    coeff=np.fft.fft(np.sqrt(F)*np.exp(.5j*t))/len(y)
    k=kmode(len(y))
    return np.sum(4*k*(k+1)*abs(coeff)**2)
def beta(p,K):
    m=np.arange(1,K+1);tot=0.
    for n in range(1,K+1):
        z=np.fft.fft(np.exp(-1j*n*p))/len(p)
        tot+=sum(abs(z[m])**2*m*m/n)
    return tot
def info(label,y,p,r,cut):
    a=np.mean(r*r);D=np.mean(der(np.log(r))**2);S=D-(a-1)
    assert min(r)>0 and abs(r.mean()-1)<1e-10
    s=slack_spectral(p,y,r)
    B=24*beta(p,cut)
    print(label,len(y),'a-1 D S spectral 24beta',a-1,D,S,s,B)
    return S,s,B
def channel(om,n,d=0.):
    y=2*pi*np.arange(n)/n
    p,r=backwards(om,y,d)
    S,s,B=info('base' if d==0 else 'delta',y,p,r,24)
    assert abs(S-s)<1e-9 and abs(S-B)<1e-9
    if d:return
    (A,a,er),(H,b,err)=detfit(om)
    assert max(abs(er))<1e-9 and abs(S)<1e-9 and abs(a-np.mean(r*r))<1e-9
    z=(a-1)/(a+1);m=np.arange(1,15)
    W=np.fft.ifft(r*np.exp(-1j*p))
    P=abs(W[m])**2/m
    assert max(abs(P-m*(1-z)**2*z**(m-1)))<1e-10
    assert max(abs(W[-m]))<1e-10
    # subtraction-free evaluation of line flux for the projective class
    vac=om/np.sqrt(1-C)*(a-1)/24
    print('timing',om,'a swapped raw, phase error, p2, lineE',a,b,*er,*err,P[1],vac)
    if n==2048:
        np.savetxt('flux%s.dat'%om,np.c_[y[::16],p[::16],r[::16]],fmt='%.14g')
    if om==.12 and n==2048:
        R2=np.roll(r,n//2);Rmean=(r+R2)/2
        V=np.mean((r-R2)**2)/4
        assert abs(a-np.mean(Rmean**2)-V)<1e-10
        print('mixed phase variance, mean-profile a-1, mean-map D',V,np.mean(Rmean**2)-1,np.mean(der(np.log(Rmean))**2))
        print('thermal excess units, hidden identical channel units', (a-1)*(1+np.pi**2),2*(a-1))
def rivals():
    om=.12
    Y=echo(om,ph)[1]
    N=32768;y=2*pi*np.arange(N)/N
    A=detfit(om)[0][0];V=np.linalg.inv(A)
    def rival(t,k):
        z=np.sin((t[:,None]-Y)/2)**2
        W=z.prod(1)
        D=sum(np.delete(z,j,axis=1).prod(1)*.5*np.sin(t-Y[j]) for j in range(5))
        q=t+.3*W*np.sin(k*t)/k
        g=1+.3*(D*np.sin(k*t)/k+W*np.cos(k*t))
        w=V@spin(q)
        return np.unwrap(phase(w)),g/(w*w).sum(0)
    for k in [8,32,128]:
        p,r=rival(y,k)
        a,b=rival(Y,k);m,l=rival(Y,0.5)
        assert max(abs(np.sin((a-ph)/2)))<1e-10 and max(abs(b-l))<1e-10
        print('rival k minR',k,min(r))
        S,s,B=info('hidden',y,p,r,4*k)
        print('finite spectral discrepancies',abs(S-s),abs(S-B))
if __name__=='__main__':
    for om in [.12,.37,1.1]:
        for n in [512,2048]:channel(om,n)
    for n in [512,2048]:channel(.12,n,.2)
    rivals()
