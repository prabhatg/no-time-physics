import numpy as np, json, math
from scipy.signal import correlate
from functools import lru_cache

def cases():
    for f in ['bare','A','B']:
        for d,delta,bw in [(0,0,1),(18,0,1),(-18,0,1),(8,.35,1),(-8,-.35,1),(0,0,.6),(0,0,1.5)]:
            for sign in (1,-1):
                for rate in (0,.04):
                    yield f,d,delta,bw,sign,rate,1
        for eta in (0,.6):
            for d in (-18,18):
                yield f,d,0,1,-1,0,eta

def pilot(f,x):
    if f=='bare': return np.ones_like(x,complex)
    z=-x/2+1j*np.sqrt(1-x*x/4)
    if f=='R': return (x+.64/z)/(x+.64*z)
    t=[.1,.1,.8] if f=='A' else [.425,.475,.1]
    poly=np.ones_like(x)
    for a in [.2,.5,.8]: poly*=x*x-a*a
    N=.25*poly
    for a,w in zip([.2,.5,.8],t):
        p=w*x*x
        for b in [.2,.5,.8]:
            if b!=a: p=p*(x*x-b*b)
        N=N+p
    D=poly*x
    return (D+N/z)/(D+N*z)

@lru_cache(None)
def stationary(f,d,delta,bw,rate):
    n=65536
    dt=np.pi/40
    dw=2*np.pi/(n*dt)
    x=np.arange(-int(1.95/dw),int(1.95/dw)+1)*dw
    s=pilot(f,x)
    r=pilot('R' if f!='bare' else f,x)
    g=np.exp(-.25*((x-delta)/(.18*bw))**2)
    h=np.exp(-.25*((x+delta/2)/(.24*bw))**2+1j*d*x)
    g=g/np.linalg.norm(g)
    h=h/np.linalg.norm(h)
    packets=[(g,h),(g,h*r*r),(g*s,h*r),(g*s*s,h*r*r)]
    lags=np.arange(-n//2,n//2)*dt
    def characteristic(i,j):
        # Fourier transform of the relative-arrival density matrix
        w=correlate(packets[i][1],packets[j][1],method='fft')*correlate(packets[i][0],packets[j][0],method='fft')[::-1]
        L=len(w)//2
        return np.fft.fftshift(np.fft.fft(np.roll(np.pad(w,(0,n-len(w))),-L))).real/(4*n)
    C=np.stack([characteristic(i,i) for i in range(4)]+[characteristic(1,2)])
    v=np.exp(-rate*abs(lags))
    return np.array([C@(v*(1+sign*np.sign(lags))/2) for sign in [1,-1]])

def row(case):
    f,d,delta,bw,sign,rate,eta=case
    p=.9
    theta=np.pi/6
    q=.18/(p*math.sin(theta)**2)
    ordered=stationary(f,d,delta,bw,rate)*p*q
    ports=ordered[:,:4].sum(0)
    C=sum(math.cos(2*theta)*(a-b)+s*eta*math.sin(2*theta)*2*z
          for (_,a,b,_,z),s in zip(ordered,(1,sign)))
    ports[1:3]=[(ports[1]+ports[2]+C)/2,(ports[1]+ports[2]-C)/2]
    J=[ports@np.array(t)*math.sqrt(4*m/3) for m,t in [(5,[-1,-1,1,1]),(7,[-1,1,-1,1])]]
    residual=1-(1-p)**2-ports.sum()
    return np.r_[ports,C,J,ordered[:,:4].sum(1),(1-p)**2,0 if rate else residual,residual if rate else 0,1-(1-p)**2]

if __name__=='__main__':
    print(json.dumps([[c,row(c).round(12).tolist()] for c in cases()]))
