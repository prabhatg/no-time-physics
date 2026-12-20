"""Paired density and divergence responses on the same gated sprinklings."""
import csv
import numpy as np
from scipy.stats import t,norm,chi2
from scipy.integrate import quad
from scipy.special import gammaln
from flint import arb,ctx
from network import run
ctx.prec=160
pi=np.pi
cost=np.log(47/45)
def pdf(r):return 4*pi*r*r-6*pi*r**3+8*r**4-r**5
def radial(g):return quad(lambda r:pdf(r)*g(r),0,1)[0]
p=1-radial(lambda r:(1-r)**2)
dp=-radial(lambda r:8*r*(1-r))
eta=dp/p
stencils=(.10,.05,.02,.01)
def sampler(shape,j):
    N=int(np.prod(shape))
    rng=np.random.default_rng(3551000+100*N+j)
    cell=rng.integers(0,N,N)
    n=np.bincount(cell,minlength=N)
    start=n.cumsum()-n
    X=rng.random((N,4)) # conditional on counts, grouped by cell
    pair=np.where(n==2)[0];trip=np.where(n==3)[0]
    def distances(a,b):
        v=X[a]-X[b]
        return abs(v[:,0]),np.linalg.norm(v[:,1:],axis=1)
    def active(a,b):
        u,v=distances(a,b)
        return (u<v).astype(float)
    dt,r=distances(start[pair],start[pair]+1)
    hit=dt<r
    mark=np.zeros(N);mark[pair]=hit*cost
    w=mark # ln proper cell volume score for the active two-point sector
    h=eta*w
    hb=np.zeros(N);hb[pair]=-8*cost*r*np.maximum(1-r,0)
    # Differentiate through deletion, including newly activated loops.
    wd=2*mark
    s=start[trip]
    wd[trip]=-cost*(active(s,s+1)+active(s+1,s+2)+active(s,s+2))
    wd*=(N-1)/N
    e=w+h/4;pressure=w-h/12
    assert np.max(abs(3*(e-pressure)-h))<1e-14
    # Reuse one frame draw on all active loops. Inactive links have zero response.
    assert hit.sum()>0
    checks=[run(j,dim) for dim in (1,3)]
    assert max(x[1] for x in checks)<1e-10
    # Time, space, mixed modes. Each complex amplitude represents two real tests.
    grid=np.array(np.unravel_index(np.arange(N),shape))
    q,tau=2*pi/shape[0],2*pi/shape[1]
    T=np.exp(1j*q*grid[0]);S=np.exp(1j*tau*grid[1]);U=T*S
    def mode(z,K=U):return (z@K)/N
    fields=[]
    for a,b in [(w,h),(w,hb),(wd,h),(w,np.zeros(N))]:
        x=mode(a+b/4);y=mode(a-b/12)
        fields.extend([abs(x),np.hypot(q*abs(x),tau*abs(y)),q*tau*abs(x-y)])
    # Strong check on same per-cell longitudinal obstruction.
    assert fields[2]>0 and fields[11]==0
    fd=[]
    for step in stencils:
        v=cost*((dt<r*np.exp(-4*step)).astype(float)-(dt<r*np.exp(4*step)).astype(float))/(2*step)
        fd.extend([v.sum()/N,np.dot(v,v)/N])
    return [N,j,int(sum(hit)),w.mean(),wd.mean(),h.mean(),hb.mean(),abs(mode(e,T)),abs(mode(pressure,S)),
            mode(e).real,mode(e).imag,mode(pressure).real,mode(pressure).imag,*fields,*fd]
names='N seed active score deletion shapeScore integrated T S reE imE reP imP'.split()
kinds=['record','times','delete','scalar']
names+=[k+l for k in kinds for l in ['E','Q','Curl']]
names+=[k+str(a) for a in stencils for k in ['fd','second']]
def gen():
    with open('stress.csv','w',newline='') as f:
        c=csv.writer(f,lineterminator='\n');c.writerow(names)
        for shape in [(4,4,8,8)]+[(i,)*4 for i in (6,8,10,12,16)]:
            for j in range(64):
                r=sampler(shape,j)
                c.writerow(r[:3]+['%.12g'%v for v in r[3:]])
def fit(rows,key):
    # Log of ensemble rms. Leave-one-host-index-out jackknife across sizes.
    A=lambda a:arb(str(a))
    X=[A(g[0]['N']).log()/4 for g in rows]
    m=sum(X)/len(X)
    W=[(x-m)/sum((u-m)**2 for u in X) for x in X]
    values=[[A(r[key])**2 for r in g] for g in rows]
    def slope(j):
        return -sum(w*((sum(v)-(v[j] if j>=0 else 0))/(64-(j>=0))).log() for w,v in zip(W,values))/2
    b=slope(-1);bs=[slope(j) for j in range(64)]
    sd=(A(63)/64*sum((x-sum(bs)/64)**2 for x in bs)).sqrt()
    c=A(t.ppf(.975,63))
    result=[b,b-c*sd,b+c*sd]
    assert all(x.rad()<arb('1e-30') for x in result)
    d=2/float(sd)
    power=quad(lambda v:chi2.pdf(v,63)*(norm.cdf(d-float(c)*np.sqrt(v/63))+norm.cdf(-d-float(c)*np.sqrt(v/63))),0,300)[0]
    target=2+int(key.endswith('Q'))+2*int(key.endswith('Curl'))
    print(key,*('%.6g'%x for x in [*map(float,result),power,2+((float(b)-target)/float(sd))**2,2+((float(b)-target-2)/float(sd))**2,4]),abs(float(b)-target)<.4)
def main():
    data=list(csv.DictReader(open('stress.csv')))
    rows=[[r for r in data if r['N']==str(N)] for N in [1024,1296,4096,10000,20736,65536]]
    print('p,dp,eta,cost,scoreChargeRatio',*('%.10g'%x for x in [p,dp,eta,cost,cost/(2/47)]))
    print('N active meanW meanD meanH meanB meanE_rms predictedE_rms ratioQtoE_overk curlFraction maxMeanQcomponentZ')
    for g in rows:
        N=int(g[0]['N'])
        arr=lambda k:np.array([float(r[k]) for r in g])
        rms=lambda k:np.mean(arr(k)**2)**.5
        z=max(abs(np.mean(arr(k)))*8/np.std(arr(k),ddof=1) for k in ('reE','imE','reP','imP'))
        p2=p*(1-1/N)**(N-1)/2
        p22=p*p*(1-1/N)*(1-2/N)*(1-3/N)*(1-2/N)**(N-4)/4
        pred=cost*(1+eta/4)*np.sqrt((p2-p22)/N)
        k=2*pi/(4 if N==1024 else N**.25)
        print(N,int(sum(arr('active'))),*('%.8g'%x for x in [*[arr(i).mean() for i in ['score','deletion','shapeScore','integrated']],rms('recordE'),pred,rms('recordQ')/rms('recordE')/k,rms('recordCurl')/rms('recordQ')/(np.sqrt(2)*k),z]))
    print('shape steps all hosts step mean second stepTimesSecond')
    for a in stencils:
        m,v=[np.mean([float(r[key+str(a)]) for r in data]) for key in ['fd','second']]
        print(a,'%.9g %.9g %.9g'%(m,v,v*a))
    print('p interval95 plugInPower scoreTarget scoreTargetPlus2 scoreFree tolerance')
    for key in ['T','S']+[u+v for u in kinds for v in ['E','Q','Curl'] if u+v!='scalarCurl']:
        fit(rows[1:],key)
if __name__=="__main__":gen();main()
