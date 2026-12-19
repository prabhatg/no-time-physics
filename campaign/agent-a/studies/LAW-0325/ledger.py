from feedback import *
def run():
    _,_,_,A,Q,dist=patch()
    X=host();n=X[:,0];g=np.random.default_rng(325289)
    count=np.arange(3,8)
    base=n*np.log(5)-2*gammaln(n+1)-.05*X[:,1]
    p=np.bincount(n.astype(int)-3,weights=softmax(base))
    r=np.arange(5)
    def prob(l):
        return softmax(np.log(p)[None,:]-2*l*np.outer(r,np.sqrt(count/5)),axis=1)
    arm=g.integers(2,size=8192)
    record=g.choice(5,size=len(arm),p=dist)*arm
    u=g.random(len(arm))
    for title,d,s in [('frozen',0,0),('colocated',0,0),('separate',1,-1),('largeHole',-1,1),('compensated',0,0),('dark',1,-1)]:
        P=prob(d);R=prob(s);new=dist@P
        sample=3+(u[:,None]>np.cumsum(P[record],axis=1)).sum(1)
        change=sample[arm==1].mean()-sample[arm==0].mean()
        err=np.hypot(sem(sample[arm==0]),sem(sample[arm==1]))
        print(title,'D S total exact counts delta, trial SE',fmt((new-p)@count,(dist@R-p)@count,(new+dist@R-2*p)@count,change,err))
        assert abs(change-(new-p)@count)<5*err
    # Pure selection on a frozen patch: one independent p=.2 trial per available event
    y=1-.8**count
    print('fixed unconditioned vs at least one',fmt(p@count,(p*y)@count/(p@y)))
    for m in [64,256,1024]:
        H=np.r_[0,np.cumsum(1/np.arange(1,m+1))]
        print('n coin expectation and exponential .5,.9',m,fmt((m+H[-1])/2,*[(H[-1]-H[:-1])@q**np.arange(m) for q in (.5,.9)]))
run()
