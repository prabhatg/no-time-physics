"""Post-primary predictions, a finite timestamp diagnostic and coarse source bounds."""
import field as fld
from field import *
from contextlib import contextmanager
def equivalent(e):
    return 4*(root(4,.95)-root(4,geo(e,10,.75,1,0,2)[4]))
@contextmanager
def coupling(env,name):
    a,b=fld.fA,fld.fB
    try:
        if name=='gap':
            fld.fA*=equivalent(env[0])/equivalent(.02)
            fld.fB*=env[2]/.75
        yield
    finally:fld.fA,fld.fB=a,b
def trial(env,t,law,write,name,L=4096):
    with coupling(env,law):
        p=(1+control(env,1))/2
        assert 0<p<1
        runs={r:solve(L,env,t,1,r) for r in ['active','plus','minus','split','silent','reverse']}
        runs['blind']=tuple(p*x+(1-p)*y for x,y in zip(runs['plus'],runs['minus']))
        for r,(rho,v) in runs.items():
            write([name,L,*env,t,law,r,neg(rho),*v,np.angle(rho[3,1]*rho[0,2]),np.trace(rho@rho).real,neg(rho)-neg(runs['blind'][0]),p])
        assert abs(runs['active'][1][3]-runs['blind'][1][3])<1e-11
def record(env,t,rule,level,put):
    # Project field and common reference, keep time marker fully unobserved.
    L=4096
    W=weights(1)
    stamps=[];project=[]
    groups=[]
    for n,k in enumerate(range(-16,18)):
        ge=[geo(*env,k,i) for i in bits]
        mark=np.array([2/r[1] for r in ge])
        stamps.append(mark)
        time=mark if rule=='aligned' else np.full(4,t)
        C,z,stats=map(np.array,zip(*(branch(L,r,i,time[i],'active',None) for i,r in enumerate(ge))))
        amp=W[n]*z/2
        gram=np.exp(C@C.conj().T-(stats[:,0,None]+stats[None,:,0])/2)
        groups.append(gram*amp[:,None]*amp.conj()[None,:])
        project.append(amp*np.exp(-stats[:,0]/2+1j*ge[0][0]*t/h)*W[n,2])
    stamps=np.array(stamps);project=np.array(project)
    for width in (np.inf,.1,.01,.001,.0001,0):
        def tag(a):
            diff=a[:,None]-a[None,:]
            return np.exp(-diff**2/(8*width**2)) if width else (diff==0).astype(float)
        r=sum(tag(x)*g for x,g in zip(stamps,groups))
        joint=sum(y.conj()@tag(x)@y for x,y in zip(stamps.T,project.T))
        assert abs(joint.imag)<1e-10 and abs(np.trace(r)-1)<1e-8
        put([level,rule,width,stamps.min(),stamps.max(),neg(r),joint.real,np.trace(r@r).real])
def nonlinear(env,t,name,write):
    W=weights(1)
    for law in ('active','plus','minus'):
        sqA=sqB=tail=0.
        for n,k in enumerate(range(-16,18)):
            for i in bits:
                M,D,na,nb,m,u,al,ell=ge=geo(*env,k,i)
                _,_,st=branch(4096,ge,i,t,law,None)
                fourth=st[-1]**2
                lim=al*(env[1]/2-m)/2
                w=W[n,i]**2/4
                # s' >= s/sqrt(2) for H <= lim
                s=root(env[1],m)
                ca=2*u/(env[1]**2*al**2*s**3*(1+1/sqrt(2))**2)
                cb=1/(2*env[1]*nb**2)
                sqA+=w*fourth*ca**2
                sqB+=w*fourth*cb**2
                tail+=w*fourth/lim**4
        write([name,law,tail,t/h*sqrt(sqA)+2*sqrt(tail),t/h*sqrt(sqB)])
def run():
    f,write=table('challenge','case L e b q speed t coupling rule neg vacuum common energy variance n wave bias preload conditional_variance rms_H2 phase purity gain pplus')
    r,put=table('timing','case readout width earliest latest neg common purity')
    s,w=table('bounds','case rule tail annulus_delta receiver_delta')
    for mult in [8,32,128]:
        name='small'+str(mult);env=(.02/mult,10,.75,1.)
        for law in ['fixed','gap']:trial(env,T,law,write,name)
        if mult==128:
            trial(env,T,'fixed',write,name,16384)
            for rule in ['same','aligned']:record(env,T,rule,name,put)
            nonlinear(env,T,name,w)
    for rule in ['same','aligned']:record(base,T,rule,'main',put)
    nonlinear(base,T,'main',w)
    nonlinear(base,1345.129000477978,'long',w)
    t=690.4505520171881
    for n in [17,18,19]:
        env=(.02,10,28.20205271876,n*T/t)
        trial(env,t,'fixed',write,'laps'+str(n))
        nonlinear(env,t,'laps'+str(n),w)
    for a in [f,r,s]:a.close()
    # Single passive reference occupation, direct pure-state Gram.
    ge=[geo(*base,0,i) for i in bits]
    C,z,st=map(np.array,zip(*(branch(4096,v,i,T,'active',None) for i,v in enumerate(ge))))
    gram=np.exp(C@C.conj().T-(st[:,0,None]+st[None,:,0])/2)
    print('single passive level',neg(gram*z[:,None]*z.conj()[None,:]/4))
if __name__=='__main__':run()
