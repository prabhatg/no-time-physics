"""Energy-degenerate counter. Stationary boundary solver vs path series vs direct probabilities."""
from math import sqrt,pi,cos,sin,atan
from cmath import exp
from statistics import NormalDist
def loop(x,ell,phi,order):
    d=len(x)
    q=exp(2j*pi*ell/d)
    y=[0j]*d
    for j,a in enumerate(x):
        k=(j+1)%d
        y[k]=exp(1j*phi)*a*q**(k if order else j)
    return y
def solve(d,s,ell,phi,order):
    # Solve y_j = r W_{j,j-1} y_{j-1} + delta_j0 by eliminating y_1 through y_{d-1}
    r=sqrt(s)
    w=loop([1.]*d,ell,phi,order)
    y=[1.]
    for j in range(1,d):y.append(r*w[j]*y[-1])
    y=[a/(1-r*w[0]*y[-1]) for a in y]
    f=loop(y,ell,phi,order)
    return [r*u-v for u,v in zip(y,f)]
def paths(d,s,ell,phi,order,n):
    r=sqrt(s)
    a=[1]+[0j]*(d-1)
    out=[r*x for x in a]
    for k in range(n):
        a=loop(a,ell,phi,order)
        out=[b-(1-s)*r**k*x for b,x in zip(out,a)]
    return out
def overlap(x,y):return sum(a.conjugate()*b for a,b in zip(x,y))
def laws(d,s,ell,phi):
    x,y=[solve(d,s,ell,phi,i) for i in (0,1)]
    z=overlap(x,y)
    assert abs(overlap(x,x)-1)<1e-11 and abs(overlap(y,y)-1)<1e-11
    assert max(abs(b-a*exp(2j*pi*ell*j/d)) for j,(a,b) in enumerate(zip(x,y)))<1e-11
    # new raw event probabilities P(counter=j, analyzer sign | analyzer phase)
    for h in (1,1j):
        probs=[abs(a+u*h*b)**2/4 for a,b in zip(x,y) for u in (1,-1)]
        assert abs(sum(probs)-1)<1e-11 and abs(sum(probs[::2])-sum(probs[1::2])-(h*z).real)<1e-11
    return z,x,y
def char(theta,s=.5):
    return (1-s)/(1-s*exp(1j*theta))
def matched(theta,s=.5):
    w=exp(1j*theta)
    return .5*(1-s)*(1+w)/(1-s*w)
if __name__=='__main__':
    n=0; err=0.
    for d in [2,3,4,5,8,12,24,48]:
        for s in [.25,.5,.8]:
            for ell in sorted(set([1,d//2,d-1])):
                for phi in (0,.21,pi/2,pi):
                    z,x,y=laws(d,s,ell,phi)
                    for order,a in enumerate((x,y)):
                        for length in (256,512):
                            b=paths(d,s,ell,phi,order,length)
                            err=max(err,max(abs(u-v) for u,v in zip(a,b)))
                    if d==2:
                        p=(1-s)**2/(1+s*s+2*s*cos(2*phi))
                        assert abs(1-2*p-z)<1e-11
                    n+=1
    assert err<1e-8
    print('stationary vs path solutions',n,'max error below 1e-8')
    print('d ell phi/pi Re Im P0 P1')
    for d,ell in [(2,1),(3,1),(4,1),(8,2),(16,4),(32,8)]:
        for phase in (0,.25,.5):
            z,x,y=laws(d,.5,ell,phase*pi)
            print(d,ell,phase,*('%.9f'%v for v in (z.real,z.imag,abs(x[0])**2,abs(x[1])**2)))
    print('uniform loop phase average at d=2')
    for n in (64,128,256):
        z=sum(laws(2,.5,1,2*pi*j/n)[0] for j in range(n))/n
        assert abs(z-1/3)<1e-8
        print(n,'%.9f'%z.real)
    # Optional correlated loss of phase: fraction l of uniform replacements.
    for l in (0,.25,.5,1):
        print('random fraction',l,'revival range %.7f'%((1-l)*16/9))
    print('integer count vs conditional energy, five-level counter')
    for j in range(5):
        assert j+(4-j)==4
        print(j,j,4-j,4)
    for i in range(1,81):
        x=i/20
        t=2*atan(x/3)
        assert abs(matched(t)-1/(1-1j*x))<1e-12
        D=1/abs(char(t))**2-1
        assert abs(1/abs(char(2*t))**2-1-4*D+D*D/2)<1e-12
    print('calibration x, target V1 and V2 exponential, gated, prompt, gradient V2(V1) for gated and prompt')
    for x in (1,2,2.5):
        from math import acos
        t=acos(1-x*x/4)
        u=2*atan(x/3)
        V=1/sqrt(1+x*x)
        assert abs(abs(char(t))-V)<1e-12 and abs(abs(matched(u))-V)<1e-12
        def transfer(v,law):
            g=sqrt(1/v**2-1)
            if law==0:return 1/sqrt(1+4*g*g)
            if law==1:return abs(char(2*acos(1-g*g/4)))
            return abs(matched(4*atan(g/3)))
        f=[transfer(V,j) for j in range(3)]
        grad=[(transfer(V+1e-6,j)-transfer(V-1e-6,j))/2e-6 for j in range(3)]
        print(x,*('%.8f'%v for v in (V,*f,*grad)))
        if x==2:
            for j in (1,2):
                gap=abs(f[0]-f[j])
                k=NormalDist().inv_cdf(1-.01/4)+NormalDist().inv_cdf(.90)
                # Conservative variance <=1 per binary quadrature and equal size calibration.
                from math import ceil
                n=ceil(k*k*(1+max(grad[0]**2,grad[j]**2))/gap**2)
                print('normal-design shots per quadrature per gap',j,n)
