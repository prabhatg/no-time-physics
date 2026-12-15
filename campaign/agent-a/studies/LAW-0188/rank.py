from shared import *
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching
def levels(R):
 z=np.zeros(len(R),int)
 for i in range(len(z)):z[i]=1+z[R[:,i]].max(initial=0)
 return z
def wide(R):
 m=maximum_bipartite_matching(csr_matrix(R),perm_type='row')
 right=np.zeros(len(R),bool)
 left=np.ones(len(R),bool);left[m[m>=0]]=False
 while True:
    more=np.any(R[left],0)&~right
    if not more.any():break
    right |= more
    assert min(m[more])>=0
    left[m[more]]=True
 a=left&~right
 assert not R[a][:,a].any() and a.sum()==(m<0).sum()
 return a
def neighbors(R,a):
 down=R[:,a].any(1)
 up=R[a].any(0)
 return (down & ~R[:,down].any(1)) | (up & ~R[up].any(0))
def peel(X,show=False):
 mask=X.any(1)
 degree=X.sum(0)
 weights=X.sum(1)
 I=[];J=[]
 while mask.any():
    one=np.flatnonzero(degree==1)
    if len(one):
        j=one[0]
        i=np.flatnonzero(mask&X[:,j])[0]
        I.append(i);J.append(j)
    else:i=np.argmax(weights*mask)
    degree-=X[i]
    mask[i]=False
 t=X[I][:,J]
 assert np.diag(t).all() and not np.tril(t,-1).any()
 return (I,J) if show else len(I)
def bounds(R,L,U):
 h=levels(R)
 adjacent=robust=numeric=0
 for t in range(1,h.max()):
    x=L[h==t][:,h==t+1]
    adjacent=max(adjacent,peel(x))
 a0=wide(R)
 for a in [a0,wide(R[::-1,::-1])[::-1],h==np.argmax(np.bincount(h))]:
    b=neighbors(R,a)
    assert not (R[a][:,a]).any()
    m=np.ix_(a,b)
    x=(R|R.T)[m]
    assert np.array_equal(x,(L|L.T)[m])
    robust=max(robust,peel(x),peel(x.T))
    y=((L.astype(float)-L.T)*U)[m]
    numeric=max(numeric,np.linalg.matrix_rank(y,tol=1e-9))
 return a0.sum(),2*adjacent,2*max(robust,adjacent),2*numeric
if __name__=='__main__':
 from kernel import data
 for d in D:
    for n in Ns:
        cap=int(.5*n**(1-1/d))*2
        a=[]
        for r in reps:
            P,R,h,L,A,U,w,X=data(d,n,r)
            a.append(bounds(R,L,U))
        a=np.array(a)
        print('d n cap',d,n,cap,'width,adjacent,triangular,svd')
        print(a)
        print('exceeds',(a[:,1:]>cap).sum(0),'median',np.median(a,axis=0))
