from spectrum import *
from itertools import product
raylist=[(1,0,0),(1,1,0),(2,0,0),(2,2,0)]
def field(tag,L,k):
    return mode(tag,2*np.pi*k/L)
def image(E,t,T=16):
    return (np.exp(-E*t)+np.exp(-E*(T-t)))/(-np.expm1(-E*T))
def scan(tag,L,n,tau,k):
    E0=acosh(exact(tag)[4])
    P=2*np.pi*np.array(n)/L
    a,za=field(tag,L,k)
    b,zb=field(tag,L,np.array(n)[:,None]-k)
    shell=a+b;low=shell.min()
    half=mode(tag,P/2)[0]
    shared=2*half
    assert np.all(shell>=2*E0-1.e-10)
    c=lambda E:sqrt(max(0,E**2-4*E0**2))/np.linalg.norm(P)
    hit=(np.abs(shell-low)<1.e-11)
    w=za*zb
    data=[low,shared,c(low),c(shared),hit.sum(),sum(w[hit])/w.sum()]
    if L in (4,6,8):
        for t in [2,3]:
            raw=lambda t:w@ (image(a,t)*image(b,t))
            clean=lambda t:w@image(shell,t)
            r=raw(t)/raw(t+1);s=clean(t)/clean(t+1)
            indiv=image(half,t)/image(half,t+1)
            exactratio=image(shared,t)/image(shared,t+1)
            # Exact temporal phase projection, repeated for only the symmetric sharing.
            cph=0.
            for u in 2*np.pi*np.arange(8)/8:
                def line(t):
                    return np.exp(-half*t)/(1-np.exp(-16*half+1j*u))+np.exp(-half*(16-t)-1j*u)/(1-np.exp(-16*half-1j*u))
                cph+=abs(line(t))**2/8
            assert abs(cph/image(shared,t)-1)<1.e-8
            data+=[np.log(r),np.log(s),2*np.log(indiv),np.log(exactratio)]
    return data
if __name__=='__main__':
    print('tag L label twist low symmetric cLow cSym degeneracy fracZeroTempWeight then for t2 t3 rawLocal windingLocal rawProjected windingProjected')
    for tag in models:
        for L in [4,6,8,16,32,64]:
            grid=np.indices((L,L,L)).reshape(3,-1)
            for n in (raylist+([(L//4,0,0)] if L>8 else [])):
                for tau in ([0,1] if n[0]==1 and n in raylist else [0]):
                    k=grid+tau*np.array(n)[:,None]/2
                    data=scan(tag,L,n,tau,k)
                    print(tag,L,','.join(map(str,n)),tau,*['%.10g'%x for x in data])
