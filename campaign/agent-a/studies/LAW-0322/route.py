"""All gates use independent rethermalized probes on a presampled active host."""
from mobile import *
from scipy.special import xlogy
def spectrum(w,active=True):
    G=heavy(w,2,1) if active else np.kron(np.eye(4),chain(w))
    pieces=[np.linalg.eigvalsh(h) for h in (G,color(w,.5),color(w,1))]
    E=np.sort(np.array(list(map(sum,product(*pieces)))))
    return E,pieces
def entropy(x):return -xlogy(x,x)-xlogy(1-x,1-x)
def K(e,t):
    return abs(softmax(-2*e)@np.exp(1j*e*t))**2
def probabilities(g,w):
    e,parts=spectrum(w)
    b=spectrum(w,False)[0]
    r=softmax(-2*e);t=12/sum(g)
    D=e[:,None]-e;S=e[:,None]+e;P=np.outer(r,r)
    k=K(e,t);k2=K(e,2*t)
    flip=(1-k)/2
    # A separate calculation enumerates every pair of labels.
    a=np.exp(1j*D*t)
    checks=[(P*((a.real-k))).sum(),(P*abs(1-a)**2).sum()/4-flip,
            abs((P*np.exp(1j*S*t)).sum())-k,(P*a.real**2).sum()-(1+k2)/2,
            (P*(a*a.conj()).real).sum()-1]
    assert max(abs(np.array(checks)))<1e-10
    # Pulse duration is scaled down to check calorimetric curvature.
    var=r@(e-r@e)**2;dt=t*1e-4
    curv=2*(P*np.sin(.5*D*dt)**2).sum()/dt**2
    assert abs(curv-var)<2e-8
    assert 0<=flip<=t*t*var/2+1e-12 and k2+1e-10>=max(0,2*k-1)**2
    y,u,v=[K(part,t) for part in parts]
    assert abs(k-y*u*v)<1e-10
    for j,q in [(.5,u),(1,v)]:
        G=color(w,j);gap=np.hypot(G[0,0]-G[1,1],.2)
        assert abs(q-(1-(np.sin(t*gap/2)/np.cosh(gap))**2))<1e-10
    unequal=abs(D)>1e-10
    alias=D+2*np.pi/t*np.sign(D)*unequal
    for l in (1,2,3):
        assert abs((P*np.cos(l*alias*t)).sum()-K(e,l*t))<1e-10
    half=(1-K(e,t/2))/2
    aliasHalf=(P*np.sin(.25*t*alias)**2).sum()
    assert abs(half+aliasHalf-P[unequal].sum())<1e-10
    def loss(p):
        z=D/sum(g)
        # common random observation time for each route comparison
        left=(p*np.exp(1j*z)/(1-(1-p)*np.exp(1j*z)))**12
        right=(p/(p-1j*z))**12
        return [(1-(P*a.real).sum())/2 for a in (left,right)]
    assert abs(loss(1)[0]-flip)<1e-10
    # Parity and endpoint Gauss checks for every heavy sector.
    l=links(4)[5]
    for i,j in labels:
        q=np.eye(4)[i]-np.eye(4)[j]
        L=l+np.cumsum(q)[:-1]
        assert np.array_equal(np.diff(L,axis=1,prepend=0,append=0),links(4)[1]+q)
    return [flip,(1-K(b,t))/2,(1-k2)/2,(1-k2)/4,(1-k*k)/2,
            2*K(e,t/4)-K(e,t/2),half,aliasHalf,var,4*var,entropy(flip),e[0]/sum(g),
            e[1]-e[0],(e[2]-e[0])/(e[1]-e[0]),(1-y)/2,(1-u)/2,(1-v)/2,
            *loss(1),*loss(.5),flip*(g[1]/60)**4/2,
            flip*4/20**2,logsumexp(-2*e)-logsumexp(-2*b),e[0],r@(e-e[0])]
def main():
    A=np.array([probabilities(g,w) for g,w in zip(counts,W)])
    p=softmax(np.log(P0)+A[:,23])
    save('host.dat',np.c_[counts,p,A])
    keys='mobile neutral twice interrupted refresh passive half alias variance heat entropy E0perCount gap ratio abelian fundamental adjoint event poisson eventHalf poissonHalf deltaKG lostPairs logZ E0 excited'.split()
    assert len(keys)==A.shape[1]
    for name,x in zip(keys,A.T):
        print(name,'mean sd ref min max',fmt([*describe(x,p),x[ref],min(x),max(x)]))
    print('mobile exceeds neutral, passive >1',sum(A[:,0]>A[:,1]),sum(A[:,5]>1))
    # Common uniforms for matched Bernoulli comparisons, independent across hosts.
    rng=np.random.default_rng(322683)
    sims=[]
    for g,w in zip(counts,W):
        e=spectrum(w)[0];r=softmax(-2*e)
        i,j=rng.choice(len(r),size=(2,5000),p=r);z=(e[i]-e[j])/sum(g)
        t=rng.random(len(i))
        m=t<np.sin(z*6)**2
        h=rng.gamma(12,size=len(i))
        exp=t<np.sin(z*h/2)**2
        lost=12+rng.negative_binomial(12,.5,size=len(i))
        e1=t<np.sin(z*lost/2)**2
        e2=t<np.sin(z*rng.gamma(lost)/2)**2
        sims.append(np.array([m,exp,1.*m-exp,e1,e2,1.*e1-e2]))
    Z=np.array(sims)
    for i,z in enumerate(Z.transpose(1,0,2)):
        print('trial',i,fmt([p@z.mean(1),np.linalg.norm(p*z.std(1,ddof=1))/np.sqrt(5000)]))
    for x in (1,.4,.5):
        c=softmax(prior+S0[:,0]+A[:,23]+logsumexp(-2*E0/x,axis=1))
        print('hidden T ratio, flip, transmission, rho ratio',fmt([x,c@A[:,0],c@A[:,21],(1 if x==1 else 80*x**3)]))
    print('response offsets',fmt([p@((A[:,0]-A[:,1])*(counts[:,1]/60)**4/2),
            p@(A[:,2]*(counts[:,1]/60)**4/2),p@(A[:,3]*(counts[:,1]/60)**4/2)]))
if __name__=='__main__':main()
