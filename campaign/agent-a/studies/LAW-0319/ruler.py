from model import *
import host,sys
host.rng=np.random.default_rng(319685)
def corr(a):
    A,B=coeff(a,mode='smooth')
    u=ground(matrix(A,B,0))[1][:,0]
    D=ops(8,0,3)[3]
    W=u[:,None]*(D-u**2@D)
    Z=W/np.linalg.norm(W,axis=0)
    return Z.T@Z
ref=corr(np.ones(8))[0,1:5];print('reference',ref)
assert np.all(np.diff(ref)<0)
raw=[]
for rho in (24,48,96,192):
    host.rho=rho;cases=[];counts=[]
    for k in range(24):
        st,w,x,*_=host.sample(8,1);counts.append(st[0])
        if w is None:continue
        a=w[0];C=corr(a)
        d=np.cumsum(a)-a/2
        i,j=np.triu_indices(8,1)
        arc=abs(d[i]-d[j]);L=np.minimum(arc,sum(a)-arc)
        Z=np.interp(C[i,j],ref[::-1],[4,3,2,1])
        clip=np.mean((C[i,j]>ref[0])|(C[i,j]<ref[-1]))
        truth=np.diff(np.r_[x,x[0]+8]);r=np.cumsum(truth)-truth/2
        t=abs(r[i]-r[j]);T=np.minimum(t,8-t)
        rms=lambda d:np.mean(d*d)**.5
        val=[rms(Z-L),rms(Z-T),rms(L-T),clip]
        cases.append(val)
        raw.append([rho,k,st[0],*val,*Z,*L,*T])
    print('rho cap valid range',rho,round(60*rho/48),len(cases),min(counts),max(counts),'mean',np.mean(cases,0),'se',np.std(cases,0,ddof=1)/len(cases)**.5)
if '--write' in sys.argv:np.savetxt('ruler.dat',raw,fmt='%.10g')
assert np.allclose(raw,np.loadtxt('ruler.dat'),atol=2e-9,rtol=2e-8)
