"""Exploratory, time-integrated X-ray angular Hanle test. Python stdlib."""
from math import sqrt,log,sin,cos,exp,pi,erfc,atan
from cmath import exp as rotate
from statistics import NormalDist
N=NormalDist()
# Togawa et al. arXiv:2408.12227 p4, black dots only. 1224x1584 page.
# AMBiT theory ps, vertical axis y at bottom & top tick, lo,hi, center, bar endpoints (px).
pixels=[
(.5539,322,215.5,.02,.06,271,252.5,289.5),
(1.844,241.3,134.9,.07,.085,202.3,185,219.5),
(4.346,414,134.4,0,1,341,333,349),
(8.445,414,134.4,0,1,269.8,218.7,320.8),
(14.51,414,134.4,0,1,194.2,153.5,235),
(22.79,414,134.4,0,1,164.5,126.5,202.5)]
def inputs():
    for t,y0,y1,r0,r1,y,l,h in pixels:
        k=(r1-r0)/(y0-y1)
        yield 2*.057883818*.85*t/.658211957,r0+k*(y0-y),k*(h-l)/2,k
dat=list(inputs())
def ratio(v,a,G=1):return G*(1-a*v)/(1+a*v)
def phase(x,s=.5,start=0,scheme='pole'):
    z=-x*log(s) if scheme=='pole' else 2*atan((1-s)*x/(1+s))
    return (1-s)*rotate(1j*start*z)/(1-s*rotate(1j*z))
def score(fun,Y=dat,gain=1):
    x,y,e,k=Y[0]
    a=(gain-y)/(gain+y)/fun(x)
    assert 0<a<=1
    # prop calibration residual derivative. Sherman Morrison shared nuisance
    sig=2*gain/(gain+y)**2*e/fun(x)
    pred=[ratio(fun(t),a,gain) for t,_,_,_ in Y]
    z=[(u-c)/d for c,(_,u,d,_) in zip(pred,Y)]
    v=[-2*gain*fun(t)*sig/(1+a*fun(t))**2/d for t,u,d,k in Y]
    chi=sum(u*u for u in z[1:])-sum(b*c for b,c in zip(z[1:],v[1:]))**2/(1+sum(c*c for c in v[1:]))
    return a,chi,pred,z
# Direct energy integral of two complex poles. Normalize by sum of intensities.
# Map t=2*detuning/Gamma to tan u, then integrate even integrands.
def spectral(x,sigma,n):
    from math import tan,fsum
    d=pi/(2*n)
    def point(i):
        u=(i+.5)*d
        t=tan(u)
        a,b=1/(t-x+1j),1/(t+x+1j)
        w=(1+t*t)*exp(-.5*(t/sigma)**2)
        return 2*w*(a*b.conjugate()).real,w*(abs(a)**2+abs(b)**2)
    r,b=zip(*(point(i) for i in range(n)))
    return fsum(r)/fsum(b)
def report(tag,f):
    a,c,p,z=score(f)
    print(tag,'a %.7f chi2 %.6g pred'% (a,c),*['%.6f'%m for m in p],'residuals',*['%.4f'%m for m in z[1:]])
if __name__=='__main__':
    print('n x yield_ratio bar ratio_per_pixel, direct energy integral (sigma=50 meV)')
    for i,(x,y,d,k) in enumerate(dat):
        sig=100*pixels[i][0]/.658211957
        v=spectral(x,sig,32768)
        assert abs(v-spectral(x,sig,65536))<1e-8
        assert abs(spectral(x,1e50,8192)-1/(1+x*x))<1e-10
        print(i+2,*['%.8g'%a for a in (x,y,d,k,v,v-1/(1+x*x))])
    report('zero',lambda x:1)
    report('pole',lambda x:1/(1+x*x))
    for start in (0,.25,.5,1):
        report('fair start '+str(start),lambda x:phase(x,start=start).real)
    for s in (.6,.7,.8,.9,.95,.99):report('s '+str(s),lambda x:phase(x,s).real)
    for scale in (.9,1,1.1):
        for gain in (.9,1,1.1):
            print('x factor gain chi2 pole/fair',scale,gain,*['%.5f'%score(f,gain=gain)[1] for f in (lambda x:1/(1+(scale*x)**2),lambda x:phase(scale*x).real)])
    # Bound using only first observed ratio, common analyzer, direct start and fair exit.
    for shift in (0,1,2):
        a=(dat[0][1]+shift*dat[0][3])
        R=(1+2*a)/(2+a)
        h=sum(y-shift*k for x,y,d,k in dat[3:])/3
        sig=sqrt(sum(d*d for x,y,d,k in dat[3:])/9+(3*dat[0][2]/(2+a)**2)**2)
        print('pixel stress %d cap %.6f mean567 %.6f sd %.6f z %.5f'%(shift,R,h,sig,(h-R)/sig))
        if not shift:
            contrast=(1-a)/(1+a)
            print('required effective contrast at 7 at most %.6f with anchor >=%.6f'%(3*(1-dat[-1][1])/(1+dat[-1][1]),contrast))
            print('pairwise correlation .5 se %.5f'%sqrt(sig**2+sum(dat[i][2]*dat[j][2] for i in range(3,6) for j in range(i+1,6))/9))
    for start in [i/200 for i in range(-100,201)]:
        if start==-.5:best=(1e9,None)
        best=min(best,(score(lambda x:phase(x,start=start).real)[1],start))
    print('exploratory free first-phase shift minimum chi2 and share %.6f %.3f'%best)
