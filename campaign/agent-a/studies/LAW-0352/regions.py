"""One global covariance. No regional eigenmode cuts."""
import numpy as np
from scipy.linalg import eigvals
from scipy.spatial.distance import cdist
from scipy.stats import t
import csv
def host(n,j):
    rng=np.random.default_rng(352000+100*n+j)
    a,b,c,d,e=rng.random((5,n))
    h=a**.25;t=(1-h)*np.sign(b-.5)
    r=h*c**(1/3);z=2*d-1
    s=r*np.sqrt(1-z*z)
    xyz=np.stack([r*z,s*np.sin(2*np.pi*e),s*np.cos(2*np.pi*e)],1)
    idx=np.argsort(abs(t)+r)
    C=(t[:,None]-t>cdist(xyz,xyz))[idx][:,idx]
    L=(C & ((C.astype(float)@C)==0)).astype(float)
    l,U=np.linalg.eigh(1j*(L-L.T))
    for cut in (.5,1.):
        k=min(int(cut*n**.75),sum(l>1e-9))
        assert l[-k]-l[-k-1]>1e-9
        X=U[:,-k:]*np.sqrt(l[-k:])
        W=X@X.conj().T;D=W-W.conj()
        for r0 in [.5,.6,.7]:
            count=int(sum(abs(t)+r<r0))
            for paired in [0,1]:
                m=count-(count%2)*paired
                A=W[:m,:m];B=D[:m,:m]
                spec,V=np.linalg.eigh(B)
                null=abs(spec)<1e-9
                defect=np.linalg.norm(A@V[:,null])/np.linalg.norm(A)
                val='center'
                if defect<1e-8:
                    v=V[:,~null]
                    a=eigvals(v.conj().T@A@v,np.diag(spec[~null]))
                    q=np.sort(a.real)
                    if max(abs(a.imag))>1e-5 or max(abs(q+q[::-1]-1))>1e-5 or min(q[len(q)//2:])<1-1e-5:
                        val='unstable'
                    else:
                        q=q[abs(q)>1e-10]
                        val='%.8f'%(q@np.log(abs(q)))
                yield [n,j,cut,paired,r0,m,k,int(sum(null)),'%.6g'%defect,val]
def main():
    print('n cut pair center unstable fullHosts meanSlope low95 high95')
    with open('regions.csv','w') as f:
        o=csv.writer(f,lineterminator='\n')
        o.writerow('n trial global paired radius m K nullity defect Sreal'.split())
        for n in (256,512,1024):
            rows=[row for j in range(12) for row in host(n,j)]
            o.writerows(rows)
            for c in (.5,1.):
                for p in (0,1):
                    a=[q[-1] for q in rows if q[2:4]==[c,p]]
                    area=4*np.pi*np.array([.5,.6,.7])**2*np.sqrt(n/(2*np.pi/3))
                    slopes=[]
                    for v in np.reshape(a,(12,3)):
                        if not any(x in ('center','unstable') for x in v):slopes.append(4*np.polyfit(area,v.astype(float),1)[0])
                    k=len(slopes);s='NA'
                    if k>=2:
                        m=np.mean(slopes);err=t.ppf(.975,k-1)*np.std(slopes,ddof=1)/np.sqrt(k)
                        s='%.6f %.6f %.6f'%(m,m-err,m+err)
                    print(n,c,p,a.count('center'),a.count('unstable'),k,s,flush=True)
if __name__=='__main__':main()

def paired_check():
    a=np.genfromtxt('regions.csv',skip_header=1,delimiter=',')
    for n in [256,512,1024]:
        r=a[(a[:,0]==n)&(a[:,3]==1),9].reshape(12,2,3)
        r=r[np.isfinite(r).all(axis=(1,2))]
        A=4*np.pi*np.array([.5,.6,.7])**2*np.sqrt(n/(2*np.pi/3))
        v=4*r@(A-A.mean())/sum((A-A.mean())**2)
        print('matched',n,len(r),'%.6f %.6f'%(v[:,0].mean(),v[:,1].mean()),'switches',sum((v[:,0]<0)&(v[:,1]>0)))
if __name__=='__main__':paired_check()
