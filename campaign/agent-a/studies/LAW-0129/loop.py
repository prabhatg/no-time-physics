"""Static charge sectors, magnetic circulation, matter, finite transfers, recoil."""
from law import *
from scipy.linalg import eigh,expm
from itertools import product
times=(0,.125,.5,1.,2.)
gs=(0,.25,1.,4.)
def diag(n,m,mode='base'):
    # Aligned bases: (m,current loop index)=(0,n),(1,n),(2,n−1),(3,n−1)
    u=n-(m>=2)
    x=m+u;y=-u
    if mode=='mixed':return x*x+2*y*y+.5*(x*y+y*y)
    if mode=='gated':return x*x+2*y*y+.5*(m>=3)*x*y
    return x*x+2*y*y
def matrix(cut,m,g,mode='base'):
    n=np.arange(-cut,cut+1)
    mag=-g*(np.eye(len(n),k=1)+np.eye(len(n),k=-1))
    return np.diag(diag(n,m,mode))+mag
def prop(H):
    e,V=eigh(H,driver='evd')
    return lambda t:(V*np.exp(-1j*t*e))@V.T.conj()
def phases():
    rows=[];errs=[];pulse=[];weights=[]
    for n in range(-3,4):
        for mode in ('base','mixed','gated'):
            w=[diag(n,m,mode) for m in range(4)]
            diff=np.diff(w)
            if mode=='base':
                check(diff,[2*n+1,2-4*n,2*n+3]);check(sum(diff),6)
            if mode=='mixed':check(sum(diff),6+1.5*(1-n))
            if mode=='gated':check(sum(diff),6+.5*(n+2)*(1-n))
            weights.append(dict(n=n,case=mode,first=diff[0],second=diff[1],third=diff[2],gap=sum(diff)))
    save('work',weights)
    for cut,g in product((8,16,32,64),gs):
        H=[matrix(cut,m,g) for m in range(4)]
        I=np.eye(len(H[0]));v=I[cut]
        check(H[3]-H[0],6*I)
        U=[prop(h) for h in H]
        for mode in ('base','mixed','gated'):
            D=matrix(cut,3,g,mode);V=prop(D)
            for tau in times:
                x=U[0](tau)@v;y=V(tau)@v
                overlap=np.vdot(x,y)
                err=np.linalg.norm(y-np.exp(-6j*tau)*x)
                if mode=='base':check(err)
                if cut==16 and tau==.5:
                    check(y,expm(-1j*D*tau)@v)
                rows.append(dict(cut=cut,g=g,mode=mode,t=tau,re=overlap.real,im=overlap.imag,
                    contrast=abs(overlap),error=err,boundary=sum(abs(y[[0,-1]])**2)))
        for dt in (.125,.0625,.03125):
            approx=U[2](dt)@U[1](dt)
            ref=U[0](2*dt)*np.exp(-4j*dt)
            err=np.linalg.norm(approx-ref,2)
            assert err<=4*g*dt*dt+1e-9
            pulse.append(dict(cut=cut,g=g,dt=dt,fullError=err,bound=4*g*dt*dt,
                launchError=np.linalg.norm((approx-ref)@v)))
    save('phase',rows);save('pulse',pulse)
    for c in (8,16,32):
        prev=[r for r in rows if r['cut']==c]
        last=[r for r in rows if r['cut']==64]
        e=max(abs(r[l]-s[l]) for r,s in zip(prev,last) for l in ['re','im','contrast'])
        errs.append(dict(cut=c,phaseMax=e))
        if c>=16:assert e<1e-7
    print('phase convergence',errs)
    save('convergence',errs)
