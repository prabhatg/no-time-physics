from weyl import *
def Ltarget(n):
    t=(np.arange(n)+.5)/n;u=t[:,None];v=t[None,:]
    a=.9;k=3;sg=1
    S=lambda u:np.sin(pi*u)**2
    R=lambda u:pi*np.sin(2*pi*u)
    z=2*pi*k*(u+v)
    P=a*np.cos(z);Q=-a*2*pi*k*np.sin(z)
    Du=(R(u)*P+S(u)*Q)*S(v)
    Dv=(R(v)*P+S(v)*Q)*S(u)
    return -np.mean(Du*Dv/(2*profile(u,v,a,k,sg)**2))/(24*pi)
print('Liouville',fmt(Ltarget(256),Ltarget(512)))
# Gaussian pulse sigma=epsilon*cos(t)*exp(-t²/(2T²)); m=1.
for T in [2,4,8]:
    w=np.hypot(1,2*64*np.sin(np.pi*np.arange(2048)/2048))
    def ft(r):return np.sqrt(2*np.pi)*T/2*(np.exp(-.5*T*T*(r-1)**2)+np.exp(-.5*T*T*(r+1)**2))
    pair=np.sum(ft(2*w)**2/w)/32
    line=.5*.1**2*ft(1)**2
    print('width pair and additional line per L epsilon²',T,fmt(pair,line))
# Exact conditional variances for clocks and count/rank invariance tests
for k in [1,4,16]:
    rng=np.random.default_rng(324444)
    u=np.sort(rng.random(200));v=rng.random(200)
    x=u*k;y=v/k
    assert np.allclose((x[:,None]-x)*(y[:,None]-y),(u[:,None]-u)*(v[:,None]-v))
    assert np.array_equal(y.argsort(),v.argsort())
    print('boost unchanged',k)
# Local signaling intervention with the same shared noise. Conditioning opens a correlation.
rng=np.random.default_rng(324151)
I=rng.exponential(size=200000)
U,V=rng.random((2,len(I)))
B=V<np.exp(-I/4)
for amp in (0,1,2):
    A=U<np.exp(-amp**2*I/4)
    print('A strength B and B given A observed analytic',amp,fmt(B.mean(),B[A].mean(),(4+amp**2)/(5+amp**2)))
