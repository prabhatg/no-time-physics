"""Validated heat-prior mass on each thermal-width slab. No inverse interpolation."""
from flint import arb as A, ctx
ctx.prec=128
def show(tag,x,d=8):
    scale=10**d
    i=int((x*scale).lower().floor().unique_fmpz())
    j=int((x*scale).upper().ceil().unique_fmpz())
    assert A(i)/scale < x and x < A(j)/scale
    print(tag,'[%d,%d]e-%d'%(i,j,d))
n=A('2.8e5')*A('1.98847e33')/(A('1.67262e-24')*4*A.pi()/3*(350*A('3.085677581e18'))**3)+A('.0012')
k=A('.938272')*A('6.582119569e-25')*A('7e-30')/(3*n)
conv=A('624.150907446')
q=A(3)/5
ref=A('7.1')
def X(t):return (118348*(1/A(7552)-1/t)).exp()
b=(A('14.6')/7-(A(7552)/6000)**q)/(1-(A(7552)/6000)**q*X(A(6000)))
a=1-b*X(A(6000))
assert a>0 and b>0
def H(t):return a*(t/6000)**q+b*X(t)
for v in [0,2,4]:
    T=6100*((ref+A('.4')*A('1.644854'))**2-v*v)/ref**2
    show('corrected endpoint x1e50 v='+str(v),k*conv*H(T)*10**50,10)
def prior(x,K):
    if K==0:return x.min(2)/2
    return (x*x-(x-2).max(0)**2-(x-K).max(0)**2+(x-2-K).max(0)**2)/(4*K)
def vals(s):
    return [(s*s+v*v).sqrt() for v in [0,2,4]]
def gauss(x):return (-((x-ref)/A('.4'))**2/2).exp()
def window(N):
    ks=[A(0),A('1e-51')/k,A('1e-51')/(k*conv)]
    # evidence and two partial integrals to bracket posterior quantiles
    pairs=[(0,A(1)),(1,A(1)),(2,A(1)),(1,A('.078')),(1,A('.1')),(2,A('.94')),(2,A('.96'))]
    acc=[A(0)]*len(pairs)
    prev=[A(0)]*len(pairs)
    left=vals(A(0))
    for i in range(1,N+1):
        s=A(12)*i/N
        right=vals(s)
        w=sum(gauss(l.union(r)) for l,r in zip(left,right))/3
        x=H(6100*(s/ref)**2)
        for j,(idx,fraction) in enumerate(pairs):
            y=fraction*prior(x,ks[idx]*fraction)
            acc[j]+=w*(y-prev[j])
            prev[j]=y
        left=right
    assert x>2+ks[1]
    for j in [1,2]:
        print('literal' if j==1 else 'corrected')
        show('Z1',acc[j])
        show('BF01',acc[0]/acc[j],6)
        lo,hi=acc[2*j+1]/acc[j],acc[2*j+2]/acc[j]
        show('CDF lower probe',lo,6)
        show('CDF upper probe',hi,6)
        assert lo<A('.95') and hi>A('.95')
window(12000)
h=A('.05')/21
U=A('197.3269804')/50 # meV
for i in range(11):
    left=A('.26')+2*i*h
    show('bin %02d low microeV'%(i+1),1000*U*left.sqrt(),5)
    show('high microeV',1000*U*(left+h).sqrt(),5)
for d in [A(0),h/10]:
    l=A('.26')-d
    r=A('.31')+d
    a=A('.25')
    rho=2*((l-a)*(A('2.25')-r)).sqrt()/(3*A.pi()*r)
    sag=rho*(h-2*d)**2/(2*r)
    assert 16*(A('2.25')-l).sqrt()*(l-a)**(A(5)/2)/(45*A.pi()*l*r)>sag
    show('ppm',sag*10**6,10)
    gain=A('.2')*(A('.8')*A(2).sqrt()).sin()/A(2).sqrt()
    show('probability floor x1e8',gain*sag*10**8)
show('jitter microeV',1000*U*((A('.31')+h/10).sqrt()-A('.31').sqrt()),7)
e=(A(440).log()/(2*34*10**14)).sqrt()
show('statistical half width x1e8',e*10**8)
assert 2*(e+A('5e-9'))<gain*sag
