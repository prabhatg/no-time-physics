"""Enumerate signed readings and distributions. All lengths use the same D=4."""
from lead import *
V=cos(pi/5)
def markov(x,r):return np.prod(1+r*x[:,1:]*x[:,:-1],axis=1)/len(x)
def kl(p,q):
    sel=p>0
    return p[sel]@np.log(p[sel]/q[sel])
def marginalError(x,p,q):
    # Summing out just one bit checks each (n-1)-site table.
    return max(np.max(abs((p-q).reshape(-1,2,2**i).sum(axis=1))) for i in range(x.shape[1]))
def sensor(x,p,a,polarity=1,radius=2.):
    # Sum the two actions. Units ℓ=1, field constants divided out, q/M equal.
    out=np.zeros(5)
    for b in [-1,1]:
        w=p@(1+a*b*V*x.prod(axis=1))/2
        L1=polarity*b;L2=-L1
        check(L1+L2)
        gravity=L1+L2/radius**3
        magnetic=sum((L/r**2)/r for L,r in [(L1,1.),(L2,radius)])
        out+=w*np.array([1,L1,L1-polarity,gravity,magnetic])
    check(out[0],1)
    return out[1:]
def run():
    rows=[]
    for n in [2,3,4,5,6,8]:
        x=np.array(list(product([-1,1],repeat=n)))
        z=x.prod(axis=1);unif=markov(x,0.)
        def record(name,p,q,prediction):
            check(p.sum(),1);check(p@x)
            assert min(p)>-1e-14
            moment=p@z;C=V*moment
            err=marginalError(x,p,q)
            check(err)
            rel=kl(p,q)
            binary=kl(np.array([1+moment,1-moment]).clip(0)/2,
                      np.array([1+q@z,1-q@z])/2)
            assert binary<=rel+1e-12 and abs(moment-q@z)**2<=2*rel+1e-12
            if np.allclose(q,unif):check(rel,binary)
            for a in [-1,1]:
                for polarity in [-1,1]:
                    L,d,g,b=sensor(x,p,a,polarity)
                    mean=a*polarity*C
                    check([L,d,g,b],[mean,mean-polarity,mean*7/8,mean*7/8])
                    check(sensor(x,p,a,polarity,1)[2:])
            rows.append(dict(n=n,law=name,pair=x[:,0]@(p*x[:,1]),expectedC=prediction,
                actualC=C,agreement=(1+C)/2,LgivenPlus=C,deltaLgivenPlus=C-1,
                axialGivenPlus=7*C/8,properError=err,KL=rel,binaryBound=binary))
        pairs=np.array(list(product([-1,1],repeat=2)))
        for r in [0.,.6,-.6]:
            c2=sensor(pairs,markov(pairs,r),1)[0];rfit=c2/V;check(rfit,r)
            p=markov(x,r)
            pred=V*rfit**(n//2) if n%2==0 else 0.
            record('chain'+str(r),p,p,pred);check(rows[-1]['actualC'],pred)
            if n==4 and r==.6:
                for s in [-1,1]:
                    q=p+s*.064*z/len(z)
                    record('chainShift'+str(s),q,p,pred)
                    check(rows[-1]['actualC'],V*(r*r+s*.064))
        if n>2:
            for a in [-1.,-.6,.6,1.]:
                record('parity'+str(a),(1+a*z)/len(z),unif,0.)
                check(rows[-1]['actualC'],V*a)
        # Additional test of finite-length repair. Equate every shorter stream
        # via marginals of length six, then predict the sixth parity.
        if n==6:check(marginalError(x,(1+z)/64,(1-z)/64))
    write('calibration',rows)
    for r in rows:
        if r['n']==4:print(r['law'],r['agreement'],r['axialGivenPlus'],r['KL'])
if __name__=='__main__':run()
