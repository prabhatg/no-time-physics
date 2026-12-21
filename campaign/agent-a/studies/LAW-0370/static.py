"""Two spatial derivatives, invert first. Independent assembled coefficients."""
from flint import arb as A, acb, ctx
from vector import shift
ctx.prec=290
pi=A.pi()
root=A(6).sqrt()
def eval4(n,j,case):
    rho=A(n)
    def integrand(h,analytic):
        if analytic and not (h.real>-1 and h.real<1):return acb('nan')
        y=1-h*h
        R0=((1+h).log()-(1-h).log())/2
        R1=(h+y*R0)/2
        R2=(h+3*y*R1)/4
        i=R2-j*(h**5/5+2*y*h**3/3+y*y*h)
        k=R2-y*R1-j*(h**5/5+y*h**3/3)
        l=R2-2*y*R1+y*y*R0-j*h**5/5
        z=pi*rho*y*y/24
        e=(-z).exp()
        w=e*(1-9*z+8*z**2-4*z**3/3)
        dw=z*e*(-10+25*z-12*z**2+4*z**3/3)
        dd=z*z*e*(35-49*z+16*z**2-4*z**3/3)
        if case=='f':val=-(55*l-12*k+i)*w/90
        if case=='b':val=-(55*l-12*k+i)*(8*w+4*dw)/90
        if case=='c':val=-8*(20*l*w+4*(k+2*l)*dw+(2*k-l)*dd)/15
        if case=='H':val=(i+24*k-5*l)*w/18
        if case=='vac':val=(R1-y*R0-j*h**3/3)*w
        if case=='tad':val=(R1-y*R0-j*h**3/3)*(4*w+4*dw)
        return h*val
    # h=sqrt(1-y). Tail bound per integrand <= 1e6 on deleted interval
    # from y R0 <= 1, z^i e^-z <= i! and |R1|,|R2|<=2.
    delta=A(2)**-226
    cut=max(A(0),1-16/rho.sqrt())
    ends=([A(0),cut] if cut>0 else [A(0)])+[1-delta]
    v=sum(acb.integral(integrand,x,y,abs_tol=1e-58,rel_tol=1e-58,deg_limit=176) for x,y in zip(ends,ends[1:]))
    assert v.imag.contains(0)
    u=-16*pi*rho*rho.sqrt()/root*(v.real+A(0,delta*10**6))
    if case in ("f","b","c","H"):u/=4
    if case=='vac':u+=4*rho.sqrt()/root
    assert u.rad()<A('1e-18'), (n,j,case,u)
    return u

def get(n,j):return [eval4(n,j,k) for k in ['f','b','c','H','vac','tad']]
def row(n,j,p,extra=0):
    f,b,c,H,v,t=p
    H+=extra
    d=b*b-f*c
    ga=b/f-1
    drag=d/(H*f)
    E=d/(f*f)
    m=(f-2*b+c)/(2*f)
    V=2*(E-drag)
    h=(ga-E)/2+m
    g=A(1)/2+ga+m-2*drag+E/2
    gap=h*h-g*m
    vals=[f,b,c,H,v,t,d,f/d,ga,drag,E,m,V,h,g,gap]
    assert all(x.rad()<A('1e-14') for x in vals)
    print(n,j,*('%.13g'%float(x) for x in vals),int(abs((ga-1)*100000-A('2.1'))<=A('4.6')),int(abs(drag-1)<=A('.001')),flush=True)
    if n>=65536 and j in ('hard','taper'):
        assert d>0 and f>0 and abs(ga-1)<A('.02') and abs(drag-1)<A('.02')
        assert (m<0 if j=='hard' else V<0)
        if n==2**36:
            s=(1 if j=='taper' else -1)*root/pi/A(n).sqrt()
            print('scaled gamma, drag',float((ga-1)/s),float((drag-1)/s))
            assert abs((ga-1)/s-A('4.8'))<A('.01') and abs((drag-1)/s-4)<A('.01')
    return vals

if __name__=='__main__':
    from pathlib import Path
    ref={int(t[0]):list(map(float,t[1:3])) for t in [l.split() for l in Path('vector.log').read_text().splitlines()[1:10]]}
    print('rho window f b c H vacuum tad_minus_4vac d Newton gamma drag E m V h g h2-gm Cassini drag_gate')
    for n in [16,256,4096,65536,2**24,2**32,2**36]:
        a,b=[get(n,j) for j in (0,1)]
        assert all(abs(p[3]/4-ref[n][j])<1e-8 for j,p in enumerate([a,b]))
        row(n,'hard',a)
        row(n,'taper',b)
        row(n,'half',[(x+y)/2 for x,y in zip(a,b)])
        row(n,'front',b,4*shift(n,1))
