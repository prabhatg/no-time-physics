from pole import Model,C,A,ctx
from functools import lru_cache
from model import T
@lru_cache(None)
def line(tag):return Model(tag,2,20)
def density(M,r,sign,an):
    # Analytic continuation of each REAL component separately.
    s=M.n+sign*r*r
    real=C(-M.rest);imag=C(0)
    for cut in M.channels:
        a,b,y=cut.a,cut.b,cut.y
        up=a<M.n or (a==M.n and sign>0)
        if a==M.n:h=r/(s-b).sqrt(analytic=an)
        else:h=(((s-a) if up else (a-s))/(s-b)).sqrt(analytic=an)
        if up:
            J=2*cut.L+h*((y-h)/(y+h)).log(analytic=an)
        else:
            v=h/y
            arg=((1+1j*v).log(analytic=an)-(1-1j*v).log(analytic=an))/1j
            J=2*cut.L-h*(A.pi()-arg)
        g=s if cut.fermion else (s-a)*(s-b)**2/s
        base=cut.M0 if cut.fermion else cut.M1+(s-a-2*b)*cut.M0+a*b*b*cut.Mm/s
        real+=cut.W*(base+g*J)
        if up:imag+=cut.W*g*A.pi()*h
    return imag/(real*real+imag*imag)
def integral(tag,w,p=None,time=None,order=0,derivative=False):
    M=line(tag)
    def part(sign):
        def f(r,an):
            m=2*r*density(M,r,sign,an)
            if p is None and not order:return m
            delta=sign*r*r
            if order:return m*(100*delta/((M.n+delta).sqrt(analytic=an)+M.m))**order
            diff=delta/((M.n+p*p+delta).sqrt(analytic=an)+(M.n+p*p).sqrt())
            return m*(diff*time*(-1j)).exp()*(diff*time*(-1j) if derivative else 1)
        return C.integral(f,0,A(w).sqrt(),abs_tol=1e-16,rel_tol=1e-16,eval_limit=100000)
    return part(1)+part(-1)
if __name__=='__main__':
    for tag in [199,150]:
        m=line(tag)
        ctx.prec=138
        for t in [None,T]:
            print(tag,integral(tag,'.02',None if t is None else A(0),t))
        ctx.prec=192
