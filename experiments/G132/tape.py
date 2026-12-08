"""Time-independent quantum propagation along a finite program tape."""
import numpy as np
from scipy.linalg import expm,block_diag
from turn import walk,frame,k_for,leg

def evolve(h,state,t):
    e,V=np.linalg.eigh(h)
    return V@(np.exp(-1j*t*e)*(V.conj().T@state))

def tape(links,weights,defect=None):
    d=len(links[0]);n=len(links)+1
    h=np.zeros((n,d,n,d),complex)
    for j,(u,b) in enumerate(zip(links,weights)):
        h[j+1,:,j,:]=b*u
        h[j,:,j+1,:]=b*u.conj().T
    if defect is not None:
        site,onsite=defect;h[site,:,site,:]+=onsite
    return h.reshape(n*d,n*d)

def weights(N,style):
    return np.sqrt(np.arange(1,N+1)*np.arange(N,0,-1))/2 if style=='shaped' else np.ones(N)
def scalar_end(N,t,style):
    if style=='shaped':return (-1j*np.sin(t/2))**N
    k=np.arange(1,N+2)*np.pi/(N+2)
    return sum(2*np.sin(k)*np.sin((N+1)*k)*np.exp(-2j*t*np.cos(k))/(N+2))

def output(links,w,initial,t,defect=None):
    dim=len(initial);state=np.zeros((len(w)+1,dim),complex);state[0]=initial
    final=evolve(tape(links,w,defect),state.ravel(),t).reshape(state.shape)
    assert abs(np.linalg.norm(final)-1)<1e-10
    return final[-1],abs(final[0])@abs(final[0])

def two_clock_program(v,H):
    masses=[.2,.65];ks=[k_for(m,v) for m in masses]
    L=round(v*H);links=[]
    assert abs(L-v*H)<1e-10
    for sign in [1,-1]:
        for j in range(1,H+1):
            dx=sign*((j*L)//H-((j-1)*L)//H)
            links.append(block_diag(*[np.exp(1j*sign*k*dx)*walk(m,sign*k) for m,k in zip(masses,ks)]))
    init=np.concatenate([frame(m,k,False)[:,0] for m,k in zip(masses,ks)])/np.sqrt(2)
    decoder=block_diag(*[frame(m,-k,False).conj().T for m,k in zip(masses,ks)])
    return links,init,decoder
def experiment(i,c,forecast):
    if i=='T67':
        H=5;v,t,style=c['v'],c['t'],c['style'];N=2*H
        if forecast:
            mats=[]
            for m in [.2,.65]:
                k=k_for(m,v);L=round(v*H)
                vec=leg(m,-k,H,-L)@leg(m,k,H,L)@frame(m,k,True)[:,0]
                mats.append(frame(m,-k,True).conj().T@vec)
            a,b=mats
            conditional=(1+np.vdot(b,a).real)/2
            y=abs(scalar_end(N,t,style))**2*conditional
        else:
            gates,ini,dec=two_clock_program(v,H)
            end,home=output(gates,weights(N,style),ini,t)
            a,b=(dec@end).reshape(2,2)
            y=np.linalg.norm((a+b)/np.sqrt(2))**2
            success=np.linalg.norm(end)**2;conditional=y/success
            return y,conditional,dict(end_yield=success,conditional=conditional,home=home)
        return y,conditional,{}
    if i=='G131':
        N,t,style=c['N'],c['t'],c['style']
        ideal=abs(scalar_end(N,t,'shaped'))**2
        if forecast:return abs(scalar_end(N,t,style))**2,ideal,{}
        a,home=output([np.eye(1)]*N,weights(N,style),[1],t)
        return abs(a[0])**2,ideal,dict(home=home,max_hopping=max(weights(N,style)))
    if i=='T68':
        H,phi,mode=c['H'],c['phi'],c['route'];N=2*H;t=np.pi
        both=(1+np.cos(2*H*phi))/2
        if forecast:return (1. if mode=='uncompute' else both),both,{}
        g=np.diag(np.exp([-.5j*phi,.5j*phi]))
        # A second sequence of sites records progress; reverse gates undo the first leg.
        links=[g]*H+[g.conj().T if mode=='uncompute' else g]*H
        a,home=output(links,weights(N,'shaped'),np.ones(2)/np.sqrt(2),t)
        y=abs(np.sum(a)/np.sqrt(2))**2
        return y,both,dict(end_yield=np.linalg.norm(a)**2,home=home)
    if i=='G132':
        N,b,t=c['N'],c['link'],c['t']
        w=weights(N,'shaped');w[N//2]*=b
        rival=abs(scalar_end(N,t,'shaped'))**2
        if forecast:
            h=np.diag(w,1)+np.diag(w,-1)
            return abs(expm(-1j*t*h)[-1,0])**2,rival,{}
        U=np.array([[1,1],[-1,1]])/np.sqrt(2)
        a,home=output([U]*N,w,[1,0],t)
        pred=np.linalg.matrix_power(U,N)@np.array([1,0])
        y=np.linalg.norm(a)**2
        return y,rival,dict(home=home,conditional_fidelity=abs(np.vdot(pred,a))**2/y if y>1e-15 else -1.)
    N,delta,t=6,c['delta'],c['t'];w=weights(N,'shaped')
    if forecast:
        h=np.diag(w,1)+np.diag(w,-1);b=h.copy();b[N//2,N//2]+=delta
        a0,a1=[expm(-1j*t*m)[-1,0] for m in (h,b)]
        return abs(a0-a1)**2/4,0.,{}
    end,home=output([np.eye(2)]*N,w,np.ones(2)/np.sqrt(2),t,(N//2,np.diag([0,delta])))
    y=abs(end[0]-end[1])**2/2
    return y,0.,dict(end_yield=np.linalg.norm(end)**2,home=home,antisymmetric_conditional=y/np.linalg.norm(end)**2)
