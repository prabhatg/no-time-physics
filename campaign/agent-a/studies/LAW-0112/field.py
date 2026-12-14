"""Local forced quantum string with optical delays, two finite stores and gravitational clock labels."""
import csv
from math import pi,sqrt,log
from functools import lru_cache
import numpy as np
from scipy.fft import dst
from scipy.integrate import quad
h=.0001
d=.0005680457090088548
bits=np.arange(4)
N=33
ref=np.sin(pi*np.arange(1,N+1)/(N+1))*np.sqrt(2/(N+1))
half=1/32
def table(file,labels):
    f=open(file+'.csv','w')
    w=csv.writer(f,lineterminator='\n');w.writerow(labels.split());return f,w.writerow
def root(r,m):return np.sqrt(1-2*m/r)
def add(r,m,u):return m+u*root(r,m)-u*u/(2*r)
A=4*(1-root(4,.95))
def geo(e,b,q,v,k,i):
    x,y=divmod(i,2)
    E=e*x
    m=add(4,add(2,0,E),A)
    u=b*(root(b,.95)-root(b,1.3))+d*(k+q*y)
    M=add(b,m,u)
    ell=b-4+2*m*log((b-2*m)/(4-2*m))
    alpha=root(b,M)/root(b,m)
    D=alpha*v/(2*ell)
    return M,D,alpha*root(4,m),root(b,M),m,u,alpha,ell
base=(.02,10,.75,1.)
_,D0,NA,NB,*_=geo(*base,0,0)
T=2/D0
g=sqrt(pi/2*h/(4*T*D0/16))
fA=g*D0/NA;fB=g*D0/NB
def neg(r):
    return -np.minimum(np.linalg.eigvalsh(r.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)),0).sum()
@lru_cache(maxsize=6)
def line(L):
    j=np.arange(1,L)
    z=j/L
    a=np.where(abs(z-.25)<half,np.cos(pi*(z-.25)/(2*half))**4,0.)
    a/=a.sum()
    b=a[::-1].copy()
    drive=dst(np.array([a,b]),type=1,axis=1)/sqrt(2)
    omega=2*L*np.sin(pi*j/(2*L))
    strains=np.array([np.r_[np.cumsum(a[::-1])[::-1],0],-np.r_[0,np.cumsum(b)]])
    assert np.max(abs(strains[0]*strains[1]))<1e-14
    return omega,drive,strains,np.array([a,b])
