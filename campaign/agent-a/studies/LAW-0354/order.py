"""An invariant ruler from two intervals and their order intersection."""
import csv
import numpy as np
from scipy.optimize import brentq
from scipy.stats import binom
sizes=[1024,4096,16384,65536]
R=128
pairs={
    'reference':((0,-.2,0,0),(0,.2,0,0)),
    'boosted':((-.15,-.25,0,0),(.15,.25,0,0)),
    'orthogonal':((-.15,-.25,0,0),(.15,0,.25,0)),
    'oblique':((-.10,-.18,.15,0),(.13,.29,-.19,.13)),
    'nearNull':((-.19,-.20,0,0),(.19,.20,0,0)),
}
def common(q,A,B):
    if q>=min(A,B):return min(A,B)**2
    return q*q*(3*A*B-2*q*(A+B)+q*q)/(A*B-q*q)
def measure(F,G,H):
    if not 0<H<min(F,G):return np.nan
    A,B=np.sqrt(F),np.sqrt(G)
    q=brentq(lambda q:common(q,A,B)-H,0,min(A,B),xtol=1e-15)
    return np.sqrt((A-q)*(B-q)/q)
def read(n,clock,counts):
    t=(clock/n)**.25 if clock else np.nan
    past,future=(measure(*(u/n for u in row)) for row in counts)
    F,G,H=counts[0]
    old=np.nan
    if 0<2*H<F+G:
        old=brentq(lambda a:(1-a)**2*(1+2*a)/(1+a)**2-2*H/(F+G),0,1)
    return t,past,future,(past+future)/2,old
def target(X,Y):
    d=np.subtract(X,Y)
    return np.sqrt(sum(d[1:]**2)-d[0]**2)/2
def theory(X,Y):
    d=target(X,Y)
    C=[]; grad=[]; mean=[]
    for sign in (1,-1):
        A,B=[((1+sign*w[0])**2-sum(x*x for x in w[1:]))/4 for w in (X,Y)]
        b=A+B+d*d;q=2*A*B/(b+np.sqrt(b*b-4*A*B))
        H=common(q,A,B)
        assert abs(measure(A*A,B*B,H)-d)<1e-10
        den=(A*B-q*q)**2
        hq=2*q*(A-q)*(B-q)*(3*A*B-q*q)/den
        ha=2*q**3*(B-q)**2/den;hb=2*q**3*(A-q)**2/den
        z=(1-A*B/q**2)/hq
        g=np.array([(B/q-1-z*ha)/(2*A),(A/q-1-z*hb)/(2*B),z])/(2*d)
        mean.extend([A*A,B*B,H]);grad.extend(g/2)
        C.append([[A*A,H,H],[H,B*B,H],[H,H,H]])
    cov=np.zeros((6,6));cov[:3,:3]=C[0];cov[3:,3:]=C[1]
    cov-=np.outer(mean,mean)
    # Check derivatives by a central difference in the six observed proportions.
    for j in range(6):
        def test(h):
            m=np.array(mean);m[j]+=h
            return (measure(*m[:3])+measure(*m[3:]))/2
        assert abs((test(1e-8)-test(-1e-8))/2e-8-grad[j])<1e-5
    return d,np.sqrt(grad@cov@grad)/d,min(mean[0]-mean[2],mean[1]-mean[2],mean[3]-mean[5],mean[4]-mean[5])
def generate(n,j):
    rng=np.random.default_rng(35400000+1000*n+j)
    r=rng.random(n)**.25
    t=(1-r)*rng.choice([-1,1],size=n)
    x=rng.standard_normal((n,3))
    x*= (r*rng.random(n)**(1/3)/np.sqrt(np.einsum('ij,ij->i',x,x)))[:,None]
    tags={}
    for w in {(0,0,0,0)}.union(*pairs.values()):
        y=x-w[1:]
        radius=np.sqrt(np.einsum('ij,ij->i',y,y))
        tags[w]=(w[0]-t>radius,t-w[0]>radius)
    return tags[(0,0,0,0)][1].sum(),tags
def wilson(k):
    p=k/R;f=1.96**2/R
    c=(p+f/2)/(1+f);d=1.96*np.sqrt((p*(1-p)+f/4)/R)/(1+f)
    return c-d,c+d
def rms(x):
    return np.sqrt(np.nanmean(x*x)) if any(np.isfinite(x)) else np.nan
def run():
    c=max(k for k in range(R) if binom.cdf(k,R,.9)<=.025)
    print('rejectBelowOrEqual size powerAt75',c,'%.6f %.6f'%(binom.cdf(c,R,.9),binom.cdf(c,R,.75)))
    print('case target deltaRelativeCoefficient smallestExclusiveFraction')
    stats={'time':(.5,np.sqrt(15)/4,1/16),**{k:theory(*v) for k,v in pairs.items()}}
    for k,row in stats.items():print(k,*('%.9g'%v for v in row))
    print('n case missing pass15 lower upper RMS deltaRMS pastRMS futureRMS disagreementRMS oldRMS oldMissing')
    scores={k:[] for k in stats}
    with open('order.csv','w',newline='') as handle:
        w=csv.writer(handle,lineterminator='\n')
        w.writerow('n trial case centerFuture pX pY pBoth fX fY fBoth time past future length old'.split())
        for n in sizes:
            data={k:[] for k in pairs}
            for j in range(R):
                clock,tags=generate(n,j)
                for k,(X,Y) in pairs.items():
                    counts=[(a.sum(),b.sum(),(a&b).sum()) for a,b in zip(tags[X],tags[Y])]
                    result=read(n,clock,counts)
                    data[k].append(result)
                    w.writerow([n,j,k,clock,*counts[0],*counts[1]]+['%.9g'%x for x in result])
            for k,(d,s,_) in stats.items():
                t,a,b,x,old=np.array(data['reference' if k=='time' else k]).T/d-1
                if k=='time':x=t
                ok=sum(abs(x)<=.15)
                r=rms(x)
                scores[k].append((r,np.isnan(x).mean()))
                print(n,k,sum(np.isnan(x)),ok,*('%.6f'%u for u in (*wilson(ok),r,s/np.sqrt(n))),end=' ')
                if k=='time':print('- - - - -')
                else:print(*('%.6f'%u for u in (rms(a),rms(b),rms(a-b),rms(old))),sum(np.isnan(old)))
    print('case slopeLast3 passSlopeAndMissing')
    for k,v in scores.items():
        p=np.log(v[-1][0]/v[1][0])/np.log(16)
        print(k,'%.6f'%p,bool(-.65<=p<=-.35 and max(q[1] for q in v[1:])<.05))
if __name__=='__main__':run()
