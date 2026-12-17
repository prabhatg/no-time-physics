"""On-shell continuum and finite-frequency box diagnostic. Energies in m."""
import numpy as np
from pathlib import Path
from math import pi,sqrt
m=9059.320649; M=2.435e18
rho=.5*(1555848.307/m)**4
Gamma=m*m/(32*pi*.938272*M)
def row(k,*x):print(k,*('%.7g'%v for v in x))
def tag(s):return 'fine'+str(s) if s!=4800 else 'late4800'
def data(s):
    x,a,r,d=np.loadtxt('../inverse/inputs/fine'+str(s)+'.dat').T
    N,L,_=np.loadtxt('../response/'+tag(s)+'k0.par')
    N=int(N);V=L**3
    c=rho*V/(a+r).sum()
    y=c*a[1:]/(d[1:]*x[1:])
    R=c*r/d/np.hypot(1,x)
    return x,d,y,R,V,N
def shell(s):
    x,d,y,R,V,N=data(s)
    low=x<.20
    assert d[low].sum()==7
    def show(omega,half):
        cond=abs(x[1:]-omega/2)<half
        b=np.average(y[cond],weights=d[1:][cond])
        eq=b**2/(1+2*b)
        return d[1:][cond].sum(),b,eq,R[0]/eq,R[1]/eq
    print('s R_zero R_first R_all7')
    row(s,R[0],R[1],np.average(R[low],weights=d[low]))
    print('omega half modes angular stationary excess0 excess1')
    for w in (1,fit[tag(s)+'k0'][2]):
        for h in (.05,.10):row(w,h,*show(w,h))
    return x,d,y,R,V,N
def continuum(z,u,k,E):
    # exact for piecewise linear occupation and its reflected product
    low=(E-k)/2; high=(E+k)/2
    assert low>=z[0] and high<=z[-1]
    if k==0:
        a=np.interp(E/2,z,u)
        return 1+2*a,a*a
    p=np.unique(np.clip(np.r_[z,E-z],low,high))
    a=np.interp(p,z,u);b=np.interp(E-p,z,u)
    c=(a[:-1]+a[1:])/2;d=(b[:-1]+b[1:])/2
    wt=np.diff(p)/k
    return 1+(c+d)@wt,((a[:-1]*b[:-1]+a[1:]*b[1:]+4*c*d)/6)@wt
def box(x,y,d,N):
    a=2*np.sin(np.pi*np.arange(N)/N)
    p,q,r=np.ix_(a**2,a**2,a**2)
    g=x[1]*np.sqrt(p+q+r)/a[1]
    # The stored 1e-8 shell equality can shift with decimal rounding.
    k=np.searchsorted(x,g).clip(1,len(x)-1)
    idx=k-(np.abs(x[k-1]-g)<np.abs(x[k]-g))
    assert np.max(abs(g-x[idx]))<2e-8
    occ=np.r_[0,y][idx]
    return g,occ
def contrast(s):
    x,d,y,R,V,N=shell(s)
    g,o=box(x,y,d,N)
    for j in [0,1]:
        k=x[j]
        label=tag(s)+'k'+str(j)
        E0=np.hypot(1,k)
        # compare bare and (where measured) response energies
        measured=(j==0 or s==4800)
        Efit=fit[label][2] if measured else E0
        rate=2*fit[label][3] if measured else -1
        gs=np.roll(g,j,axis=2);os=np.roll(o,j,axis=2)
        mask=(g>0)&(gs>0)
        q=g[mask];b=gs[mask];u=o[mask];v=os[mask]
        print('input',s,'axis',j,'twice_response_gamma','%.8g'%rate)
        for E in np.unique([E0,Efit]):
            det=q+b-E
            pref=Gamma*(E**2-k**2)**2/E
            C,I=continuum(x[1:],y,k,E)
            eq=I/C
            print('E nearest_detuning continuum_rate lifetime stationary excess rate_ratio')
            row('law',E,min(abs(det)),pref*C,1/(pref*C),eq,R[j]/eq,rate/(pref*C) if measured else -1)
            if s!=4800:continue
            print('T pulse detuning_limit box_weight rate lifetime stationary excess')
            for T in [32,64,550]:
                for w,name in [(T/(2*pi)*np.sinc(det*T/(2*pi))**2,'rect'),
                               (T/np.sqrt(12*pi)*np.exp(-(det*T)**2/12),'gauss')]:
                    for cut in ([.1,.2,np.inf] if T==64 else [.2]):
                        weight=4*pi*pi/V*w/(q*b)*(np.abs(det)<cut)
                        Cn=weight@(1+u+v)
                        In=weight@(u*v)
                        row(str(T)+' '+name,cut,weight.sum(),pref*Cn,1/(pref*Cn),In/Cn,R[j]*Cn/In)
fit={}
for line in Path('../response/stats.log').read_text().splitlines()[1:]:
    if line.startswith('fd'):break
    name,*a=line.split()
    fit[name]=list(map(float,a))
for s in [640,1600,4800]:contrast(s)
