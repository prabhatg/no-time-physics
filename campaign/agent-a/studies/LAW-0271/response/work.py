from probe import *
from scipy.fft import fftn,ifftn
from scipy.integrate import simpson
def work(tag):
    n,L,k=np.loadtxt(dest/(tag+'.par'))
    n=int(n)
    data=np.memmap(dest/(tag+'.snap'),mode='r',dtype='float64').reshape(-1,4,n,n,n)
    assert len(data)==257
    u=np.fft.fftfreq(n)
    k1=(2*n/L*np.sin(np.pi*u))**2
    a,b,c=np.ix_(k1,k1,k1)
    w=np.sqrt(1+a+b+c)
    sel=abs(w-np.sqrt(1+k1[3 if n!=56 else 4]))<1e-7
    ls=[]
    for i,(x,y,p,q) in enumerate(data):
        r=np.sqrt(x*x+y*y)
        v=(x*p+y*q)/r
        vt=(x*q-y*p)/r
        phi=r-1
        unit=(x+1j*y)/r
        src=vt**2/r;grad=0
        for j in range(3):
            rp=np.roll(r,1,j)
            d=1-(unit*np.roll(unit.conj(),1,j)).real
            grad+=np.mean((r-rp)**2+2*r*rp*d)
            src-=(n/L)**2*(rp*d+np.roll(r*d,-1,j))
        self=.25*r**3*(1-r**4)+phi
        fv=fftn(v,norm='forward');fp=fftn(phi,norm='forward')
        inv=ifftn(fv/w,norm='forward').real
        kinetic=16*np.mean(p*p+q*q);grad*=16*(n/L)**2;pot=np.mean((1-r**4)**2)
        E=kinetic+grad+pot
        if i==0:
            denom=E
            z0=(fp+1j*fv/w)[sel]
            zhom=fp.flat[0]+1j*fv.flat[0]
        z=(fp+1j*fv/w)[sel]
        hom=fp.flat[0]+1j*fv.flat[0]
        # Single shell statistical memory normalized by geometric mean of norms
        corr=np.vdot(z0,z)/np.linalg.norm(z)/np.linalg.norm(z0)
        J=16*np.mean(v*inv+phi*ifftn(fp*w,norm='forward').real)/denom
        A,B=[32*np.mean(inv*f)/denom for f in (src,self)]
        ER=16*sum(np.sum(abs(h)**2) for h in [fv,w*fp])/denom
        wEOS=(kinetic-grad/3-pot)/E
        ls.append([i/4,J,A,B,E,wEOS,ER,corr.real,corr.imag,abs(hom),abs(zhom)])
    out=np.array(ls)
    np.savetxt(tag+'.flow',out,fmt='%.11g',header='t J angular self E pressureRatio ER realC imagC absZ0 absStart')
    print(tag,'done',flush=True)
if __name__=='__main__':
    with ThreadPoolExecutor(max_workers=int(os.getenv('WORK_JOBS',3))) as pool:
        list(pool.map(work,[c[0] for c in caseset if c[-1]]))
