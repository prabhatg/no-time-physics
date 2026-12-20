"""SSEE on nested Minkowski diamonds, direct generalized eigenvalues."""
import numpy as np
from scipy.spatial.distance import cdist
from scipy.linalg import eigvals
from scipy.stats import t
from flint import arb,ctx
import csv
ctx.prec=160
cuts=(.5,1.)
radii=(.5,.6,.7)
def raw(n,j):
    a,b,c,d,e=np.random.default_rng(351000+100*n+j).random((5,n))
    h=a**.25
    time=(1-h)*np.sign(b-.5)
    radius=h*c**(1/3)
    z=2*d-1
    l=np.sqrt(1-z*z)
    xyz=radius[:,None]*np.array([l*np.cos(2*np.pi*e),l*np.sin(2*np.pi*e),z]).T
    C=time[:,None]-time>cdist(xyz,xyz)
    L=(C & ((C.astype(float)@C)==0)).astype(float)
    lam,U=np.linalg.eigh(1j*(L-L.T))
    for g in cuts:
        k=min(int(g*n**.75),sum(lam>1e-9))
        assert k>0 and lam[-k]-lam[-k-1]>1e-10
        V=U[:,-k:]*np.sqrt(lam[-k:])
        for r in radii:
            v=V[abs(time)+radius<r]
            W=v@v.conj().T
            w,u=np.linalg.eigh(W-W.conj())
            for hcut in cuts:
                m=min(int(hcut*len(w)**.75),sum(w>1e-9))
                assert m and w[-m]-w[-m-1]>1e-10
                ix=np.r_[0:m,len(w)-m:len(w)]
                a=u[:,ix].conj().T@v
                q=eigvals(a@a.conj().T,np.diag(w[ix]))
                assert max(abs(q.imag))<1e-7
                q=np.sort(q.real)
                assert max(abs(q+q[::-1]-1))<1e-7 and q[m]>=1-1e-7
                S=sum(x*np.log(abs(x)) for x in q if abs(x)>1e-12)
                yield (n,j,g,hcut,r,k,len(v),m,round(float(S),8))
def interval(x,n):
    a=[4*arb.pi()*arb(str(r))**2*(3*n/(2*arb.pi())).sqrt() for r in radii]
    a=[z-sum(a)/3 for z in a]
    return sum(z*4*arb(str(s),'5.01e-9') for z,s in zip(a,x))/sum(z*z for z in a)
def main():
    f=open('entropy.csv','w')
    out=csv.writer(f,lineterminator='\n')
    out.writerow('n trial global local radius globalPairs inside localPairs Sreal'.split())
    print('n global local eta4 95low 95high median min max ratioIfPositive')
    for n in (256,512,1024):
        rows=[row for j in range(12) for row in raw(n,j)]
        out.writerows(rows)
        for g in cuts:
            for h in cuts:
                data=np.array([row[-1] for row in rows if row[2:4]==(g,h)]).reshape(12,3)
                slopes=[interval(y,n) for y in data]
                m=sum(slopes)/12
                assert float(m.rad())<1e-7
                if n>=512:assert not m.overlaps(arb(1)/36)
                v=np.array([float(y.mid()) for y in slopes])
                a=v.mean();e=v.std(ddof=1)*t.ppf(.975,11)/np.sqrt(12)
                print(n,g,h,*('%.7f'%x for x in [a,a-e,a+e,np.median(v),min(v),max(v)]),
                      '%.6f'%(2*np.sqrt(a)) if a>0 else 'none')
    f.close()
if __name__=='__main__':main()