def closed():
    # Four positions of the paid source. Each exchange moves one unit and changes
    # the electric field on the chosen arm. Body energy .5m, full coherent inverse.
    rows=[]
    for cut,g in product((8,16,32,64),gs):
        L=2*cut+1
        I=np.eye(L)
        bare=np.array([0,1,3,6])
        matter=np.arange(4)*.5;source=7.5-bare-matter
        for err in (0,.125):
            H=np.kron(-.5*(np.eye(4,k=1)+np.eye(4,k=-1)),I)
            contact=H.copy()
            for j in range(4):
                sl=slice(j*L,(j+1)*L)
                H[sl,sl]=matrix(cut,j,g)+(source[j]+matter[j]+err*(j==3))*I
            E,V=eigh(H,driver='evd')
            for tau in times:
                x=V@(V[cut]*np.exp(-1j*tau*E))
                p=abs(x.reshape(4,L))**2;mu=p.sum(axis=1)
                check(mu.sum(),1)
                electric=sum(p[j]@diag(np.arange(-cut,cut+1),j) for j in range(4))
                z=x.reshape(4,L)
                magnetic=-2*g*np.vdot(z[:,1:],z[:,:-1]).real
                coupling=np.vdot(x,contact@x).real
                balance=mu@(matter+source)+electric+magnetic+coupling+err*mu[-1]
                check(balance,7.5)
                rev=V@(np.exp(-1j*tau*E)*(V.T@x.conj()))
                check(rev,np.eye(1,len(x),cut)[0])
                if g==err==0:
                    free=expm(.5j*tau*(np.eye(4,k=1)+np.eye(4,k=-1)))[:,0]
                    check(mu,abs(free)**2)
                rows.append(dict(cut=cut,g=g,offset=err,t=tau,P0=mu[0],P1=mu[1],P2=mu[2],P3=mu[3],
                    electric=electric,magnetic=magnetic,source=mu@source,matter=mu@matter,coupling=coupling,
                    offsetEnergy=err*mu[3],balance=balance))
    save('closed',rows)
    for c in (8,16,32):
        prev=[r for r in rows if r['cut']==c];last=[r for r in rows if r['cut']==64]
        e=max(abs(r[key]-s[key]) for r,s in zip(prev,last) for key in ['P3','electric','magnetic'])
        print('paid convergence',c,e)
        if c>=16:assert e<1e-7
def mechanics():
    rows=[]
    # Physical length coordinate X in units ell. Common positive stiffness factor
    # h(X)=1+X+X²/2. Trap energy X²/2. Units J=ell=hbar=1.
    for x,M,t in product((-.01,0,.01),(1,5),times):
        K=1+x+x*x/2
        force=-6*(1+x)
        a=1/sqrt(M);b=sqrt(7/M)
        X0=x*cos(a*t);X1=(x+6/7)*cos(b*t)-6/7
        p0=-M*a*x*sin(a*t);p1=-M*b*(x+6/7)*sin(b*t)
        check(.5*X0**2+p0*p0/(2*M),.5*x*x)
        check(.5*X1**2+6*(1+X1+.5*X1**2)+p1*p1/(2*M),.5*x*x+6*K)
        rows.append(dict(X=x,mass=M,t=t,gap=6*K,force=force,clampForce=-force,
              prescribedImpulse=force*t,freeImpulse=p1-p0,freeDisplacement=X1-X0))
    save('recoil',rows)
    ref=[]
    for gap,t in product((1,1.5),times):
        shift=int(6/gap);check(shift*gap,6)
        span=24
        # Equal packet on [shift,shift+span), lowered exactly without wrap.
        up=np.r_[np.zeros(shift),np.ones(span)]/sqrt(span)
        low=np.r_[np.ones(span),np.zeros(shift)]/sqrt(span)
        phase=np.exp(-1j*t*gap*np.arange(span+shift))
        visibility=np.vdot(up*phase,low*phase)*np.exp(-6j*t)
        check(abs(visibility),1-shift/span)
        total=np.exp(-1j*t*6)*np.exp(1j*t*gap*shift)
        check(total,1)
        ref.append(dict(gap=gap,t=t,steps=shift,levels=span+shift,overlap=abs(visibility),
             bareReal=cos(6*t),bareImag=-sin(6*t),partialReal=visibility.real,partialImag=visibility.imag,
             resonantReal=total.real,resonantImag=total.imag))
    save('reference',ref)
if __name__=='__main__':phases();closed();mechanics()
