from math import exp,sin,cos,pi,log2
from scipy.integrate import quad

def gap(t,k):
    h=t-k
    # Integrated derivative, stable near h=0.
    return h*h+2*(cos(k)-cos(t)-h*sin(t)) if abs(h)>0.1 else sum(
        2*c*h**(i+2)/(i+2) for i,c in enumerate((
          1-cos(k),sin(k),cos(k)/2,-sin(k)/6,-cos(k)/24,
          sin(k)/120,cos(k)/720,-sin(k)/5040,-cos(k)/40320,
          sin(k)/362880,cos(k)/3628800)))
def heat(T,k):
    s=T**(-0.5 if k else -0.25)
    return s*quad(lambda v:exp(-T*gap(k+s*v,k)),max(-24,(-pi-k)/s),
                  min(24,(pi-k)/s),epsabs=1e-12,points=[0])[0]
for n in (0,1,3,2):
    def H(t):return heat(t,0)**(3-n)*heat(t,.7)**n
    powers=[log2(H(T)/H(2*T)) for T in [100,10000,10**6,10**8]]
    print('nonzero components',n,'heat exponents',*('%.6f'%p for p in powers))
    assert abs(powers[-1]-(3+n)/4)<0.0001
for N in (8,16,32,64,128,256):
    dt=2*pi/N
    labels=[i*dt for i in range(-N//2,N//2+1)]
    a,b=sorted(labels,key=lambda t:abs(t-.7))[:2]
    f=lambda t:t-sin(t)
    g=lambda t:f(t)**2+(1-cos(t))**2
    x=(g(b)-g(a))/(2*(f(b)-f(a)))
    assert min(a,b)<x<max(a,b)
    print('grid',N,'crossing %.8f jump %.8f excess %.8g'%(x,2*abs(f(b)-f(a)),min(gap(t,.7) for t in labels)))
