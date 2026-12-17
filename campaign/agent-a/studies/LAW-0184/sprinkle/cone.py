import numpy as np
from math import pi,exp,sqrt,log
rng=np.random.default_rng(184402)
def fmt(a):return ' '.join('%.7g'%x for x in a)
def vol(T,d):return T**2/2 if d==2 else pi*T**4/24
def sample(T,d,rho):
    n=rng.poisson(rho*vol(T,d))
    t=T/2*rng.random(n)**(1/d)
    vec=rng.normal(size=(n,d-1))
    y=vec/np.linalg.norm(vec,axis=1)[:,None]*(t*rng.random(n)**(1/(d-1)))[:,None]
    return np.column_stack([np.where(rng.random(n)<.5,t,T-t),y])
def future(delta):
    return (delta[...,0]>0)&(delta[...,0]**2>(delta[...,1:]**2).sum(-1))
def links(pts):
    if not len(pts):return np.zeros(0,bool),np.zeros(0,bool)
    h=future(pts[:,None]-pts[None,:])
    return ~h.any(1),~h.any(0)
def diagnostic(d):
    # Points in a duration-two diamond, links to the bottom. Subsample for pairwise work by time chunks.
    for rho in ([16,64,256] if d==2 else [24,96,384]):
        data=[]
        for rep in range(96):
            a=sample(2,d,rho)
            a=a[a[:,0].argsort()]
            keep=[]
            for p in a:
                if not keep or not future(p-np.array(keep)).any():keep.append(p)
            far=sum(p[0]>.5 for p in keep)
            data.append([len(a),len(keep),far])
        u=np.mean(data,axis=0)
        print('links d rho N outgoing far fraction',d,rho,fmt([*u,u[2]/u[1]]))
def phase(a,b):
    # Unit charge in prescribed connection A_x=0.7*time
    return np.exp(.35j*(a[...,0]+b[...,0])*(b[...,1]-a[...,1]))
def scalar(s,r,a,d,rho,direct):
    P=a[future(a-s)&future(r-a)]
    left,right=links(P) if d==4 else (np.ones(len(P),bool),)*2
    w=P[left&right]
    # Wilson return closes the charged line. First two mass orders only.
    K=.5 if d==2 else sqrt(rho)/(2*pi*sqrt(6))
    return K*direct-.01*K*K/rho*np.sum(phase(s,w)*phase(w,r)*phase(r,s))
# For the 1+1 Lorenz control the two matched rectangle currents
# integrate a retarded step over two parallel segments exactly.
def tri(u,h):
    return (max(0,u+h)**2-2*max(0,u)**2+max(0,u-h)**2)/2
def loop2(t,h=.2):
    # Time sides at x offsets, space sides at temporal offsets.
    tim=sum(z*tri(t-1-i*h,h) for i,z in [(-1,-1),(0,2),(1,-1)])
    spa=sum(z*tri(t-1+i*h,h) for i,z in [(-1,-1),(0,2),(1,-1)])
    return .5*(tim-spa)
for d in [2,4]:
    diagnostic(d)
    if d==2:
        for t in [.95,1.01,1.08,1.2]:
            s=np.zeros(2);r=np.array([t,1.])
            ys=[]
            for j in range(128):
                if t>1:
                    T=sqrt(t*t-1);a=sample(T,d,256)@np.array([[t,1.],[1.,t]])/T
                else:a=np.empty((0,2))
                ys.append(scalar(s,r,a,d,256,int(t>1)))
            print('D2 lag scalarRe scalarIm Maxwell',fmt([t,np.mean(ys).real,np.mean(ys).imag,loop2(t)]))
            assert abs(loop2(t))<1e-12
        continue
    # Two spatial square loops. Midpoint per segment, normalized by 4 side^2 times scalar prefactor.
    h=.5
    off=np.array([[0,0,h/2,0],[0,0,-h/2,0],[0,0,0,h/2],[0,0,0,-h/2],[0,0,0,0]])
    for rho in [96,384]:
        for t in [.96,1.01,1.04,1.08,1.12,1.20]:
            tau=t+h
            T=sqrt(tau*tau-1)
            data=[]
            s=off;r=s+np.array([t,1.,0,0])
            for j in range(384):
                a=sample(T,d,rho)
                a[:,:2]=a[:,:2]@np.array([[tau,1.],[1.,tau]])/T
                a[:,0]-=h/2
                p=future(a[None,:,:]-s[:,None,:])
                q=future(r[:,None,:]-a[None,:,:])
                D=future(r[:,None,:]-s[None,:,:])&~(q@p.T)
                meas=np.trace(D[:4,:4])/4-sum(float(D[i,i^1]) for i in range(4))/4
                u=scalar(s[4],r[4],a,d,rho,int(D[4,4]))
                data.append([D[4,4],meas,u.real,u.imag])
            def link(y):return exp(-rho*vol(sqrt(y),4)) if y>0 else 0.
            mean=np.mean(data,0);err=np.std(data,0,ddof=1)/sqrt(len(data))
            pred=link(t*t-1);other=pred-link(t*t-1-h*h)
            print('D4 rho lag center loop scalarRe Im se analytic',rho,t,fmt([*mean,*err,pred,other]))
            assert np.all(abs(mean[:2]-[pred,other])<.01+4*err[:2])
        print('falling half height v',rho,'%.7g'%(1/sqrt(1+sqrt(24*log(2)/(pi*rho)))))
