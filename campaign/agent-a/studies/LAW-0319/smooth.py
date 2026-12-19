import host,sys
from model import *
host.rng=np.random.default_rng(319679)
def test(a,l):
    A,B=coeff(a);A=A*(1-l)+l*coeff(a,mode='smooth')[0]
    ev=lambda q,m:ground(matrix(A,B,q,m))[0][0]
    return np.array([(ev(.25,m)-ev(0,m))/sum(a) for m in (0,.02)])
raw=[]
for n in (8,10,12):
    cases=[];counts=[]
    for k in range(16):
        st,w,x,*_=host.sample(n,1);counts.append(st[0])
        if w is None:continue
        a=w[0]*8/n;true=np.diff(np.r_[x,x[0]+n])*8/n
        sign=(-1.)**np.arange(n)
        assert np.max(abs(np.array(coeff(a,mode='smooth'))-np.array(coeff(a+.1*min(a)*sign,mode='smooth'))))<1e-10
        cases.append([*(test(a,l) for l in (0,.5,.9,1)),test(true,1),test(np.roll(a,1),1)])
        raw.append([n,k,*a,*([0]*(12-n)),*np.ravel(cases[-1])])
    print('n counts valid',n,min(counts),max(counts),len(cases))
    V=np.array(cases)
    for i,z in enumerate([*V.transpose(1,0,2),(V[:,3]+V[:,5])/2]):
        print(i,'rms0 %.9f raw %.9f se %.9f mae %.9f'%(np.mean(z[:,0]**2)**.5,np.mean(z[:,1]),np.std(z[:,1],ddof=1)/np.sqrt(len(z)),np.mean(abs(z[:,1]-.003199))))
if '--write' in sys.argv:np.savetxt('smooth.dat',raw,fmt='%.12g')
assert np.allclose(raw,np.loadtxt('smooth.dat'),atol=2e-9,rtol=2e-8)
