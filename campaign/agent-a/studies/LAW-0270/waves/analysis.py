from run import *
from scipy.fft import fftn
def fft(x):return fftn(x,norm='forward')
def grid(n,L):
    q=2*np.pi*np.fft.fftfreq(n)
    x,y,z=np.ix_(q,q,q)
    k=2*n/L*np.sqrt(np.sin(x/2)**2+np.sin(y/2)**2+np.sin(z/2)**2)
    uv=np.maximum(np.maximum(abs(x),abs(y)),abs(z))>2*np.pi/3+1e-9
    return k,uv
def measure(data,n,L,loga,out=None):
    x,y,p,q=data
    r=np.hypot(x,y);b=(x+1j*y)/r;v=(x*p+y*q)/r;w=(x*q-y*p)/r
    d=L/n*np.exp(loga)
    ar=16*abs(fft(v))**2+abs(fft(r**4-1))**2
    aa=16*abs(fft(w))**2
    for i in range(3):
        R=np.roll(r,1,i)
        ar+=16*abs(fft((r-R)/d))**2
        delta=np.angle(b*np.roll(b.conj(),1,i))
        aa+=16*abs(fft(2*np.sqrt(r*R)*np.sin(delta/2)/d))**2
    E=aa+ar;tot=E.sum()
    k,uv=grid(n,L);k*=np.exp(-loga)
    g=np.rint(k*1e8).astype(int)
    _,j=np.unique(g.ravel(),return_inverse=True)
    def hist(a):return np.bincount(j,weights=a.ravel())
    kk=hist(k)/np.bincount(j)
    if out:
        B=np.array([kk,hist(aa)/tot,hist(ar)/tot,np.bincount(j)]).T
        np.savetxt(out,B,fmt='%.10g',header='p_over_m angular_Efraction radial_Efraction modes')
    return np.array([tot,aa.sum()/tot,E[uv].sum()/tot,r.min(),r.max()]),kk,hist(aa),hist(ar)
if __name__=='__main__':
    for key in ('base','fine'):
        n,L,*_=cases[key]
        f=Path(os.environ['ROOT'])/'wt269'/key
        raw=np.loadtxt(str(f)+'.raw')
        data=np.memmap(f,mode='r',dtype='float64').reshape(-1,4,n,n,n)
        print(key,measure(data[-1],n,L,raw[-1,-1],key+'640.dat')[0])
