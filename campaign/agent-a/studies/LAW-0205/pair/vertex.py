from flint import acb,arb as A,ctx
from functools import lru_cache
from scores import tick
ctx.prec=184

def integral(fn):
    z=acb.integral(lambda t,analytic:fn(t,analytic),0,1)
    assert z.imag.contains(0) and z.real.rad()<A('1e-35'),z
    return z.real

@lru_cache(None)
def static(M):
    mu=1/A(M)
    den=lambda t:t*t+(1-t)*mu*mu
    I0=integral(lambda t,a:t/den(t))
    Pauli=integral(lambda t,a:t*t*(1-t)/den(t))/(32*A.pi()**2)
    # MS-bar self energy at scale 1, before on-shell scalar subtraction.
    mass=integral(lambda t,a:-(2+2*t)*den(t).log(analytic=a)-2*t)/(128*A.pi()**2)
    return I0,Pauli,mass

def dispersive(M,s):
    # s>4 or s<0 with real b positive
    b=(1-4/s).sqrt()
    def J(y):
        v=acb(0)
        for c,sg in [(acb(1),-1),(acb(-1),-1),(acb(0,A(4*M*M-1).sqrt()),1),(acb(0,-A(4*M*M-1).sqrt()),1)]:
            d=1-c*y
            one=A.pi()**2/6 if c==1 else (c*(1-y)/d).polylog(2)
            v+=sg*(-one+(-c*y/d).polylog(2)+d.log()*abs((1-y)/y).log())
        return v.real
    return (J(b)-J(-b))/(s*b)

def vertex(M,r):
    s=4*(1+r*r)
    b=r/(1+r*r).sqrt()
    I=dispersive(M,s)
    im=A.pi()*(1+(s-4)*M*M).log()/(s*b)
    f=1/(128*A.pi()**2)
    return f*((2*s-4)*I+4*static(M)[0]), f*(2*s-4)*im

if __name__=='__main__':
    for M in (2,4,8):
        print("static",M,*[k for v in static(M) for k in tick(v)])
        for q in (1,4,16):
            # exact Feynman integral over angle, then Arb quadrature
            mu=1/A(M)
            def integrand(t,a):
                d=(1+q/4)*t*t+(1-t)*mu*mu
                u=(d*q).sqrt(analytic=a)
                y=q*t/(2*u)
                return ((1+y)/(1-y)).log(analytic=a)/u
            direct=integral(integrand)
            disp=dispersive(M,A(-q))
            assert abs(direct-disp)<A('1e-32') and (direct-disp).contains(0),(direct,disp)
            print('Euclidean',M,q,*tick(direct))
        for n in (6,10,14):
            for j in range(n):
                r=2*(A(2*j+1)/(2*n))**2
                real,im=vertex(M,r)
                assert real.rad()<A('1e-30') and im>0
                print("vertex",M,n,j,*tick(real),*tick(im))
