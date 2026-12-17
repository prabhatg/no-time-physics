"""Occupancy of a finite-band L source. Time coordinate x=m Delta t."""
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre
from flint import arb as A,ctx
ctx.prec=140
m=9059.320649
M=1100.
G=1555848.307
gamma=3.2371238962e-9*.10766812212
rho=G**4/2
H=G**2/(np.sqrt(6)*2.435e18)
C=(4*np.pi)**2*(2.5*.010753092239**2+4.5*.031693633742**2)
times=np.array([160,640,1600,4800])
def enclose(name):
    lines=Path(name+'.bins').read_text().splitlines()
    k=[list(map(A,row.split())) for row in lines[1:]]
    r=A('1555848.307')**4/2
    s=A(lines[0].split()[-1])
    a=A('9059.320649')
    f=A('3.2371238962e-9')*A('.10766812212')
    rate=sum(v/(1+q*q) for q,v in k)/s*2*f*r/a
    c=(4*A.pi())**2*(A('2.5')*A('.010753092239')**2+A('4.5')*A('.031693633742')**2)
    cap=c/(128*A.pi()*1100**2)
    bound=cap*rate*(160/a)**2/3
    earliest=(A('2.7')/(cap*rate)).sqrt()*a
    print('S cap coefficient bound160 earliest90',*(a.str(9) for a in (rate,cap,bound,earliest)))
    assert bound<A('.1')
    b=(1-4*1100**2/a**2).sqrt()
    inv=A(0)
    power=A(0)
    for q,v in k:
        h=(1+q*q).sqrt()
        n=2*f*r*v/(s*a*h*h)
        power+=n*a*h/2
        inv+=n*(2/a if q.is_zero() else ((h+q*b)/(h-q*b)).log()/(a*q*b))
    coeff=c*rate*inv/(128*A.pi()*power)
    sharp=coeff*(160/a)**2/3
    t90=a*(A('2.7')/coeff).sqrt()
    print('P integral_S_over_E sharp160 earliest90',*(j.str(10) for j in (power,inv,sharp,t90)))
    assert sharp<bound
    return float(rate.mid()),float(sharp.mid())
def matrix(name,count):
    k,r=np.loadtxt(name+'.bins').T
    r/=float(Path(name+'.bins').read_text().splitlines()[0].split()[-1])
    boost=np.sqrt(1+k**2)
    b=np.sqrt(1-4*(M/m)**2)
    N=2*gamma*r*rho/(m*boost**2)
    P=gamma*r*rho/boost
    # Interpolate onto common log nodes, preserving both counts and energy.
    E=np.geomspace(M,m*max(boost+b*k)*.501,count)
    edges=np.r_[M,np.sqrt(E[:-1]*E[1:]),E[-1]*np.sqrt(E[-1]/E[-2])]
    cap=8*np.diff((edges**2-M**2)**1.5)/(6*np.pi**2)
    W=np.zeros((count,count))
    nodes,weights=roots_legendre(count*2)
    for start in range(0,len(k),96):
        s=slice(start,start+96)
        a=m*.5*(boost[s,None]+k[s,None]*b*nodes)
        d=m*boost[s,None]-a
        i,j=(np.searchsorted(E,x)-1 for x in (a,d))
        assert i.min()>=0 and j.min()>=0
        h=(a-E[i])/(E[i+1]-E[i]);g=(d-E[j])/(E[j+1]-E[j])
        for q,u in enumerate([1-h,h]):
            for w,v in enumerate([1-g,g]):
                idx=(i+q)*count+j+w
                W+=np.bincount(idx.ravel(),(N[s,None]*weights*.5*u*v).ravel(),minlength=count**2).reshape(count,count)
    W=(W+W.T)/2
    assert abs(W.sum()/N.sum()-1)<1e-11 and abs(E@W.sum(1)/P.sum()-1)<1e-11
    p=np.sqrt(E**2-M**2)
    B=np.outer(p,p)
    D=np.outer(E,E)
    r=B/(M**2+D)
    z=np.ones_like(r)
    np.divide(np.arctanh(r),r,out=z,where=r>0)
    K=C/(192*np.pi*D)*(1+z*M**2/(M**2+D))
    assert K.max()<=C/(128*np.pi*M**2)*(1+1e-14)
    return E,cap,W,K
def solve(data,mode):
    e,cap,w,k=data
    b=w.sum(1)
    R=e@b
    def rhs(x,y):
        f=y[:-2]
        T=w@f
        src=b*(1-f)-T
        if mode=='emit':src+=f*T
        if mode=='null':src*=0
        n=f*cap
        out=n*(k@n) if mode!='free' else n*0
        return np.r_[(src-out)/cap,e@src/R,e@out/R]/m
    sol=solve_ivp(rhs,(0,4800),np.zeros(len(e)+2),t_eval=times,method='DOP853',rtol=1e-9,atol=1e-13)
    assert sol.success
    f=sol.y[:-2]; inj,out=sol.y[-2:]*m/times
    assert f.min()>-1e-10 and f.max()<1+1e-9
    a=e@(cap[:,None]*f)/R*m/times
    assert np.max(abs(inj-out-a))<1e-9
    # Equilibrium visible temperature proxy if all finite pump energy instantaneously shared
    T=(inj*R*times/m*30/(106.75*np.pi**2))**.25
    return np.array([inj,out,f.max(0),T]).T
print('x Hi_dt',*['%.8g'%(x*H/m) for x in times])
print('tag or mode x injected_over_bare sink_over_bare peak_f T_share_GeV')
for tag in ('fine640','base640','fine1600','fine4800'):
    print('input',tag)
    value,sharp=enclose(tag)
    data=matrix(tag,192)
    assert abs(data[2].sum()/value-1)<1e-10
    def report(label,Z):
        for t,row in zip(times,Z):
            print(label,t,*['%.8g'%v for v in row])
    Z=solve(data,'net')
    assert np.all(Z[:,1]<sharp*(times/160)**2)
    report(tag,Z)
    if tag=='fine640':
        assert np.max(abs(solve(data,'null')))==0
        for mode in ('free','emit'):report(mode,solve(data,mode))
        R=solve(matrix(tag,384),'net')
        report('refined',R)
        print('refinement absolute',*['%.7g'%v for v in np.max(abs(R-Z),axis=0)])
