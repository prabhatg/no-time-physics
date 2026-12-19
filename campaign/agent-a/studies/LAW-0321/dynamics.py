"""Exact finite probability evolution with a refreshed thermal collision bath."""
from ensemble import *
from scipy.special import rel_entr
def run(mid,c=0,j=0):
    E,S=collect(mid,c,j)
    P=softmax(prior+S[:,0]+S0[:,0])
    # Geometric effective potential and all 24 x 24 product states.
    U=(E[:,:,None]+E0[:,None,:]).reshape(len(W),-1)-prior[:,None]/2
    M=softmax(-2*U,axis=1)
    assert max(abs(softmax(logsumexp(-2*U,axis=1))-P))<1e-10
    T=np.zeros((len(P),len(P)))
    # Pair each g with g+one event along axis d. Matching (d, parity of lower count) drawn at 1/6.
    for idx,n in enumerate(counts):
        for axis,stride in enumerate([25,5,1]):
            if n[axis]>=7:continue
            k=idx+stride
            delta=U[k]-U[idx]
            f=expit(-2*delta); rev=expit(2*delta)
            assert np.max(abs(P[idx]*M[idx]*f-P[k]*M[k]*rev))<1e-11
            T[idx,k]=M[idx]@f/6;T[k,idx]=M[k]@rev/6
    np.fill_diagonal(T,1-T.sum(1))
    assert T.min()>=0 and max(abs(P@T-P))<1e-10
    assert max(abs(T.sum(1)-1))<1e-10
    paths=[]
    for rate in (1,.1):
        x=P0.copy();loss=rel_entr(x,P).sum()
        for step in range(1,121):
            x=(1-rate)*x+rate*x@T
            kl=rel_entr(x,P).sum()
            assert kl<=loss+1e-10;loss=kl
            if step in [1,12,120]:
                paths.extend([(x-P0)@counts[:,1],.5*abs(x-P).sum(),kl])
    stats=[]
    for w in W:
        if j: hs=[color(w,j),color(w,j,True)]
        else:hs=[chain(w),chain(w,[0,mid,0])+np.eye(6)*c*w[1]*mid**2]
        stats.append(switch(*hs))
    data=np.array(stats)
    # Postselected order calculation and mean-work surrogate
    workP=softmax(np.log(P0)+data[:,0]);meanP=softmax(np.log(P0)-2*data[:,1])
    assert max(abs(workP-P))<1e-10
    success=np.exp(2*min(data[:,3]))*(P0@np.exp(data[:,0]))
    assert 0<success<=1+1e-8
    print('setting',mid,c,j,'equilibrium',fmt((P-P0)@counts),'path',fmt(paths))
    print('work mean, variance factor, min, max, accept, mean_only_TV',fmt([P0@data[:,1],P0@data[:,2],min(data[:,3]),max(data[:,4]),success,.5*abs(meanP-P).sum()]))
    return P,S,T,data
def main():
    rows=[];paths={}
    for mid,c,j in [(-1,0,0),(1,0,0),(-1,-1,0),(1,-1,0),(1,1,0),(0,0,.5),(0,0,1)]:
        P,S,T,d=run(mid,c,j)
        paths[mid,c,j]=P
        for i,n in enumerate(counts):
            rows.append([mid,c,j,*n,P0[i],P[i],*d[i],*S[i],*T[i,T[i]>0],*([0]*(7-sum(T[i]>0)))])
    for c in (0,-1):
        dp=(paths[-1,c,0]+paths[1,c,0])/2-P0
        print('source even',c,fmt(dp@counts))
    save('dynamics.dat',rows)
    # Explicit one-shot swap acting in the span of input and separately tagged output channels.
    H=chain(W[ref]);G=chain(W[ref],(0,1,0));e,x=np.linalg.eigh(H);f,y=np.linalg.eigh(G)
    d=len(e);U=np.eye(d+d*d);energy=list(128+e);L=[]
    for i in range(d):
        p=np.eye(len(U))[i]
        t=np.zeros(len(U));t[d+i*d:d+(i+1)*d]=(y.T@x)[:,i]
        # orthogonal i labels cost degenerate battery memory
        energy.extend(f+128+e[i]-f)
        U-=np.outer(p-t,p-t)
        L.append(t)
    assert np.linalg.norm(U@U-np.eye(len(U)))<1e-11 and np.linalg.norm(U*energy-np.array(energy)[:,None]*U)<1e-10
    assert np.linalg.norm(U[:,:d]-np.array(L).T)<1e-11
    print('reference energy shell swap 42 states passed')
if __name__=='__main__':main()
