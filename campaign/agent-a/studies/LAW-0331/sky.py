"""Conditional small-fluctuation test. The two distance surveys share one path.
Uses the six anisotropic DESI pairs and binned Pantheon, no external r_d or H0."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import block_diag,solve_triangular
from scipy.optimize import minimize
from scipy.special import logsumexp
from flint import arb,arb_mat,ctx
ctx.prec=128
bao=np.loadtxt('bao.dat');sn=np.loadtxt('sn.dat')
z=np.r_[bao[:,0],sn[:,0]];nb=len(bao);n=len(z)
_,M,m,H,h,r=bao.T
obs=np.r_[np.log(M/H),sn[:,1]]
cov=block_diag(np.diag((m/M)**2+(h/H)**2-2*r*m*h/(M*H)),np.loadtxt('sncov.dat'))
white=solve_triangular(np.linalg.cholesky(cov),np.eye(n),lower=True)
offset=white@np.r_[np.zeros(nb),np.ones(n-nb)]
def cone(z,om=.30):
    # J_k = integral a^3 dt (eta_obs-eta)^k, x = log(1+z)
    def rhs(x,j):
        g=np.sqrt(om*np.exp(3*x)+1-om)
        return -np.r_[np.exp(-3*x),np.arange(1,4)*np.exp(x)*j[:3]]/g
    y=solve_ivp(rhs,[18.,0],np.zeros(4),method='DOP853',dense_output=True,rtol=1e-11,atol=1e-24,max_step=.08)
    assert y.success
    return (4*np.pi/3)*y.sol(np.log1p(z))[-1]
def grid(num):
    x=np.unique(np.r_[np.linspace(0,z.max(),num+1),z])
    ix=np.searchsorted(x,z)
    W=(np.arange(len(x)-1)<ix[:,None])*np.diff(x)/2
    W=np.pad(W,((0,0),(1,0)))+np.pad(W,((0,0),(0,1)))
    V=cone(x)
    q=V[0]/V-1
    assert min(np.diff(q))>=0
    return x,ix,W,q
def mean(E,ix,W):
    dm=W@(1/E)
    return np.r_[np.log(dm[:nb]*E[ix[:nb]]),5*np.log10(dm[nb:]*(1+z[nb:]))]
def model(om,w=-1):
    E=np.sqrt(om*(1+x)**3+(1-om)*(1+x)**(3*(1+w)))
    base=mean(E,ix,W)
    R=-W/(2*E**3)/(W@(1/E))[:,None]
    R[range(nb),ix[:nb]]+=1/(2*E[ix[:nb]]**2)
    R[nb:]*=5/np.log(10)
    # multiply by Brownian increments without a dense covariance
    B=(white@R)[:,::-1].cumsum(1)[:,::-1]*np.sqrt(np.diff(q,prepend=0))
    return white@(obs-base),B@B.T,E
def curve(om,a):
    y,C,_=model(om)
    d,U=np.linalg.eigh(C)
    w=1/(1+a[:,None]**2*d)
    yy=U.T@y;t=U.T@offset
    norm=w@(t*t)
    mag=(w@(t*yy))/norm
    chi=(w*(yy-mag[:,None]*t)**2).sum(1)
    return chi-np.log(w).sum(1),norm,mag,chi
def score(p,modelname):
    om,v=p
    if modelname=='noise':return curve(om,np.array([v]))[0][0]
    y,_,_=model(om,v)
    return np.linalg.norm(y-offset*(offset@y/(offset@offset)))**2
def posterior(step,da):
    O=np.arange(.15,.4500001,step);A=np.arange(0,.1500001,da)
    grid=np.array([curve(o,A) for o in O])
    logp=-.5*(grid[:,0]+np.log(grid[:,1]))
    logp[[0,-1]]-=np.log(2);logp[:,[0,-1]]-=np.log(2)
    p=np.exp(logp-logsumexp(logp))
    C=p.sum(0);v=p.sum(1)
    # interpolate probability in symmetric grid cells
    quant=lambda a,w:np.interp([.05,.5,.95],w.cumsum()-w*.5,a)
    print('posterior O A 5 50 95',*quant(O,v),*quant(A,C))
    print('posterior predictive whitened residual tail',np.sum(p*chi2.sf(grid[:,3],n-1)))
    if step==.001:
        # Enclose the discrete posterior CDF bracket conditional on decimal
        # log weights. No certificate for survey likelihood modeling.
        rows=[sum(arb(str(l)).exp() for l in col) for col in logp.T]
        total=sum(rows)
        prev=arb(0)
        for i,s in enumerate(rows):
            f=(sum(rows[:i])+s/2)/total
            if f>arb('0.95'):
                assert prev<arb('0.95')
                t=arb(str(A[i-1]))+(arb('0.95')-prev)*(arb(str(A[i]))-arb(str(A[i-1])))/(f-prev)
                print('conditional Arb interpolated 95',t.str(14))
                break
            prev=f
    return O,A,p
def interval(o,a):
    # Recheck the determinant and profiled quadratic conditional on the rounded transfer matrix
    y,C,_=model(o)
    def mat(x):return arb_mat([[arb(str(v)) for v in row] for row in x])
    A=mat(C)*arb(str(a))**2+mat(np.eye(n))
    t=mat(offset[:,None]);b=mat(y[:,None]);R=A.inv()
    val=lambda u,v:(u.transpose()*R*v)[0,0]
    dev=val(b,b)-val(b,t)**2/val(t,t)+A.det().log()
    print('conditional Arb amplitude and deviance',arb(str(a)).str(12),dev.str(13))
    assert abs(float(dev)-score([o,a],'noise'))<1e-6
def nonlinear(om,a):
    rng=np.random.default_rng(33109)
    _,_,E=model(om)
    G=np.cumsum(rng.normal(size=(4096,len(q)))*np.sqrt(np.diff(q,prepend=0)),axis=1)
    for amp in [a,.7]:
        y=E**2+amp*G
        ok=y.min(1)>0
        print('A invalid fraction',amp,1-ok.mean())
        if amp<.2:
            out=[]
            for f in y[ok][:512]:
                delta=f-E**2
                linear=(-W@(delta/(2*E**3)))/(W@(1/E))
                linear[:nb]+=delta[ix[:nb]]/(2*E[ix[:nb]]**2)
                linear[nb:]*=5/np.log(10)
                r=white@(mean(np.sqrt(f),ix,W)-mean(E,ix,W)-linear)
                out.append(np.linalg.norm(r-offset*(r@offset)/(offset@offset)))
            print('nonlinear residual norm median 95',*np.quantile(out,[.5,.95]))
def fit(num):
    global x,ix,W,q
    x,ix,W,q=grid(num)
    print('resolution',num)
    result=[]
    for name,bounds,start,k in [('lcdm',(-1,-1),-1.,2),('w',(-1.5,-.5),-1.,3),('noise',(0,.15),.015,3)]:
        res=minimize(score,[.3,start],args=(name,),method='Nelder-Mead',bounds=[(.15,.45),bounds],options={'xatol':1e-10,'fatol':1e-10})
        assert res.success
        o,v=res.x
        if name=='noise':
            scan=[curve(u,np.linspace(0,.15,101))[0].min() for u in np.linspace(.15,.45,61)]
            assert res.fun<=min(scan)+1e-7
            y,C,E=model(o)
            if score([result[0][0],0],'noise')<=res.fun+1e-7:o,v=result[0][0],0.
        else:y,C,E=model(o,v)
        A=np.eye(n)+(v*v*C if name=='noise' else 0)
        R=np.linalg.inv(A);mag=(offset@R@y)/(offset@R@offset)
        chi=(y-mag*offset)@R@(y-mag*offset)
        value=chi+np.linalg.slogdet(A)[1]
        print(name,'Om w_or_A offset chi dev AIC',o,v,mag,chi,value,value+2*k)
        result.append([o,v])
    O,amps,P=posterior(.002 if num==300 else .001,.001 if num==300 else .0005)
    if num==600:
        o,a=result[2]
        print('conditional cold shift at fixed baryons',o-result[0][0])
        limit=np.interp(.95,P.sum(0).cumsum()-.5*P.sum(0),amps)
        interval(o,a);interval(o,limit)
        nonlinear(o,limit)
        print('z q rms logH at .01 and 95',np.c_[z[:nb],q[ix[:nb]],np.sqrt(q[ix[:nb]])[:,None]*np.array([.01,limit])/(2*E[ix[:nb],None]**2)])
        print('endpoint required sigma at upper limit',(1-o)/limit)
        np.savetxt('posterior.dat',np.c_[amps,P.sum(0)],fmt='%.13g')
if __name__=='__main__':
    from scipy.stats import chi2
    fit(300);fit(600)
