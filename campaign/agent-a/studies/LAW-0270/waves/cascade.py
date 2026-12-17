from analysis import *
from itertools import product,combinations
from functools import lru_cache
@lru_cache(None)
def frame(n,L):
    # Three equal lattice frequencies, signed axis identified with its reverse.
    axes={}
    for b in product(range(-6,7),repeat=3):
        if b<=(0,0,0):continue
        k=np.linalg.norm(2*n/L*np.sin(np.pi*np.array(b)/n))
        if .36<=k<=.64:axes.setdefault(round(k,10),[]).append(np.array(b))
    tris=[]
    for k,D in axes.items():
        for B in combinations(D,3):
            if all(a@b==0 for a,b in combinations(B,2)):tris.append((k,B))
    return tris
def align(y,n,L):
    x,b,p,q=y
    P=fft(np.angle(x+1j*b));W=fft((x*q-b*p)/np.hypot(x,b)**2)
    out=[]
    for k,D in frame(n,L):
        a=np.array([(P[tuple(d)]+1j*W[tuple(d)]/k)*(P[tuple(-d)]+1j*W[tuple(-d)]/k)*k for d in D])
        phase=a/abs(a)
        out.append([k,abs(a.sum())**2,np.sum(abs(a)**2),abs(phase.sum())**2/3])
    return np.array(out)
def quantile(k,a,q):
    # midpoint CDF interpolation
    return np.interp(q,(np.cumsum(a)-.5*a)/a.sum(),k)
def calc(tag):
    n,L,mul,s,end=cases[tag]
    data=np.memmap(root/tag,dtype='float64',mode='r').reshape(-1,4,n,n,n)
    t,K,D,V,*extra=np.loadtxt(root/(tag+'.raw')).T
    loga=extra[-1];e=K+D+V
    assert len(data)==(end-480)//40+1
    rows=[];corr=[]
    for j,y in enumerate(data):
        time=j*40+480
        dump=tag in ['fine','base'] and time in [640,1600]
        info,k,a,b=measure(y,n,L,loga[time*4],tag+str(time)+'.dat' if dump else None)
        assert abs(info[0]-e[time*4])<1e-9
        w=((K-D/3-V)/e)[(time-40)*4:time*4+1]
        p50,p90=quantile(k,a,.5),quantile(k,a,.9)
        pos=k>0
        geom=np.exp(np.average(np.log(k[pos]),weights=a[pos]))
        sel=(k>p50*np.exp(-.25))&(k<=p50*np.exp(.25))
        # d rho/dln k = p^4 f/(2pi²), energies expressed in G^4
        occ=2*np.pi**2*(1555848.307/9059.32)**4*a[sel].sum()/(.5*p50**4)
        mean=a[pos].sum()/np.sum(a[pos]/k[pos])
        F=align(y,n,L)
        corr.append(F)
        rows.append([time,*info,np.trapezoid(w,dx=.25)/40,p50,p90,geom,occ,mean,F[:,1].sum()/F[:,2].sum(),F[:,3].mean(),np.max(abs(np.angle(y[0]+1j*y[1])))])
    A=np.array(rows);C=np.array(corr)
    np.savetxt(tag+'.evo',A,fmt='%.8g',header='s E angle UV rmin rmax w_last40 p50 p90 geo occ mean aligned phase anglemax')
    for lo,hi in [(480,800),(800,1600),(640,1600),(1600,2400),(2400,4800)]:
        if end<hi:continue
        m=(A[:,0]>=lo)&(A[:,0]<=hi);Z=A[m]
        def slope(i,off=0):return np.polyfit(np.log(Z[:,0]-off),np.log(Z[:,i]),1)[0]
        B=C[m]
        def say(*vals):print(tag,lo,hi,*['%.6g'%a for a in vals])
        say(max(Z[:,3]),np.mean(Z[:,2]),Z[-1,7],Z[-1,8],slope(7),slope(8),slope(9),-slope(10),slope(7,300),slope(11),B[:,:,1].sum()/B[:,:,2].sum(),B[:,:,3].mean(),np.mean(Z[:,6]))
    print('phase_triples',tag,len(C[0]),*['%.5g'%v for v in np.unique(C[0,:,0])])
    print('energy_drift',tag,'%.7g'%max(abs(e/e[0]-1)))
if __name__=='__main__':calc(sys.argv[1])
