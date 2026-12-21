"""Two integrated material standards and nested interval counts."""
import numpy as np
from scipy.stats import beta
from numpy.polynomial.legendre import leggauss
N=2048
rng=np.random.default_rng(374491)
k=np.array([1.,2/9])
def roundmark(x):
    y=np.rint(x*2**24)
    assert np.all((y>0)&(y<2**32))
    return y/2**24
def shape(z):
    return (5*np.cos(2*np.pi*z)-8*np.cos(4*np.pi*z)+3*np.cos(6*np.pi*z))/7
def setup():
    def spans():
        t=rng.uniform(.9,1.1,N)
        return t,t*rng.uniform(.8,1.2,N)
    def field(a,b):return rng.uniform(a,b,(N,9))
    return spans(),spans(),field(-.08,.08),field(-.05,.05),field(.04,.10),field(-.04,.04),rng.uniform(.8,1.2,(2,N,2))
def volume(spans,n,delay):
    T,L=spans
    # disjoint independent populations of interior and outer shell
    x=rng.poisson(n*T**4)
    s=rng.poisson(n*((L*(2+delay))**4-T**4))
    return np.stack((x,x+s),axis=1)
def source(env,g,micro,degree):
    # Integrate separately along all temporal paths and the spatial slice.
    base,(T,L),S,dS,W,dW,gains=env
    if not g:W,dW=W*0,dW*0
    nodes,weight=leggauss(degree)
    clocks=np.zeros((N,9,2,2))
    rods=np.zeros((N,2))
    t=np.zeros(N);l=t.copy()
    for zz,ww in zip((nodes+1)/2,weight/2):
        for j,x in enumerate([zz-1,zz]):
            w=W+dW*x
            s=S+dS*x
            rates=np.exp(w[:,:,None]+s[:,:,None]*k)
            if 't' in micro:rates+=.12*shape(zz)*np.array([1.,-1])
            assert rates.min()>0
            clocks[:,:,j,:]+=rates*(ww/2)
            t+=(rates[:,0,1]**9/rates[:,0,0]**2)**(1/7)*(ww/2)
        w=(1-zz)*W[:,:-1]+zz*W[:,1:]
        s=(1-zz)*S[:,:-1]+zz*S[:,1:]
        rates=np.exp(w[:,:,None]+s[:,:,None]*k)
        if 'l' in micro:rates+=.12*shape(zz)*np.array([1.,-1])
        assert rates.min()>0
        rods+=ww*rates.mean(axis=1)
        l+=ww*((rates[:,:,1]**9/rates[:,:,0]**2)**(1/7)).mean(axis=1)
    cg,rg=gains
    x0,y0=base
    e=T/x0;f=L/y0
    C=clocks*T[:,None,None,None]*cg[:,None,None,:]
    R=rods*L[:,None]*rg
    return (C,x0[:,None]*cg/2),(R,y0[:,None]*rg),np.column_stack((e*t,f*l))
def exprel(x):
    return np.divide(np.expm1(x),x,out=np.ones_like(x),where=x!=0)
def mix(a):return (9*a[...,1]-2*a[...,0])/7
def spatial(z):
    return (np.exp(z[:,:-1])*exprel(z[:,1:]-z[:,:-1])).mean(axis=1)
def read(clocks,counts):
    # Fits use recorded marks and counts only.
    C,R=clocks
    z=C/R[:,None,None,:]
    slope=np.log(z[:,:,1,:]/z[:,:,0,:])
    center=np.log(z[:,:,1,:]/exprel(slope))
    alpha=mix(center)
    rate=mix(slope[:,0])
    time=np.exp(alpha[:,0])*exprel(2*rate)*np.exp(-rate)
    x,y=counts
    with np.errstate(invalid='ignore',divide='ignore'):
        h=(x/y)**.25
        q=h[:,1]/h[:,0]
        label=time/h[:,0]>1.02
    return time,spatial(alpha)*q,spatial(center)*q[:,None],label,h
def ci(count):
    z=.05/(2*64)
    return (beta.ppf(z,count,N-count+1) if count else 0,beta.ppf(1-z,count+1,N-count) if count<N else 1)
def score(name,output,target,rods,g):
    t,l,r,p,h=output
    R,Q=rods
    err=np.abs(np.column_stack((t,l,r))/np.column_stack((target,R/Q))-1)
    ok=err<=.001
    passed=np.column_stack((ok,np.all(ok,axis=1),p==g,np.abs(h/target-1)<=.001))
    counts=passed.sum(axis=0)
    print(name,*counts,'joint95 %.5f %.5f'%ci(counts[4]),'median signed ppm %.2f %.2f'%tuple(1e6*np.median(np.column_stack((t,l))/target-1,axis=0)))
    return ok,counts
def main():
    env=setup()
    print('per history',N,'duration length rodA rodB joint g_label count_only_time count_only_length')
    for g in (False,True):
        clocks,rods,truth=source(env,g,'',16)
        clocks=tuple(map(roundmark,clocks))
        rods=tuple(map(roundmark,rods))
        for n in (100,10**8):
            obs=volume(env[1],n,0),volume(env[0],n,0)
            out=read(clocks,obs)
            ok,c=score(('g' if g else 'h')+str(n),out,truth,rods,g)
            if n==100:assert c[4]<N/2
            else:assert c[4]==N and c[5]==N
        if not g:
            c0,r0,u0=source(env,False,'tl',72)
            assert abs(c0[0]-clocks[0]).max()<2**-24 and abs(r0[0]-rods[0]).max()<2**-24
            failed=(abs(np.column_stack(out[:2])/u0-1)>.001).all(axis=1)
            print('extra g reproducing h, both missed',failed.sum(),'of',N)
            assert failed.mean()>.95
            continue
        for micro in ['t','l','tl']:
            C0,R0,U0=source(env,g,micro,40)
            C,R,U=source(env,g,micro,72)
            for err in (abs(C[0]-C0[0]).max(),abs(R[0]-R0[0]).max(),abs(U-U0).max()):
                print(micro,'quadrature absolute error %.10f'%err)
            assert np.max(abs(U/U0-1))<1e-7
            # Common rounded observations by analytical equality of integrals.
            assert np.max(abs(C[0]-clocks[0]))<2**-24
            assert np.max(abs(R[0]-rods[0]))<2**-24
            ok,c=score('hidden_'+micro,out,U,rods,g)
            assert np.mean((ok[:,0]==('t' not in micro)) & (ok[:,1]==('l' not in micro)))>.95
            assert c[2]==N and c[3]==N
        delay=(volume(env[1],10**8,.02),obs[1])
        ok,c=score('latency',read(clocks,delay),truth,rods,g)
        assert c[0]==N and c[2]==0 and c[3]==0
    z,w=leggauss(72)
    for mult in [1,4]:
        for width in [.5,.25]:
            u=(1+z)*width/2
            delta=.12*w@shape(mult*u)/2
            worst=abs(delta)/np.exp(.10+.04+.08+.05)
            if mult==1 and width==.25:
                assert worst>.01 and abs(delta-.12*8/(7*np.pi))<1e-12
                print('quarter segment A minimum fractional departure %.7f'%worst)
            else:assert worst<1e-12
    for amp in (.01,.001,.0001):
        # At constant unperturbed rates both equal one.
        f=amp*shape((1+z)/2)
        exact=w@(((1-f)**9/(1+f)**2)**(1/7))/2-1
        print('uniform amp %.4f normalized excess %.7f'%(amp,exact/amp**2))
        if amp==.0001:assert abs(exact/amp**2-36/49)<.001
if __name__=='__main__':main()
