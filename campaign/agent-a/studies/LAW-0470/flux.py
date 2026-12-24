"""Open and closed interface diagnostics. Band-limited transfer per physical time."""
from waves import *
from numpy.polynomial.legendre import leggauss
bands=[(1.2,1.8),(2.4,3.0)]
Q0=rho*rho*q0
def radius(kind):
    w,sol=initial(q0,kind)[2:]
    return brentq(lambda t:sol.sol(t)[0]-sol.sol(.001)[0]/sqrt(2),.01,25)/mu
def mode(kind,nu,h,p=0.,q=q0,L=None):
    S,Z,ne,w,e=scatter(kind,nu,h,L,p,q)
    ext=np.arange(len(Z))<ne
    P=abs(S)**2
    energies=mu*(nu+w*Z)
    n=1/np.expm1(energies/T)
    result=np.zeros(7)
    for i in range(ne):
        for j in range(i+1,len(Z)):
            # net charge given to exterior, heat into interior
            dq=Z[j]-Z[i]
            diff=P[j,i]*(n[i]-n[j])
            assert dq*diff>=-1e-10
            result[0]+=dq*diff
            if j>=ne:
                result[1]+=mu*nu*diff
                result[2]+=P[j,i]*(mu*nu/T)**2*n[j]*(1+n[j])
                result[3]+=dq*diff
            result[4]+=P[j,i]*dq**2*(n[i]+n[j])
    # Independent traces, Bose covariance, chemical balance null
    r=S.conj().T@np.diag(Z)@S-np.diag(Z)
    assert abs(r.diagonal()@n-result[0])<1e-7
    assert abs(r.trace())<1.e-7
    jE=(energies*ext)@(n-P@n)
    assert abs(jE-result[1]+mu*w*result[0])<1.e-7
    result[5]=np.sum(abs(r)**2*n[:,None]*(1+n[None,:]))
    result[6]=result[1]-mu*w*result[0]
    return result
def integrate(kind,band,N,h,P=0,ptop=.5,q=q0,L=None):
    a,b=band
    x,weights=leggauss(N)
    if kind=='wall':
        u,weights_p=leggauss(P)
        transverse=zip(np.sqrt(.5*(u+1))*ptop,weights_p*mu**2*ptop**2/(8*pi))
    else:transverse=[(0,1.)]
    ans=np.zeros(7)
    for p,weight in transverse:
        ans+=weight*sum(w*mode(kind,(a+b+(b-a)*s)/2,h,p,q,L) for s,w in zip(x,weights))*(b-a)*mu/(4*pi)
    return ans
if __name__=='__main__':
    out('H Q0',H,Q0)
    for k in ('wall','B','A'):
        for i,(h,N) in enumerate([(.16,48),(.10,96),(.0625,192),(.05,320)]):
            if k=='wall':
                if i==3:break
                N=[12,24,36][i]
            vals=[]
            for band in bands:
                val=integrate(k,band,N,h,[4,8,12][i] if k=='wall' else 0)
                out(k,band[0],h,N,'Jq heat conductance JqTrans classicalVar boseVar E_in',*val)
                vals.append(val)
            total=sum(vals)
            if i==2:
                old=total
                if k=='wall':
                    R=radius('B')
                    area=4*pi*R**2
                    C=3*2*pi**2/15*(4*pi/3)*R**3*T**3
                    tau=C/(total[2]*area)
                    out('wall R C total Jq Htau_heat Htau_1pct tau_heat/tau_1pct',R,C,area*total[0],H*tau,H*.01*Q0/(area*total[0]),tau*area*total[0]/(.01*Q0))
            if i==3:
                assert abs(old[0]/total[0]-1)<.05
                out(k,'band total Jq Htau_1pct Jq/(H Q) seconds_1pct',total[0],H*.01*Q0/total[0],total[0]/(H*Q0),6.582119569e-25*.01*Q0/total[0])
    for q in (12326,12432):
        out('B ends',q,*[integrate('B',b,96,.08,q=q)[0] for b in bands])
