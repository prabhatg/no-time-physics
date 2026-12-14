from common import *
from scipy.special import betainc
from scipy.integrate import cumulative_simpson
from scipy.stats import binom
def steps(L):
    return np.arange(5,15)*8 if L==128 else np.arange(2,12)
def race():
    # Same coherent two-mode rotations and two diverting deadlines as LAW-0113.
    def attempt(a,b):
        d=sqrt(.72)*a+sqrt(.28)*b
        return sqrt(.28)*a-sqrt(.72)*b,d/sqrt(3),2*d*d/3
    a,b=1.,0.;t=[];late=[]
    for i in range(8):
        if i==6:
            late.append((a/sqrt(8),b/sqrt(8)))
            a*=sqrt(7/8);b*=sqrt(7/8)
        a,b,q=attempt(a,b)
        t.append(q)
    late.append((a,b))
    h=[]
    for i in range(2):
        hits=[attempt(*z) for z in late]
        h.append(sum(z[2] for z in hits))
        late=[z[:2] for z in hits]
    assert abs(sum(t+h)+sum(x*x+y*y for x,y in late)-1)<1e-12
    return np.array(t),np.array(h)
tags,behind=race()
def stock(L,t,rate):
    j=steps(L)
    u=sin(t*rate/2)**2
    tails=betainc(j,L-j+1,u[:,None])
    sign=tails[:,:8]@tags
    timeout=tails[:,6]*(1-sum(tags[:6]))/8+tails[:,7]*(1-sum(tags)-(1-sum(tags[:6]))/8)
    late=tails[:,8:]@behind
    assert min(timeout-late)>-1e-11
    return np.stack([sign,timeout,late,tails[:,7]],axis=1)
def current(L,rate):
    j=steps(L)[7]
    t=np.linspace(0,2*pi/rate,32769)
    phi=rate*t/2;u=sin(phi)**2
    # Adjacent wave amplitudes and a reversal of the flow at the turning point.
    J=rate*sqrt(j*(L-j+1))*sqrt(binom.pmf(j,L,u)*binom.pmf(j-1,L,u))*np.sign(cos(phi))
    P=betainc(j,L-j+1,u)
    integral=cumulative_simpson(J,x=t,initial=0)
    err=max(abs(integral-P))
    assert err<1e-6
    return t,J,P,integral,err
def evaluate(route,L,times,afterBoth=False):
    pair=0;w0=0;ledger=np.zeros((len(times),2,4))
    for row in data('inputs'):
        if row['route']!=route:continue
        r={k:float(v) for k,v in row.items() if k!='route'}
        w=r['weight'];w0+=w
        lag=0 if route=='base' else r['lag']
        A,B=[stock(L,np.maximum(times+(abs(lag) if afterBoth else 0)-d,0),delta[j]*128/L*r['N'+s]/h) for j,(d,s) in enumerate(zip([max(0,-lag),max(0,lag)],'AB'))]
        pair+=w*A[:,0]*B[:,0]
        ledger[:,0]+=w*A
        ledger[:,1]+=w/r['ack']*B
    return pair,ledger,w0
def main():
    f,w=table('memory','route steps window start end minPair maxPair bothArmed signA signB timeoutA timeoutB lateA lateB storedA storedB')
    g,d=table('retention','route steps time pair storedA storedB')
    a0,u=table('flux','steps time current population cumulative')
    for L in (128,1024):
        rate=delta[0]*128/L*.6906198102809709/h
        t,I,y,z,err=current(L,rate)
        print('flux error',L,err,'period',t[-1])
        for i in range(0,len(t),128):u(L,t[i],I[i],y[i],z[i])
        for route in ['base','asym','swap']:
            windows=[('nominal',2),('wide',3.5),('narrow',8),('phase',5)]
            for name,k in windows:
                time=np.linspace(k*leg,(k+1)*leg,97)
                P,stats,armed=evaluate(route,L,time)
                i=np.argmin(P)
                w(route,L,name,time[0],time[-1],P.min(),P.max(),armed,*stats[i].T.ravel())
                if route=='base':print('pair',L,name,P.min(),P.max())
            tt=np.arange(0,160.01,.25)
            P,V,_=evaluate(route,L,tt)
            for t0,x,v in zip(tt,P,V):d(route,L,t0,x,*v[:,3])
    f.close();g.close();a0.close()
    # Entropy of the fully traversed sign/time categories for unbiased signs.
    a1=np.r_[tags/2,tags/2,behind,1-tags.sum()-behind.sum()]
    print('bits conditional on active, aggregated timeout modes',-a1@np.log2(a1))
    print('spacing, half span, floor excluding memory',delta/8,64*delta,.006-.0001-64*delta)
if __name__=='__main__':main()
