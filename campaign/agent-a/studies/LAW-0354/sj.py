"""Embedded derivative proxy on fixed-density diamonds. All randomness by host."""
import numpy as np,csv
from scipy.spatial.distance import cdist
from scipy.stats import t,chi2,norm
from scipy.integrate import quad
from flint import arb,ctx
ctx.prec=160
def points(j):
    r=np.random.default_rng(354900+j)
    t0=r.random(1024)**.25
    t=(1-t0)*r.choice([-1,1],len(t0))
    x=r.standard_normal((len(t),3))
    x*=(t0*r.random(len(t))**(1/3)/np.linalg.norm(x,axis=1))[:,None]
    return np.column_stack((t,x))
def state(X):
    t=X[:,0]
    c=t[:,None]-t>cdist(X[:,1:],X[:,1:])
    l=(c & (c.astype(float)@c==0)).astype(float)
    M=1j*(l-l.T)/(2*np.pi*np.sqrt(6))
    d,u=np.linalg.eigh(M)
    assert np.allclose(d,-d[::-1])
    m=d>1e-11
    return u[:,m]*np.sqrt(d[m])
def jets(X,U,b):
    # Local quadratic polynomial least squares. Arbitrary embedded coordinates.
    n=len(X);i,j=np.triu_indices(4)
    z=np.empty((n,6,U.shape[1]),complex)
    worst=0
    for a in range(0,n,32):
        Y=(X[None]-X[a:a+32,None])/b
        P=np.concatenate([np.ones((*Y.shape[:2],1)),Y,Y[:,:,i]*Y[:,:,j]],2)
        WP=P.transpose(0,2,1)*np.exp(-.5*np.sum(Y*Y,axis=2))[:,None]
        M=WP@P
        worst=max(worst,np.linalg.cond(M).max())
        W=np.linalg.solve(M,np.broadcast_to(np.eye(15)[:,[1,2,3,4,5,9,12,14]],(len(Y),15,8))).transpose(0,2,1)@WP
        z[a:a+32,:4]=W[:,:4]@U/b
        z[a:a+32,4:5]=W[:,4:5]@U*(2/b**2)
        z[a:a+32,5:6]=W[:,5:8].sum(axis=1,keepdims=True)@U*(2/b**2)
    return [U]+[z[:,i,:] for i in range(6)],worst
def evaluate(X,U,b,R):
    # For either real field T00 = .5 dt^2 + (1/2-2xi)|grad|^2 -2xi phi lap phi.
    z,cond=jets(X,U,b)
    forms=[(1,1,.5),(2,2,1/6),(3,3,1/6),(4,4,1/6),(0,6,-1/6),(6,0,-1/6)]
    G=np.einsum('ina,jna->ijn',np.array(z),np.conjugate(z),optimize=True)
    diag=4*sum(c*d*(G[i,k]*G[j,l]).real for i,j,c in forms for k,l,d in forms)
    assert min(diag)>0
    radius2=(X*X).sum(1)
    waves=np.sum(abs(z[5]-z[6])**2,axis=1)
    # Exact contraction of divergence of interpolating-field stress using jets:
    # 2 independent real fields per complex species. Odd commutator sign matters.
    def composite(g,h):
        return 2*(np.sum(abs(g)**2,1)*np.sum(abs(h)**2,1)
                  +abs(np.sum(g*h.conj(),1))**2)
    div=composite(z[5]-z[6],z[1])
    normdiv=composite(z[5],z[1])+composite(z[6],z[1])
    out=[]
    for f in (.2,.32):
        w=np.exp(-radius2/(2*(f*R)**2));w/=w.sum()
        q=sum(c*(z[i].T@(w[:,None]*z[j])) for i,j,c in forms)
        var=4*np.vdot(q,q).real
        local=np.dot(w*w,diag)
        residual=np.sqrt((w@waves)/(w@(G[5,5]+G[6,6]).real))
        out.append((np.sqrt(var),np.sqrt(local),np.sqrt(w@w),residual,local/var,cond,np.sqrt(w@div/(w@normdiv))))
    return out
def fmt(v):return '%.12g'%v
def generate():
    with open('sj.csv','w',newline='') as out:
        tab=csv.writer(out,lineterminator='\n')
        tab.writerow('seed n R bw f rms diag white residual diagFrac maxCond divRatio'.split())
        for j in range(12):
            P=points(j)
            for n in (128,256,512,1024):
                R=(3*n/(2*np.pi))**.25;X=R*P[:n];U=state(X)
                for name,b in [('fixed',.9),('scaled',.25*R)]:
                    for f,v in zip((.2,.32),evaluate(X,U,b,R)):
                        tab.writerow([j,n,fmt(R),name,f,*map(fmt,v)])
def summarize():
    rows=list(csv.DictReader(open('sj.csv')))
    crit=t.ppf(.975,11)
    print('bandwidth fraction observable p mean95lo mean95hi power2vs4 scores_p0_p2_p3_p4_free')
    for kind in ['fixed','scaled']:
        for f in ['0.2','0.32']:
            vals=[r for r in rows if r['bw']==kind and r['f']==f]
            for y in ['rms','diag','white']:
                slopes=[]
                for j in range(12):
                    group=[r for r in vals if int(r['seed'])==j]
                    # Equal log R spacing ln(2)/4. Use exact printed input strings.
                    logs=[arb(r[y]).log() for r in group]
                    slopes.append(-2*sum(a*x for a,x in zip((-3,-1,1,3),logs))/(5*arb(2).log()))
                p=sum(slopes)/12
                sd=(sum((u-p)**2 for u in slopes)/11).sqrt()
                se=sd/arb(12).sqrt()
                a,b=p-arb(str(crit))*se,p+arb(str(crit))*se
                for x in [p,a,b]:assert x.rad()<arb('1e-35')
                d=2/float(se)
                power=quad(lambda v:chi2.pdf(v,11)*(norm.cdf(d-crit*np.sqrt(v/11))+norm.cdf(-d-crit*np.sqrt(v/11))),0,160,epsabs=1e-10)[0]
                assert np.isfinite(power) and 0<=power<=1.00000001
                # Descriptive squared mean discrepancy in empirical SE units, one common normalization.
                score=[((float(p)-u)/float(se))**2+2 for u in (0,2,3,4)]+[4]
                print(kind,f,y,*('%.7g'%x for x in [float(p),float(a),float(b),power,*score]))
            print('meanResidual diagonalFraction maxCondition meanDivRatio',*('%.6g'%x for x in [np.mean([float(r['residual']) for r in vals]),np.mean([float(r['diagFrac']) for r in vals]),max(float(r['maxCond']) for r in vals),np.mean([float(r['divRatio']) for r in vals])]))
if __name__=='__main__':
    generate()
    summarize()
