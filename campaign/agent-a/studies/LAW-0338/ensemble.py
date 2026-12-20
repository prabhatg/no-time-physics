"""Smeared BD exchange diagnostic. Run from the study directory."""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):os.environ[key]='1'
import subprocess,tempfile
from concurrent.futures import ThreadPoolExecutor
from collections import defaultdict
from itertools import permutations
from math import log,factorial,comb
import numpy as np
from flint import fmpz_mat
from scipy.stats import t

def exact(p,damp=False):
    n=len(p)
    assert sorted(p)==list(range(n))
    y=np.array(p)
    A=np.triu(y[:,None]<y[None,:]).astype(int)
    B=A@A
    D=max(4,2+int(B.max()))
    M=[[0]*n for _ in p]
    for i in range(n):M[i][i]=-(9<<(D-4))
    act=2*n
    h=np.ones(n,int)
    for i,j in zip(*np.nonzero(A)):
        k=int(B[i,j]);f=1-2*k+comb(k,2)
        act-=2*f/2**k
        M[i][j]=M[j][i]=f<<(D-k-2)
        h[j]=max(h[j],h[i]+1)
    A0=fmpz_mat(M)
    if damp:
        gram=A0*A0
        for j in range(n):gram[j,j]+=1<<(2*D-2)
        det=int(gram.det())
    else:det=int(A0.det())
    assert det
    vals=np.linalg.eigvalsh(np.array(M,float)/float(2**D))
    return [act,log(abs(det))/(1+damp)-n*D*log(2),A.sum(),(A*(B==0)).sum(),h.max()],min(abs(vals))

def volume_test():
    V={n:np.array([exact(p)[0] for p in permutations(range(n))]) for n in (5,6)}
    for s in [0,2]:
        ratios=[]
        for cost in [0,1]:
            x,y=[np.exp(-.12*v[:,0]-.5*s*v[:,1]-cost*n) for n,v in V.items()]
            ratio=y.mean()/x.mean()
            a=y[None,:]/x[:,None]
            f=np.mean(x[:,None]*np.minimum(1,a));b=np.mean(y[None,:]*np.minimum(1,1/a))
            assert abs(f/b-1)<1e-11
            ratios.append(ratio)
            print('volume S lambda odds forwardAccept reverseAccept',s,cost,fmt([ratio,f/x.mean(),b/y.mean()]))
        assert abs(ratios[1]/ratios[0]-np.exp(-1))<1e-12

def tau(x):
    if np.ptp(x)==0:return float('inf')
    u=x-x.mean()
    c=np.correlate(u,u,'full')[len(x)-1:]
    t=1.
    for k in range(1,200,2):
        r=(c[k]+c[k+1])/c[0]
        if r<=0:break
        t+=2*r
    return t
def rhat(x):
    y=x.reshape(6,-1)
    w=y.var(axis=1,ddof=1).mean()
    return np.sqrt(1-1/y.shape[1]+y.mean(axis=1).var(ddof=1)/w) if w>0 else np.inf
def fmt(x):return ' '.join('%.8g'%v for v in np.atleast_1d(x))
def parse(txt,n,run,raw,mode):
    damp=int(mode>0);steps=2000 if mode==2 else 1500
    D=defaultdict(list);P={};U=[];accept=[]
    for line in txt.splitlines():
        tag,*r=line.split()
        if tag=='M':print('n id firstUnderQuarter firstRefresh',n,*r)
        if tag=='D':D[int(r[0])].append(list(map(float,r[1:])))
        if tag=='U':U.append(list(map(float,r)))
        if tag=='A':accept.append([float(r[0]),int(r[1])/(steps*3),int(r[2])/(steps/2)])
        if tag=='T':trips=int(r[2])
        if tag=='P':P[int(r[0])]=list(map(int,r[3:]))
    print('n run trips',n,run,trips)
    print('local',fmt(np.array(accept)[:,1]))
    print('swap',fmt(np.array(accept)[:-1,2]))
    print('uniform time space conditional',fmt(np.sqrt(np.mean(U,0))))
    for s,rows in D.items():
        a=np.array(rows)
        assert a.shape==(steps,9)
        exact_vals,near=exact(P[s],damp);err=abs(a[-1,:5]-exact_vals)
        assert max(err)<1e-5
        print('S',s,'logDetMinMax finalMinAbsEig finalErrorBelow1e-5',fmt([min(a[:,1]),max(a[:,1]),near]))
        print('P',n,run,s,*P[s],file=raw)
        blocks=np.c_[a,a[:,3]**2].reshape(steps//50,50,-1).mean(axis=1)
        for i,row in enumerate(blocks):print('B',n,run,s,i,fmt(row),file=raw)
    return D,trips

def report(n,chains):
    trip=all(t>=2 for _,t in chains)
    ref=None;refpass=False
    for s in [0,1,2,4,8]:
        A=np.array([d[s] for d,t in chains])
        tauv=np.array([[tau(v) for v in z.T] for z in A[:,:,:5]])
        Rh=np.array([rhat(z) for z in A.transpose(2,0,1)[:5]])
        E=A.shape[1]/tauv
        x=A.mean(axis=1);r=n*(n-1)/2
        if s==0:ref=x.copy()
        C=np.column_stack([x[:,2]/r,x[:,3]/r,x[:,4],A[:,:,3].var(axis=1)/n**2,x[:,3]/ref[:,3],x[:,4]/ref[:,4],x[:,1]])
        y=C.mean(axis=0);z=C.std(axis=0,ddof=1)*t.ppf(.975,2)/np.sqrt(3)
        rank=np.sqrt(x[:,5:9].mean(axis=0))
        ok=trip and E.min()>=40 and Rh.max()<1.1
        if not s:refpass=ok
        status='unresolved'
        if ok and refpass:
            gap=abs(y[[0,4,5]]-[.5,1,1])-[.05,.2,.2]
            if np.all(gap+z[[0,4,5]]<0):status='inside'
            if np.any(gap-z[[0,4,5]]>0):status='outside'
        print('n S shape',n,s,status)
        print('R link height chi linkRatio heightRatio logdet',fmt(y))
        print('95half',fmt(z))
        print('maxTau',fmt(tauv.max(axis=0)),'minESS',fmt(E.min(axis=0)),'Rhat',fmt(Rh))
        print('rank t x conditional t x',fmt(rank),'inside10%',abs(rank[:2]/rank[2:]-1).max()<.1)
if __name__=='__main__':
    volume_test()
    with tempfile.TemporaryDirectory() as tmp,open('ensemble.dat','w') as f:
        exe=tmp+'/sample'
        subprocess.run(['g++','-O3','-std=c++17','-mpopcnt','-ffp-contract=off','ensemble.cpp','-o',exe],check=True)
        cases=[(d,n,r) for d in (0,1,2) for n in (50,80) for r in range(3)]
        with ThreadPoolExecutor(max_workers=3) as pool:
            jobs={(d,n,r):pool.submit(subprocess.check_output,[exe,str(n),str(r),str(d)],text=True) for d,n,r in cases}
            for d in (0,1,2):
                print('damping',.5*d if d<2 else '0.5 enhanced')
                print('damping',.5*d if d<2 else '0.5 enhanced',file=f)
                for n in (50,80):
                    report(n,[parse(jobs[d,n,r].result(),n,r,f,d) for r in range(3)])
        for n in (50,80):
            stress=subprocess.check_output([exe,str(n),'2','3'],text=True)
            print('full bilayer stress n',n,'id firstUnderQuarter firstRefresh. 0 = censored')
            print(stress,end='')
