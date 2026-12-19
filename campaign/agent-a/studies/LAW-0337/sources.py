import numpy as np
X,Y,U,V,R=[np.loadtxt(p+'.dat') for p in ['matrix792','matrix680','low384','low256','rival']]
assert abs(X-Y).max()<1e-4 and abs(U-V).max()<1e-4
R=R[(R[:,1]==4)|(R[:,2]==1)]
def get(x,d,l):
    a=x[(x[:,0]==d)&(x[:,1]==l)]
    assert len(a)==8
    return a
rows=[]
for d in [65536,262144]:
    for n in (4,192):
        x=get(X,d,n)
        w=get(U,d/16,n)
        r=get(R,d,n)
        a,b,c=x[:,5:].T
        k=x[:,5:]
        assert abs(a+2*b+c-3*x[:,4]).max()<2e-10
        det=a*c-b*b
        ia=c/det;ib=-b/det;ic=a/det
        print('D layers',d,n)
        print('min max det',*['%.8g'%v for v in [det.min(),det.max()]])
        print('max K, inverse, prior A/B drift, projector, windows',*['%.8g'%v for v in [
              abs(k-[0,1,1]).max(),abs(np.c_[ia,ib,ic]-[-1,1,0]).max(),
              abs(x[:,3:5]-r[:,4:6]).max(),abs(k-r[:,6:9]).max(),
              abs(w[:4,5:]-k[1::2]).max()]])
        for p in [0,.5,1]:
            A=ia-ib*p;C=ib-ic*p;B=C-A
            print('p',p,'max lapse, spatial, relative delay errors, signs reversed',*['%.7g'%q for q in [
                  abs(A+1+p).max(),abs(C-1).max(),abs(B/(2+p)-1).max()]],(A>=0).sum(),(C<=0).sum(),(B<=0).sum())
            for q,data in enumerate(zip(det,A,C,B)):
                rows.append([d,n,q+1,p,*data])
        print('q8 dust, radiation',rows[-17][5:],rows[-1][5:])
np.savetxt('sources.dat',rows,fmt='%.11g')
# Independent time and length marks, nested across drive strengths within each channel.
rng=np.random.default_rng(337019)
N=2**18;L=10**8
margins=np.sort(rng.uniform(-.04,.04,N))
base=(margins>=0).sum()
records=[];raw=[]
np.savetxt('margins.dat',np.column_stack([np.arange(-.01,.01001,.0001),np.searchsorted(margins,np.arange(-.01,.01001,.0001))]),fmt='%.10g')
def marks(logs):
    means=np.exp(logs)*L
    idx=np.argsort(means)
    cnt=np.empty(3,dtype=int)
    cnt[idx]=np.cumsum(rng.poisson(np.diff(np.r_[0.,means[idx]])))
    return cnt
for d,n,q,p,det,a,c,b in rows+[[262144,0,1,0,-1,1,1,0]]:
    if d!=262144 or q not in (1,4,8):continue
    s=np.array([-.001,0,.001])
    tm=marks(s*a);xm=marks(s*c)
    for i,u in enumerate(s):
        assert abs(b*u)<.04
        pos=(margins>=b*u).sum()
        assert pos==N-np.searchsorted(margins,b*u)
        flips=base-pos
        exp=N*b*u/.08
        sig=np.sqrt(abs(exp)*(1-abs(exp)/N))
        assert abs(flips-exp)<6*sig+1
        for f,t in [(a,tm),(c,xm)]:
            mu=L*np.expm1(f*u)
            assert abs(t[i]-t[1]-mu)<6*np.sqrt(abs(mu))+1
        raw.append([n,q,p,u,tm[i],xm[i],pos,flips])
        records.append([n,q,p,u,a*u,np.log(tm[i]/tm[1]),c*u,np.log(xm[i]/xm[1]),b*u,.08*flips/N])
        # Rank-only observations of spacelike segments and timelike chains are unchanged.
        assert np.all(np.diff(margins-b*u)>0)
np.savetxt('marks.dat',raw,fmt='%.11g')
np.savetxt('readout.dat',records,fmt='%.11g')
r=np.array(records)
print('records',len(r),'baseline links',base,'max paired log error t,x,delay',abs(r[:,4::2]-r[:,5::2]).max(axis=0))
print('conformal rival',raw[-1])
assert raw[-1][-1]==0 and raw[-3][-1]==0
