from knots import A,ctx,rows
ctx.prec=160
hc=A("6.62607015e-34")*299792458*10**9/(2*A.pi()*A("1.602176634e-19"))
f0=A("2.435").sqrt()*A(".938272").sqrt()
def fmt(*xs):
    print(*(x if isinstance(x,(int,str)) else x.str(10) for x in xs))
def h(n,u):
    return hc*1000/(A(n).sqrt()*u**2)
def chord(x,j,e=0):
    for a,b in zip(rows,rows[1:]):
        if a[0]<=x<=b[0]:
            t=(x/a[0]).log()/(A(b[0])/a[0]).log()
            return (A(a[j])+e)*(((A(b[j])+e)/(A(a[j])+e)).log()*t).exp()
    raise AssertionError(x)
def stop(j,e):
    a,b=rows[11-j:13-j]
    y=A(a[j])+e
    z=A(b[j])+e
    assert y>A(1)/3>z
    return a[0]*(((A(1)/3/y).log()/(z/y).log())*(A(b[0])/a[0]).log()).exp()
if __name__=="__main__":
    u=A("75.5")
    for j in (2,1):
        L=stop(j,A(0))
        fmt('contour',j,'limit',L,'round ±.0005',stop(j,A('-.0005')),stop(j,A('.0005')))
        fmt('S n lam_min lam_min_lo lam_min_hi fmax fmax_lo fmax_hi fmax/S logspan gain_center gain_max')
        for n in (1,2):
            central=h(n,u)
            lo=h(n,A(76))
            hi=h(n,A(75))
            for s in ['.8','1','1.5']:
                S=A(s)
                y=central*S
                fmt(s,n,y,lo*S,hi*S,L/central,L/hi,L/lo,L/y,(L/y).log(),3*chord(y,j),3*chord(lo*S,j))
                assert L>hi*S
                # common power-law gain design q at a pre-specified maximum
                need={('.8',1):200,('.8',2):200,('1',1):10,('1',2):40,('1.5',1):2,('1.5',2):5}
                assert 3*chord(lo*S,j)<need[(s,n)]
            fmt('fixed',n,central*f0,3*chord(central*f0,j),3*chord(lo*f0,j))
    # Are the 25–54 micron bounds conservative?
    assert h(2,u)<25 and h(1,u)<35 and stop(2,A(0))>54
    assert h(2,A(76))>24 and stop(1,A(0))<57
    assert h(2,A(76))*A('.8')>19
    assert 28<3*chord(h(2,A(76)),1)<29
    assert 80<3*chord(h(2,A(76))*A('.8'),1)<97
