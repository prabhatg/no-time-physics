from flint import fmpq_poly as Poly, fmpq as Q, arb as A,ctx
ctx.prec=224
x=Poly([0,1])
def avg(f):return f.integral()(1)
def centroid(f):
    p=f.integral()
    return 2*(p(1)-2*p(Q(1,2)))
def capacity(t,a=Q(0),b0=Q(1)):
    # 1/2 binomial series, alternating after linear term since 3t<=9/16
    u=3*t*x**2
    r=Poly([1]);w=r
    for k in range(1,51):
        w=w*u*(Q(3,2)-k)/k
        r+=w
    lo=r.integral()
    hi=(r-w).integral()
    # The following functionals increase when all increments increase.
    def var(f):
        g=f(a+(b0-a)*x)
        return avg(g*g)-avg(g)**2
    c=(4*t*var(lo),4*t*var(hi))
    b=(4*t*centroid(lo)**2,4*t*centroid(hi)**2)
    # check against the closed form; integrate the square of the primitive.
    p=(3*A(t)).sqrt()

    # F(z)=(z sqrt(1+p² z²)+asinh(p z)/p)/2

    from flint import acb
    def F(z):return (z*(1+p*p*z*z).sqrt()+(z*p).asinh()/p)/2
    def integ(i,j,n):
        z=acb.integral(lambda a,analytic: F(a)**n,i,j,rel_tol=1e-32,abs_tol=1e-34)
        assert z.is_finite() and z.imag.contains(0)
        return z.real
    # Consistency diagnostic, the rational enclosure above is the certificate.
    v=4*A(t)*(integ(a,b0,2)/A(b0-a)-(integ(a,b0,1)/A(b0-a))**2)
    d=4*A(t)*(2*(integ(Q(1,2),1,1)-integ(0,Q(1,2),1)))**2
    for y,z in [(c,v),(b,d)]:
        assert y[0]<y[1] and y[1]-y[0]<Q(1,10**14)
        assert not (z<A(y[0]) or z>A(y[1])) and z.rad()<1e-26
    return c,b
def show(v):return f'{float(v):.9f}'
for j in [1,3]:
    for i in range(1,5):
        d=Q(1,2**i)
        t=j*d*d/4
        U=4*t-d*d/2
        V=U/12+4*t*t/15
        D=(U+3*t*t)/4
        full=(4*t+12*t*t)/(U+12*t*t)
        c,b=capacity(t)
        assert c[0]/V>=full and b[0]/D>=full and full>Q(101,100)
        right=[]
        for k in (1,2,4,8):
            h=Q(1,2**k)
            w=x*h+1-h
            W=U*(avg(w*w)-avg(w)**2)+3*t*t*(avg(w**4)-avg(w**2)**2)
            edge=capacity(t,1-h)[0]
            assert edge[0]/W>=full and edge[1]/W<c[0]/V
            right.append(show(edge[1]/W))
        print('right-edge caps k=1,2,4,8',*right)
        print('s d single, centroid, full cap',Q(j,4),d,show(c[1]/V),show(b[1]/D),show(full))
