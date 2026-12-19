"""Measure three works by direct state evolution. The last test uses spectral lines."""
from cells import *
from scipy.integrate import solve_ivp
from pathlib import Path
def operator(key):
    T,V,M,O=cell(key)
    def H(x):return sides(T/(1+x)+V*(1+x)+M)[0]+sides(T/(1-x)+V*(1-x)+M)[1]+.1*np.kron(O,O)
    return H
def read(key,H,h,U,wait=0):
    E,Q=eigh(H(0))
    e,R=eigh(H(h))
    p=gibbs(E)
    B=R.T@U@Q
    def value(v,L):
        prob=abs(L)**2
        assert np.max(abs(prob.sum(0)-1))<1e-9
        return np.sum((v[:,None]-E[None,:])*(prob/prob.sum(0))*p)
    return (2*(value(e,B)+2*support(key)*h*h/(1-h*h))/h**2,
            2*value(E,B.T@(np.exp(-1j*e*wait)[:,None]*B))/h**2)
H=operator('U4')
for h in (.002,.001,.0005):
    def run(t):
        def f(s,y):return (-1j*H(h*s/t)@y.reshape(36,36)).ravel()
        u=solve_ivp(f,(0,t),np.eye(36,dtype=complex).ravel(),rtol=2e-12,atol=5e-15,method='DOP853')
        assert u.success
        return u.y[:,-1].reshape(36,36)
    U=run(10)
    a,b=read('U4',H,h,U)
    _,c=read('U4',H,h,U,1.)
    d,_=read('U4',H,h,run(20))
    print('U4 h K C K2 residual held_residual',h,a,b,d,b-4*(a-d),c-4*(a-d),flush=True)
H=operator('joint')
for h in (.0001,.001,.00001):
    def stairs(n):
        U=np.eye(324,dtype=complex)
        for i in range(n):
            e,R=eigh(H((i+.5)*h/n),driver='evd')
            U=R@(np.exp(-1j*e*(5000/128))[:,None]*(R.T@U))
        return read('joint',H,h,U)
    a,b=stairs(128)
    if h==.00001:d=stairs(256)[0]
    else:
        line=[s for s in Path('steps.log').read_text().splitlines() if s.startswith('h work') and float(s.split()[4])==h][-1]
        d=float(line.split()[5])
    print('joint h K C K2 residual',h,a,b,d,b-4*(a-d),flush=True)
rows=[line.split() for line in Path('bridge.log').read_text().splitlines() if line.startswith('h work')]
for j in range(0,12,4):
    for i in (j,j+1):
        h,a,b=map(float,rows[i][4:7])
        d=float(rows[i+2][5])
        print('bridge j h K C K2 residual',(.1,.01,.001)[j//4],h,a,b,d,b-4*(a-d))
H,A,B,G,C,V=pair('joint',.1)
E,Q=eigh(H); p=gibbs(E); gap=E[:,None]-E[None,:]
w=-p[None,:]*np.expm1(-.25*gap)/np.where(gap==0,1,gap)*(Q.T@A@Q)**2
start=p@np.diag(Q.T@B@Q)+4*support('joint')-(w*(1-np.sinc(gap/(2*np.pi))**2)).sum()
print('base K',start)
k=start
for i in range(16):
    z=gap*2**i/2
    c=(4*w*np.sin(z)**2*np.sinc(z/np.pi)**2).sum()
    k-=c/4
    print('T C Knext and admissible equal abs error',2**i,c,k,max(0,-k/(1+(i+1)/4)))
