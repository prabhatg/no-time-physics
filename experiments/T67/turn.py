"""Finite one-excitation, two-clock interferometer on a tagged common carrier."""
import numpy as np
from scipy.linalg import block_diag

def walk(m,k):
    return np.diag(np.exp([-1j*k,1j*k]))@np.array([[np.cos(m),-np.sin(m)],[np.sin(m),np.cos(m)]])

def frame(m,k,analytic):
    seed=np.array([1,1j])/np.sqrt(2)
    if analytic:
        w=np.arccos(np.cos(m)*np.cos(k))
        P=(walk(m,k)-np.exp(1j*w)*np.eye(2))/(-2j*np.sin(w))
        u=P@seed
    else:
        ev,V=np.linalg.eig(walk(m,k));u=V[:,np.argmin(np.angle(ev))]
    u=u*np.exp(-1j*np.angle(np.vdot(seed,u)))/np.linalg.norm(u)
    return np.column_stack((u,[-u[1].conj(),u[0].conj()]))

def k_for(m,v):
    return np.arcsin(v*np.tan(m)/np.sqrt(1-v*v))

def leg(m,k,layers,dx):
    w=np.arccos(np.cos(m)*np.cos(k))
    f=frame(m,k,True)
    return np.exp(1j*k*dx)*f@np.diag(np.exp(np.array([-1j,1j])*w*layers))@f.conj().T

def run_turn(v=.6,f=1,turn='sudden',laps=1,analytic=False):
    # Both branch clocks have a vacuum and two occupied internal states.
    # One shared excitation removes dependence on a common oscillatory phase.
    masses=np.array([.2,.65])/f
    ks=[k_for(m,v) for m in masses]
    H=10*f//laps
    L=round(v*H)
    assert abs(v*H-L)<1e-9
    signs=[1,-1]*laps
    F=lambda s:[frame(m,s*k,analytic) for m,k in zip(masses,ks)]
    initial=F(1)
    psi=np.concatenate([basis[:,0] for basis in initial])/np.sqrt(2)
    pos=0; events=0; neg=[]
    sign=1;finished=0
    while finished < 2*laps:
        j=finished
        if j and turn=='steered':
            old,new=F(-sign),F(sign)
            psi=block_diag(*[y@x.conj().T for x,y in zip(old,new)])@psi
        frame_now=F(sign)
        neg.append([2*abs(np.vdot(b[:,1],s))**2 for b,s in zip(frame_now,psi.reshape(2,2))])
        if analytic:
            psi=block_diag(*[leg(m,sign*k,H,sign*L) for m,k in zip(masses,ks)])@psi
            pos+=sign*L; events+=H
        else:
            # The terminal cell contains the local reversal mark. A rest sample
            # uses a finite dwell counter. Skip moves implement rational speeds.
            h=0
            while True:
                h+=1
                step=sign*((h*L)//H-((h-1)*L)//H)
                U=block_diag(*[np.exp(1j*sign*k*step)*walk(m,sign*k) for m,k in zip(masses,ks)])
                psi=U@psi;pos+=step;events+=1
                if (L and pos==(L if sign==1 else 0)) or (L==0 and h==H):break
                if h>=H:raise ValueError("Carrier missed its local end mark")
        assert pos==(L if sign==1 else 0)
        finished+=1;sign=-sign
    a,b=[F0.conj().T@s for F0,s in zip(F(signs[-1]),psi.reshape(2,2))]
    if analytic:z=2*np.vdot(b,a)
    else:
        # Two local exchange analyzers. Each sums both band outcomes.
        px=np.linalg.norm((a+b)/np.sqrt(2))**2
        py=np.linalg.norm((a+1j*b)/np.sqrt(2))**2
        z=complex(2*px-1,2*py-1)
    assert abs(np.linalg.norm(psi)-1)<1e-10
    return z,dict(negative_A=2*abs(a[1])**2,negative_B=2*abs(b[1])**2,
                  plusA=2*abs(a[0])**2,plusB=2*abs(b[0])**2,
                  turn_populations='|'.join(','.join(f'{p:.7f}' for p in pair) for pair in neg[1:]),
                  layers=events,return_site=pos)
def universal(v):
    return np.exp(1j*9*np.sqrt(1-v*v))
def radar(v,H,wait,analytic):
    L=round(v*H)
    if analytic:return L+(wait-int(np.floor(v*wait+1e-12)))/2,{}
    site=0; launch=H-L; ray=0; marks={}
    for h in range(1,H+1):
        site=(h*L)//H
        if h>launch:ray+=1
    assert ray==site
    marks['apex']=site
    for j in range(1,wait+1):site=L-(j*L)//H
    t=H+wait
    marks['send_site']=site
    while site:site-=1;t+=1
    return (t-launch)/2,dict(**marks,launch=launch,received=t,local_wait=wait)
def experiment(i,c,forecast):
    if i=='G126':
        y,raw=radar(**c,analytic=forecast)
        return y,round(c['v']*c['H'])+c['wait']/2,raw
    v=c['v'];f=c.get('f',1);turn=c.get('turn','sudden');laps=c.get('laps',1)
    z,r=run_turn(v,f,turn,laps,forecast);ideal=universal(v)
    r.update(x=z.real,y=z.imag,visibility=abs(z),lorentz_x=ideal.real,lorentz_y=ideal.imag)
    if i=='T62':return (1+z.real)/2,(1+ideal.real)/2,r
    if i=='T63':return r['negative_B'],0.,r
    if i=='G127':
        z1,_=run_turn(v,f,turn,1,forecast)
        return abs(z-z1),0.,r
    return abs(z-ideal),0.,r
