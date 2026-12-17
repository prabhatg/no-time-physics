"""Canonical six-field global order sector. Units m=f=1 for phase space; V/G^4 =32 V."""
import numpy as np
from scipy.integrate import solve_ivp
from math import pi,sqrt
import sys
L=32.
u0=(1+sqrt(.5))**.25
def bg(t,s):
    u,w=s[:2]
    z=np.empty_like(s)
    z[:2]=w,u**3*(1-u**4)/4
    if len(s)>2:
        q,v=s[2:].reshape(2,4)
        z[2:6]=v
        z[6:]=-np.repeat([(4*pi/L)**2+u*u*(1-u**4)/4,u**6],2)*q
    return z
def turn(t,s): return s[1]
turn.direction=1
turn.terminal=True
period=2*solve_ivp(bg,[0,10],[u0,0.],events=turn,method='DOP853',rtol=1.e-12,atol=1.e-14).t[-1]
F=solve_ivp(bg,[0,period],[u0,0.,1.,0.,1.,0.,0.,1.,0.,1.],method='DOP853',rtol=1.e-12,atol=1.e-14).y[2:,-1].reshape(2,2,2)
ratios=[]
for mat in F.transpose(1,0,2):
    a,b=mat[0]
    assert abs(a-mat[1,1])<1e-9 and abs(np.linalg.det(mat)-1)<1e-9
    r=np.sqrt(mat[1,0]/b)
    if a*b<0:r=-r
    ratios.append(r)
    assert abs(a+r*b)>1 and abs(a-r*b)<1
def gradval(fields,grad=False):
    u,a,b,p,x,y=fields
    D1=u*u+a*a;D2=p*p+b*b;D=D1+D2
    R=D1-D2;I=2*(u*p-b*a);N=R*R+I*I
    X=x*x+y*y
    if not grad:
        return ((1-R*R+I*I)**2+4*R*R*I*I)/32,.5*X*D*N
    dr=R*((N-1)/4+2*X*D)
    di=I*((N+1)/4+2*X*D)
    plus=X*N+dr;minus=X*N-dr
    return np.array([u*plus+p*di,a*plus-b*di,b*minus-a*di,p*minus+u*di,x*D*N,y*D*N])
def initial(name,K):
    q=np.zeros((6,K+1),complex);v=q.copy()
    q[0,0]=1 if name=='vac' else u0
    if name!='vac':
        q[0,5]=q[1,2]=.00001
    if name not in ['vac','slice']:
        q[2,2]=.0001
        q[4,0]=.0005
        q[3,3]=q[5,1]=.00001
        v[2,2]=ratios[0]*q[2,2]*(1 if name in ('grow','b') else -1)
        v[4,0]=ratios[1]*q[4,0]*(1 if name in ('grow','x') else -1)
        if name=='rest':v[:]=0
        if name=='tiny':
            q[0,1:]*=1.e-4
            q[1:]*=1.e-4
            v*= -1.e-4  # growing signs at tiny amplitude
    return q,v
def run(name,K,nt,periods,sub):
    N=9*K
    k=np.arange(K+1)*(2*pi/L)
    q,v=initial(name,K)
    dt=period/nt
    alpha=1/(2-2**(1/3)); beta=1-2*alpha
    kicks=[alpha*dt,beta*dt,alpha*dt]
    def drift(h):
        return np.cos(h*k),h*np.sinc(h*k/pi),-k*np.sin(h*k)
    # Composition of drift-kick-drift. End drift and next start kept separate.
    d0=drift(kicks[0]/2)
    d1=drift((kicks[0]+kicks[1])/2)
    def field(q):
        return np.fft.irfft(q,n=N,norm='forward')
    def force(q):
        return np.fft.rfft(gradval(field(q),True),norm='forward')[:,:K+1]
    def measure(q,v,time):
        z=field(q);w=field(v);g=field(1j*k*q)
        kin=(w*w).mean(axis=1)/2
        grad=(g*g).mean(axis=1)/2
        H=kin+grad
        V,Y=map(np.mean,gradval(z))
        E=H.sum()+V+Y
        if name=="vac":return [time,E]+[0.]*13
        pq=(z[0]*w[1]-z[1]*w[0]+z[2]*w[3]-z[3]*w[2]).mean()
        jx=(z[4]*w[5]-z[5]*w[4]).mean()
        mom=(g*w).sum(axis=0).mean()
        # mode fraction in top third of retained kinetic and gradient energy
        stop=2*K//3+1
        uv=(abs(v[:,stop:])**2+(k[stop:]*abs(q[:,stop:]))**2).sum()
        # conditional transfer into X bin and into normal kinetic+gradient bin
        u,a,b,p,x,y=z
        inert=z.copy()
        inert[4:]=0
        G=gradval(z,True)
        wX=((G[:4]-gradval(inert,True)[:4])*w[:4]).sum(axis=0).mean()
        wB=-(G[2:4]*w[2:4]).sum(axis=0).mean()
        # Mean of stress trace on the three spatial axes in plane symmetry
        barP=kin.sum()-grad.sum()/3-V-Y
        return [time,32*E,H[:2].sum()/E,H[2:4].sum()/E,(H[4:].sum()+Y)/E,V/E,uv/E,pq,jx,mom,barP/E,wB/E,wX/E,2*q[2,2].real,q[4,0].real]
    rows=[measure(q,v,0)]
    for i in range(nt*periods):
        c,s,t=d0
        q,v=c*q+s*v,c*v+t*q
        for h,(c,s,t) in zip(kicks,(d1,d1,d0)):
            v-=h*force(q)
            q,v=c*q+s*v,c*v+t*q
        if (i+1)%(nt//sub)==0:rows.append(measure(q,v,(i+1)/nt))
    return np.array(rows)
