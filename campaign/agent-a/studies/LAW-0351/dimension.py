"""Endpoint recursion and separately regenerated finite order counts."""
import numpy as np,csv
from scipy.special import hyp2f1,roots_legendre,gamma
from scipy.optimize import brentq
from scipy.spatial.distance import cdist
from math import comb
def P(d):return gamma(d+1)*gamma(d/2)/(2*gamma(1.5*d))
def U(z,d):return hyp2f1(1,d/2,1+d/2,z)
K=[.014589448742,.153369014729]
Z=[brentq(lambda z:z*z*U(z,4)-k*k*5.76,0,.8) for k in K]
def prob(d,z,n,N):
    y,w=roots_legendre(N);y=(1+y)/2
    x=y*y
    f=w*y*d/2*(1-x)**(d-1)*hyp2f1(d/2,1,d,1-x)
    assert abs(f.sum()-1)<1e-8
    a=x[:,None]*x
    u=U(z,d)
    weight=2*(f*x**(d/2)/(1-z*x)**d)[:,None]*f/(u*u*(1-z*a)**d)
    p=a**(d/2)*U(z*a,d)/u
    return np.array([weight.sum()]+[(weight*comb(n-2,k)*p**k*(1-p)**(n-2-k)).sum() for k in range(3)])
def draw(g,n,z):
    out=[];m=n
    while m:
        w=g.random((6,round(m*1.4/(1-z)**4)+12))
        r=.5*w[0]**.25
        t=np.where(w[1]<.5,r,1-r);d=r*np.cbrt(w[2])
        use=w[3]<((1-z)/(1-z*(t*t-d*d)))**4
        h=2*w[4]-1;phi=2*np.pi*w[5];l=d*np.sqrt(1-h*h)
        out.append(np.column_stack((t,d*h,l*np.cos(phi),l*np.sin(phi)))[use][:m])
        m-=len(out[-1])
    return np.concatenate(out)
def counts(x):
    C=(x[:,0,None]-x[:,0]>cdist(x[:,1:],x[:,1:]))
    a=(C.astype(float)@C)[C]
    return np.r_[len(a),np.bincount(a.astype(int),minlength=3)[:3]]
def profiles(n,N):
    a,b=[prob(4,z,n,N) for z in Z]
    ds=[brentq(lambda d:P(d)-q[0],3,4.6) for q in [a,b]]
    if N==96:print('effective flat d',*['%.8f'%d for d in ds])
    return np.array([a,b]+[prob(d,0,n,N) for d in ds+[3.76,3,4]])
def main():
    fmt=lambda v:' '.join('%.9f'%x for x in v)
    table=open('intervals.csv','w')
    o=csv.writer(table,lineterminator='\n')
    o.writerow('class n trial comparable empty one two'.split())
    law=np.loadtxt('legacy.csv',delimiter=',',dtype=int)
    for n in (64,256,1024):
        A=profiles(n,96)
        err=abs(A-profiles(n,64)).max()
        print(n,'refinement %.2g'%err)
        assert err<1e-6
        mix=(P(3.76)-P(4))/(P(3)-P(4))
        A=np.vstack([A,mix*A[5]+(1-mix)*A[6]])
        for label,q in zip(('A','B','flatA','flatB','flat376','flat3','flat4','mix376'),A):
            print(label,fmt(q))
        assert abs(P(3.76)-A[4,0])<1e-8
        # Local conditioning for an unweighted four-moment inversion.
        for j,z in enumerate(Z):
            J=np.column_stack([(prob(4+t,z+v,n,96)-A[j])*1e4 for t,v in [(1e-4,0),(0,1e-4)]])
            print('J singular',fmt(np.linalg.svd(J,compute_uv=False)))
        if n==1024:continue
        for j,z in enumerate(Z+[0]):
            gen=np.random.default_rng(350000+10000*j+n)
            readings=[]
            for it in range(512):
                if j<2:
                    x=draw(gen,n,z)
                    gen.poisson(n*(.01-.0078073320020915395)/5.76)
                else:
                    # A concrete flat ensemble matched in pair mean only.
                    d=3 if gen.random()<mix else 4
                    t=gen.random(n)**(1/d)*.5
                    y=gen.normal(size=(n,d-1))
                    y*= (t*gen.random(n)**(1/(d-1))/np.linalg.norm(y,axis=1))[:,None]
                    x=np.column_stack([np.where(gen.random(n)<.5,t,1-t),y])
                q=counts(x)
                if j<2:assert q[0]==law[(law[:,0]==j)&(law[:,1]==n),3][it]
                o.writerow([j,n,it,*q]);readings.append(q/comb(n,2))
            Y=np.array(readings);truth=[0,1,7][j]
            classes=[0,1,2,3,4,7]
            def classify(v):return np.array(classes)[np.argmin(((v[...,None,:]-A[classes])**2).sum(-1),axis=-1)]
            print('sample',j,fmt(Y.mean(0)),'SE',fmt(Y.std(0,ddof=1)/np.sqrt(512)))
            print('ensemble',classify(Y.mean(0)),'single',*[sum(classify(Y)==c) for c in classes])
            if j<2:
                delta=A[j]-A[j+2]
                t=(Y-(A[j]+A[j+2])/2)@delta/np.linalg.norm(delta)
                print('matched-flat difference',fmt(delta),'projection mean SE',fmt([t.mean(),t.std(ddof=1)/np.sqrt(512)]),'nearer true',sum(t>0))
    table.close()
if __name__=='__main__':main()
