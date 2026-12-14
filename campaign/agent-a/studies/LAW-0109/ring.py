"""Spectral reduction of a finite autonomous controller. No time slicing."""
import numpy as np
from math import comb,pi
from functools import lru_cache
from pathlib import Path
from csv import writer
h=.0001
T=345.22527600859405
d=.0005680457090088548
bits=np.arange(4)
mask=np.array([0,2,3,1])
fraction=np.array([3.,1.,3.,1.])/8
times=np.array([.25,.5,1.])
def root(r,m):return np.sqrt(1-2*m/r)
def add(r,m,u):return m+u*root(r,m)-u*u/(2*r)
def mass(e,b,q,k,model='flip'):
    m=add(4,add(2,0,e*(bits//2)),4*(1-root(4,.95)))
    u=b*(root(b,.95)-root(b,1.3))+d*(k+q*(bits%2))
    E=add(b,m,u)
    if model=='sum':E[3]=E[1]+E[2]-E[0]
    return E
def sine(N):
    return np.sin(pi*np.arange(1,N+1)/(N+1))*np.sqrt(2/(N+1))
def neg(r):
    return -np.minimum(np.linalg.eigvalsh(r.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)),0.).sum()
def sheet(name,columns):
    f=open(name+'.csv','w')
    w=writer(f,lineterminator='\n');w.writerow(columns.split())
    return f,w.writerow
def kernel(w,F,L):
    # Discrete integral over j+1/2 in a segment of F*L cells, measure 1/L.
    x=.5*w*F
    return F*np.exp(1j*x)*np.sinc(x/pi)/np.sinc(x/(pi*F*L))
def spectrum(L,E,direction=1,M=36,p=8,full=False):
    # E[0] is initial energy. z and V in hbar/T units.
    V=(E-E[0])*T/h
    center=fraction@(2*L*np.arctan(-V/(2*L)))
    m=np.arange(-L//2,L//2) if full else np.arange(-M,M)+int(np.rint(center/(2*pi)))
    target=(2*m+1)*pi
    z=(target-center)/(fraction@(1/(1+(V/(2*L))**2)))
    if full:
        z=2*L*np.tan(target/(2*L))+fraction@V
    # universal brackets from extreme diagonal energies
    lo=2*L*np.tan(target/(2*L))+min(V)
    hi=lo+np.ptp(V)
    z=np.clip(z,lo,hi)
    for _ in range(60):
        v=(z[None,:]-V[:,None])/(2*L)
        w=2*L*np.arctan(v)
        err=fraction@w-target
        if np.max(abs(err))<1e-8:break
        step=err/(fraction@(1/(1+v*v)))
        lo=np.where(err<0,z,lo);hi=np.where(err>0,z,hi)
        z=np.where((z-step<lo)|(z-step>hi),(lo+hi)/2,z-step)
    assert np.max(abs(err))<1e-7
    w*=direction
    amp=1/np.sqrt(1+v*v)
    amp/=np.sqrt(fraction@(amp*amp))
    angle=fraction[:,None]*w
    B=amp*np.exp(1j*np.vstack([np.zeros_like(z),np.cumsum(angle,axis=0)[:-1]]))
    f=fraction[0]
    coef=np.array([(-1.)**r*comb(p,r+p//2) for r in range(-p//2,p//2+1)])
    coef/=np.sqrt(f*comb(2*p,p))
    u=coef@kernel(2*pi*np.arange(-p//2,p//2+1)[:,None]/f-w[0],f,L)
    c=B[0].conj()*u
    phase=np.exp(-1j*times[:,None]*(z[None,:]+E[0]*T/h))
    D=phase*c
    packet=phase@(abs(c)**2)
    return w,B,D,packet,z,c
def sector(L,E,direction,M,p,rule):
    masks=mask if rule in ('flip','sum') else mask*0
    sp=[spectrum(L,E[i^masks],direction,M,p) for i in bits]
    w,B,D,A,z,c=[np.stack(x) for x in zip(*sp)]
    # raw segment Gram at T, branch-segment probabilities at T/4,T/2,T.
    G=np.zeros((4,4,4),complex)
    pop=np.zeros((4,3,4))
    for r,F in enumerate(fraction):
        U=D*B[:,r,None,:]
        if rule=='sign':U*=np.array([(-1)**int(j&mask[r]).bit_count() for j in bits])[:,None,None]
        for i in range(4):
            a=w[i,r]
            for j in range(i+1):
                K=kernel(a[:,None]-w[j,r],F,L)
                if i==j:
                    pop[i,:,r]=np.sum((U[i]@K)*U[i].conj(),axis=1).real
                    G[r,i,i]=pop[i,2,r]
                else:
                    G[r,i,j]=U[i,-1]@K@U[j,-1].conj()
                    G[r,j,i]=G[r,i,j].conj()
    prob=abs(c)**2
    miss=1-prob.sum(axis=1)
    assert abs(pop.sum(axis=2)-1+miss[:,None]).max()<1e-7
    # variance from occupied modes. Exact incident variance computed separately.
    moments=np.stack([np.sum(prob*z**a,axis=1) for a in [1,2]],axis=1)
    return G,pop,A[:,-1],miss,moments,sp
def compute(cfg):
    name,L,e,b,q,dr,rule,N,M,p=cfg
    folder=Path('temp');folder.mkdir(exist_ok=True)
    data=[]
    fs,ps=sheet('temp/'+name,'k xy first middle final packet_re packet_im deficit mean_sc second_sc')
    fd,pd=sheet('temp/'+name+'_modes','xy mode z c_re c_im')
    for k in range(-N//2+1,N//2+2):
        E=mass(e,b,q,k,rule)
        G,pop,A,miss,mom,sp=sector(L,E,dr,M,p,rule)
        first=pop[:,0,1 if dr==1 else 3]
        for i in bits:
            ps([k,i,first[i],pop[i,1,2],pop[i,2,0],A[i].real,A[i].imag,miss[i],*mom[i]])
            if k==0:
                for j,(z,c) in enumerate(zip(sp[i][4],sp[i][5])):pd([i,j,z,c.real,c.imag])
        data.append((E,G,pop,A,miss,mom))
    fs.close();fd.close()
    np.savez(folder/(name+'.npz'),**{a:np.array(t) for a,t in zip('EGPArm',zip(*data))})
    return name
def configs(p=8,M=32):
    for a in [16,18,20,22,24,26]:
        yield ('band'+str(a),2**a,.02,10,1.,1,'flip',33,M,p)
    for name,e,b,q,dr,rule in [('reverse',.02,10,1.,-1,'flip'),('low',.01,10,1.,1,'flip'),
            ('high',.034,10,1.,1,'flip'),('irrational',.02,10,np.sqrt(2),1,'flip'),
            ('radius',.027,12,1.,1,'flip'),('free',.02,10,1.,1,'free'),
            ('sign',.02,10,1.,1,'sign'),('sum',.02,10,1.,1,'sum')]:
        yield (name,2**26,e,b,q,dr,rule,33,M,p)
if __name__=='__main__':
    import multiprocessing as mp
    with mp.Pool(5) as pool:print(pool.map(compute,configs()))