def forces(geometry,i):
    _,D,na,nb,*_=geometry
    return np.array([na*fA*(1-2*(i//2)),nb*fB*(1-2*(i%2))])/D
def weights(active):
    return np.array([np.pad(ref,(s,1-s)) for s in active*(1-bits//2)]).T
def control(env,active):
    # For sign-blind B, random fixed polarity independent of x and y.
    w=weights(active)
    num=den=0.
    for n,k in enumerate(range(-16,18)):
        for i in bits:
            M,D,na,nb,*_=geo(*env,k,i)
            v=w[n,i]**2*na*nb*(1-2*(i//2))
            num+=v*(1-2*(i%2));den+=v
    return num/den
def branch(L,ge,i,t,rule,record):
    M,D,na,nb,m,u,alpha,ell=ge
    om,J,W,_=line(L)
    v=forces(ge,i)
    if rule=='reverse':v[1]*=-1
    if rule in ('plus','minus'):v[1]=abs(v[1])*(1 if rule=='plus' else -1)
    if rule=='silent':v[:]=0
    drive=(v[:,None]*J)
    if rule!='split':drive=drive.sum(axis=0,keepdims=True)
    beta=drive/(np.sqrt(2*h*om)*om)
    z=om*(D*t)
    p=beta*beta
    ph=(p*(z-np.sin(z))).sum()
    C=beta*(1-np.exp(-1j*z))
    nocc=np.sum(abs(C)**2)
    field=D*h*(abs(C)**2*om).sum()
    bias=-D*np.sum(drive*C.real*np.sqrt(2*h/om))
    store=D*(v*v)@(W**2).mean(axis=1)/2
    # Spectral moments of the full driven generator about its initial mean.
    cumul=[(p*(D*h*om)**r).sum() for r in [2,3,4]]
    norm4=np.sqrt(cumul[2]+3*cumul[0]**2)
    assert abs(field+bias)<1e-8
    if record:record([*ge,i,t,*v,ph,nocc,field,bias,store,*cumul])
    return C.ravel(),np.exp(1j*(ph-M*t/h)),np.array([nocc,field,bias,store,cumul[0],norm4])
def solve(L,env,t,active,rule,record=None):
    W=weights(active)
    rho=np.zeros((4,4),complex)
    stats=np.zeros(6)
    proj=np.zeros(4,complex)
    M0=var=vac=0.
    for n,k in enumerate(range(-16,18)):
        ge=[geo(*env,k,i) for i in bits]
        M=np.array([a[0] for a in ge])
        C,z,s=map(np.array,zip(*(branch(L,ge[i],i,t,rule,(lambda row:record([k,*row])) if record else None) for i in bits)))
        val=W[n]*z/2
        wt=W[n]**2/4
        Gram=C@C.conj().T
        overlap=np.exp(Gram-(s[:,0,None]+s[None,:,0])/2)
        rho+=val[:,None]*val.conj()[None,:]*overlap
        proj+=val*np.exp(-s[:,0]/2+1j*M[0]*t/h)*W[n,2]
        vac+=wt@np.exp(-s[:,0])
        stats+=wt@s
        M0+=wt@M
        var+=wt@(M*M+s[:,4])
    return rho,np.r_[vac,np.sum(abs(proj)**2),M0,var-M0**2,stats]
def run():
    f,put=table('scores','case L active rule t C neg vacuum common energy variance n wave bias preload conditional_variance rms_H2 phase Xreal Ximag Yreal Yimag purity tagged')
    b,rows=table('branches','k M D NA NB m u alpha ell label t gA gB phase n field bias store k2 k3 k4')
    g0,dens=table('state','case L active rule '+' '.join('r'+str(i)+u for i in range(16) for u in ['re','im']))
    h0,pol=table('controls','case L active polarity variance_miss mean_miss')
    for name,L,env,t in cases():
        for a in (0,1):
            results={}
            rules=['active','plus','minus','reverse','split','silent'] if L in [4096,16384] else ['active','plus','minus']
            for rule in rules:
                results[rule]=solve(L,env,t,a,rule,rows if a and name=='main' and L==16384 and rule=='active' else None)
            c=control(env,a)
            p=(1+np.clip(c,-1,1))/2
            results['blind']=tuple(p*x+(1-p)*y for x,y in zip(results['plus'],results['minus']))
            mis=results['active'][1]-results['blind'][1]
            pol([name,L,a,c,mis[3],mis[2]])
            for rule,(r,s) in results.items():
                assert abs(np.trace(r)-1)<1e-8 and np.linalg.eigvalsh(r).min()>-1e-8
                tag=r.copy();tag[0:2,2:]=0;tag[2:,0:2]=0
                X=2*(r[2,0]+r[3,1]);Y=2*(r[1,0]+r[3,2])
                head=[name,L,a,rule]
                put([*head,t,ref[1:]@ref[:-1],neg(r),*s,np.angle(r[3,1]*r[0,2]),X.real,X.imag,Y.real,Y.imag,np.trace(r@r).real,neg(tag)])
                dens([*head,*r.ravel().view(float)])
            print(name,L,a,'control',c,'active and blind',*[neg(results[j][0]) for j in ['active','blind']], 'ret',*results['active'][1][:2],flush=True)
    for stream in (f,b,g0,h0):stream.close()
def cases():
    for L in [256,1024,4096,16384,65536]:yield 'main',L,base,T
    for name,e,b,q,v,t in [('flight',.02,10,.75,1,T/4),('half',.02,10,.75,1,T/2),
        ('long',.02,10,.75,1,1345.129000477978),('double',.02,10,28.20205271876,1,690.4505520171881),
        ('slow',.02,10,.75,.95,T),('radius',.02,12,.75,1,T),('gap',.02,10,np.sqrt(2),1,T),
        ('low',.01,10,.75,1,T),('high',.034,10,.75,1,T),('late',.02,10,.75,1,T*1.01)]:
        yield name,4096,(e,b,q,v),t
if __name__=='__main__':
    print('calibration',T,D0,g,fA,fB)
    run()
