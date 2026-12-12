"""Full spin-space verification. Trace out the refreshed register after SWAP."""
import numpy as np,scipy.linalg as la,json
from functools import reduce
def tensor(*parts):return reduce(np.kron,parts)
I=np.eye(2);X=I[::-1];Z=np.diag([1.,-1.])
thermal=np.diag([15.,1.])/16
def entropy(rho):
    p=la.eigvalsh(rho)
    assert p.min()>-1e-10
    return -sum(v*np.log(v) for v in p if v>1e-14)
def test(n,s,t):
    dim=2**n
    # Source, D, first partner. Only the source controls D in this preparation.
    state=tensor(np.ones((2,2))/2,thermal,thermal)
    gate=la.block_diag(np.eye(4),np.kron(X,I))
    P=np.eye(8)[[0,2,1,3,4,6,5,7]]
    after=P@gate@state@gate.T@P.T
    first=np.trace(after.reshape(2,2,2,2,2,2),axis1=1,axis2=4).reshape(4,4)
    assert np.allclose(np.trace(after.reshape(2,2,2,2,2,2),axis1=0,axis2=3).reshape(4,4),np.kron(thermal,I/2))
    rho=tensor(first,*([thermal]*(n-1)))
    # Independent toggle leaves the source in +X and the first partner maximally mixed.
    rival=tensor(np.ones((2,2))/2,I/2,*([thermal]*(n-1)))
    K=np.zeros((dim,dim))
    for i in range(1,n):
        hop=np.zeros((4,4))
        hop[1,2]=s*np.sqrt(i*(n-i))
        K+=tensor(np.eye(2**(i-1)),hop-hop.T,np.eye(2**(n-i-1)))
    U=np.kron(I,la.expm(K*t))
    full=U@rho@U.T
    other=U@rival@U.T
    def block(r):
        h=r.reshape(2,dim,2,dim)
        return h[0,:,0,:]+h[1,:,1,:],h[0,:,1,:]+h[1,:,0,:]
    R,C=block(full)
    D,B=block(other)
    assert np.allclose(R,D) and abs(np.trace(C))<1e-9 and abs(np.trace(B)-1)<1e-9
    assert abs(entropy(R)-entropy(block(rho)[0]))<1e-8
    assert abs(entropy(full)-entropy(rho))<1e-8 and abs(entropy(other)-entropy(rival))<1e-8
    def mean(A,O):return float(np.einsum('ij,ji',A,O))
    raw=[];joint=[];heat=[]
    for j in range(n):
        at=lambda left,site:tensor(*([left]*j+[site]+[I]*(n-j-1)))
        h=at(I,(I-Z)/2)
        heat.append((mean(R,h)-1/16)/(7/16))
        raw.append(mean(C,at(I,X)))
        joint.append(mean(C,at(Z,X)))
        assert abs(mean(B,at(Z,X)))<1e-8 and abs(mean(B,at(I,X)))<1e-8
    assert abs(sum(heat)-1)<1e-8
    return heat,joint,raw
if __name__=='__main__':
    report=[]
    for n,s,t,h,a,local in json.load(open('transport-lock.json')):
        result=test(n,s,t)
        err=float(np.max(abs(np.array(result)-[h,a,local])))
        assert err<1e-8
        reverse=np.array(a)*(-1)**np.arange(n)
        report.append(dict(n=n,s=s,t=t,data=result,error=err,matched=np.dot(a,result[1]),wrong=np.dot(reverse,result[1])))
    print(json.dumps(report,separators=(',',':')))
