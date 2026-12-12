"""Radially reduced classical brackets on smooth off-shell periodic data."""
import numpy as np,csv
def trial(n,lapse_scale,amplitude,phase):
    r=2*np.pi*np.arange(n)/n
    def d(x):return np.fft.ifft(1j*np.fft.fftfreq(n,1/n)*np.fft.fft(x)).real
    def integral(x):return 2*np.pi*x.mean()
    R=3+.42*np.sin(2*r+phase)
    L=1.3+.27*np.cos(3*r)
    p=.31*np.cos(2*r-.1)
    q=.24*np.sin(r+phase)
    u=amplitude*np.sin(2*r+.17)
    v=.42*np.cos(2*r)
    R1=d(R)
    lam=.0012
    h=lapse_scale
    W=(v*v/R**2+R**2*d(u)**2)/(2*L)
    def normal(N):
        g=d(N)
        kin=-p*q/R+L*p*p/(2*R**2)
        value=integral(N*(kin-R1**2/(2*L)-L/2+lam*L*R**2/2+h*W)-g*R*R1/L)
        a=N*(p*p/(2*R**2)+R1**2/(2*L**2)-.5+lam*R**2/2-h*W/L)+g*R*R1/L**2
        b=N*(p*q/R**2-L*p*p/R**3+lam*L*R+h*(-v*v/R**3+R*d(u)**2)/L)-g*R1/L+d((N*R1+g*R)/L)
        c=-h*d(N*R**2*d(u)/L)
        return value,np.array([a,b,c]),np.array([N*(-q/R+L*p/R**2),-N*p/R,h*N*v/(L*R**2)])
    def tang(S):
        return (integral(S*(q*R1-L*d(p)+v*d(u))),
                np.array([-S*d(p),-d(S*q),-d(S*v)]),np.array([d(S*L),S*R1,S*d(u)]))
    def pb(A,B):return integral((A[1]*B[2]-A[2]*B[1]).sum(0))
    N=1+.3*np.sin(r)
    M=.6+.2*np.cos(r)
    S=.9+.4*np.sin(2*r-.14)
    T=.3*np.cos(r+.48)
    D=(N*d(M)-M*d(N))/L**2
    nn=pb(normal(N),normal(M))-tang(D)[0]
    dn=pb(tang(S),normal(N))-normal(S*d(N))[0]
    dd=pb(tang(S),tang(T))-tang(S*d(T)-T*d(S))[0]
    expected=(h*h-1)*integral(D*v*d(u))
    return nn,dn,dd,expected
with open('brackets.csv','w') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow(['n','scalar_scale','amplitude','phase','NN','DN','DD','predicted_NN'])
    for amp,h in [(0,1),(.4,1),(.4,1.01),(.4,-1)]:
        for n in [32,64,128,256]:
            rows=[]
            for phi in np.arange(7)*.41:
                row=trial(n,h,amp,phi)
                rows.append(row)
                out.writerow([n,h,amp,phi,*row])
            nn,dn,dd,p=np.array(rows).T
            err=max(abs(nn-p).max(),abs(dn).max(),abs(dd).max())
            print(amp,h,n,abs(nn).max(),err)
            if n>=128:assert err<1.e-9
