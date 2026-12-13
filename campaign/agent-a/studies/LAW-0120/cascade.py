"""Exploratory irreversible alternative. Integrate the transient stage populations exactly."""
from collections import defaultdict
from stations import *
def outcomes(split,record=True):
    # Sparse pure branches labeled by emitted reservoir, including a possible path tag.
    # State labels (ladder A, signal A, ladder B, signal B, A, copy, ready, B, actuator, tag).
    psi=defaultdict(complex)
    for n,c in enumerate(state(4)):
        for x in [0,1]:
            psi[n,x,3-n,1-x,0,0,0,0,0,0]=c/sqrt(2)
    for j in range(4):
        result=defaultdict(complex)
        for (a,x,b,y,r,l,f,s,t,k),amp in psi.items():
            assert a+x+b+y==4
            if j==0:
                z=min(3,a+x)
                for i in [1,-1]:
                    result[z,a+x-z,b,y,i,l,f,s,t,x if split else 0]+=amp*i**x/sqrt(2)
            if j==1:
                result[a,x,b,y,r,r,1,s,t,(k,r) if record else k]+=amp
            if j==2:
                assert f==1 and l==r and l!=0 and s==0
                z=min(3,b+y)
                for i in [1,-1]:result[a,x,z,b+y-z,r,l,f,i,t,k]+=amp*i**y/sqrt(2)
            if j==3:
                assert r==l and f==1
                result[a,x,b,y,r,l,f,s,s,k]+=amp
        check(sum(abs(z)**2 for z in result.values()),1)
        psi=result
    return sum(key[5]*key[8]*abs(value)**2 for key,value in psi.items())
def run():
    rows=[]
    for profile in [[1]*4,[.1,10,.25,3],[3,.25,10,.1],[1,2,0,1]]:
        for loss in [0.,.1]:
            rates=np.array(profile,float)
            Q=-np.diag(rates+loss)+np.diag(rates[:-1],-1)
            # The first zero-hazard stage is itself absorbing. Exclude it from Q.
            n=next((i for i,v in enumerate(rates+loss) if v==0),4)
            dwell=np.linalg.solve(-Q[:n,:n],np.eye(n)[:,0])
            counts=np.pad(dwell,(0,4-n))*rates
            prob=counts[-1]
            check(prob,np.prod([v/(v+loss) if v else 0 for v in rates]))
            heat=.25*sum(counts)
            stranded=counts[n-1] if n<4 else 0.
            check(prob+stranded+loss*dwell.sum(),1)
            if loss==0:check(heat,n*.25)
            for split in [False,True]:
                C=outcomes(split)
                check(C,outcomes(split,False))
                check(C,0 if split else cos(pi/5))
                rows.append(dict(rates=' '.join(map(str,profile)),loss=loss,pathTag=int(split),
                    committed=counts[1],complete=prob,stalled=stranded,programHeat=heat,
                    correct=prob*(1+C)/2,wrong=prob*(1-C)/2,conditionalC=C if prob else 'undefined'))
    write('cascade',rows)
    print('checked',len(rows),'bath and rate choices')
if __name__=='__main__':run()
