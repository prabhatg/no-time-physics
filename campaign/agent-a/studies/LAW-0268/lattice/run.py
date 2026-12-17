from pathlib import Path
import numpy as np,sys,subprocess,tempfile,math
def initial(n,L,seed,cut,kind):
    rng=np.random.default_rng(seed)
    quads=np.zeros((4,n,n,n),complex)
    a=(1+np.sqrt(.5))**.25
    if kind.startswith('fall'):a=float(kind[4:])/100.
    C=np.array([a*a*(7*a**4-3)/4,a*a*(a**4-1)/4])
    eps=9059.320649/(2.435e18*.938272)**.5
    z=math.ceil(cut*L/(2*math.pi))
    for i in range(z+1):
        for j in range(-z,z+1):
            for k in range(-z,z+1):
                if (i,j,k)<=(0,0,0):continue
                p=np.array([i,j,k]); q=2*np.pi*p/L
                if q@q>cut**2 or min(C+q@q)<=0:continue
                om=np.sqrt(C+q@q)
                # Symmetrized oscillator covariance. Complex coefficients, opposite waves conjugate.
                g=rng.standard_normal((2,4));v=(g[0]+1j*g[1])*eps*np.sqrt(np.r_[1/om,om]/(4*L**3))
                quads[:,i,j,k]=v;quads[:,-i,-j,-k]=v.conjugate()
    u=np.fft.ifftn(quads,axes=(1,2,3),norm='forward').real.copy()
    if kind=='rad':u[1::2]=0.
    if kind=='null':u[:]=0.
    u[0]+=a
    if kind.startswith('fall'):u[2]+=.25*a*a*np.sqrt(2-a**4)
    u[3]-=np.mean(u[0]*u[3]-u[1]*u[2])/np.mean(u[0])
    return u
def calc(n,L,mul=12,seed=268,cut=.9,kind='both',end=240,spacing=40,start=0,analyze=None):
    with tempfile.TemporaryDirectory() as d:
        dest=Path(d)/'grid'
        initial(n,L,seed,cut,kind).tofile(dest)
        r=subprocess.check_output(['./fields',str(n),str(L),str(mul),str(end),str(dest),str(int(mul*spacing)),str(mul*start)])
        raw=np.loadtxt(r.splitlines()).T
        data=np.memmap(dest,mode="r",dtype='float64').reshape(-1,4,n,n,n)
        if analyze:analyze(data,L,raw,start,spacing)
        snaps=data[::int(40/spacing)].copy()
        del data
    t,K,D,V,A,B,M,U,J,X,Y,Z,Q,H,hess,mx,loga=raw
    energy=K+D+V
    assert np.all(np.isfinite(energy)) and abs(energy[0]-(1 if kind.startswith('fall') else .5))<1e-8
    w=(K-V-D/3)/energy
    frac=(A+B)/energy
    step=(D>.01*energy)
    times=t[step]
    rows=np.array([t,energy,w,D/energy,frac,X,Y,Z,M,U,Q/energy**2,H,hess,mx/energy,J,loga]).T
    def avg(x,l=160):
        return np.trapezoid(x[t>=l],t[t>=l])/(end-l)
    def stats(l):
        u0=U[np.where(t==l)[0][0]]
        return [avg(w,l),avg(frac,l),avg(D/energy,l),avg(Q/energy**2,l),avg(H,l),avg(hess,l),
                (1-(4*(1-avg(M,l))-32*(U[-1]-u0)/(end-l))/avg(energy,l))/3]
    ang=[]
    p=2*np.pi*np.fft.fftfreq(n)
    xx,yy,zz=np.ix_(p,p,p); k=np.sqrt(xx*xx+yy*yy+zz*zz)
    lap=4*(np.sin(xx/2)**2+np.sin(yy/2)**2+np.sin(zz/2)**2)/(L/n)**2
    mask=(abs(xx)>np.pi*2/3)|(abs(yy)>np.pi*2/3)|(abs(zz)>np.pi*2/3)
    for j,a in enumerate(snaps):
        x,y,p1,q=a
        z=x+1j*y
        edges=[np.angle(np.roll(z,-1,axis=i)*z.conjugate()) for i in range(3)]
        count=0
        for i in range(3):
            l=(i+1)%3
            c=edges[i]+np.roll(edges[l],-1,axis=i)-np.roll(edges[i],-1,axis=l)-edges[l]
            count+=int(np.sum(abs(c)>np.pi))
        power=16*np.abs(np.fft.fftn(a,axes=(1,2,3),norm='forward'))**2
        modes=power[2:].sum(axis=0)+np.exp(-2*loga[(j*40+start)*4])*lap*power[:2].sum(axis=0)
        assert abs(modes.sum()-K[(j*40+start)*4]-D[(j*40+start)*4])<1e-9
        phase=abs(np.mean(z/abs(z)))
        ang.append([j*40+start,count,phase,modes[mask].sum()/energy[(j*40+start)*4],modes[k*n/L>=1.4].sum()/energy[(j*40+start)*4]])
    summary=[times[0] if len(times) else -1,max(abs(energy/energy[0]-1)),max(abs(J)),*stats(end-80),*stats(end-40)[:2],ang[-1][2],max(a[3] for a in ang),ang[-1][4]]
    return np.array(summary),rows,ang
if __name__=='__main__':
    args=sys.argv
    u,_,v=calc(*map(int,args[1:5]),float(args[5]),args[6])
    print(*['%.7g'%i for i in u]);print(v[-1])
