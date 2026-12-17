from flint import arb as B, ctx
ctx.prec=200
pi=B.pi()
def aux(z):
    assert 0<z<41
    x=z*z/4
    l=(z/2).log()+B.const_euler()
    val=l*l/2+pi*pi/24
    term=B(1);h=B(0)
    for k in range(1,101):
        h+=B(1)/k
        term*=x/(k*k)
        val+=(l-h-B(1)/(2*k))*term/(2*k)
    assert abs(l)<20
    return val+B(0,2*term)

def coeff(T,m,diff=False):
    z=B(m)/B(T)
    if z>40:
        assert not diff
        return B(0,4/z*(-z).exp()*(z**3+3*z**2+6*z+6))
    k0=z.bessel_k(0)
    k1=z.bessel_k(1)
    k2=k0+2*k1/z
    H=aux(z)
    p=(k1/z-H)/2
    q=(k0/z**2-p)/2
    s=(k1/z**3-q)/4
    C=2*(z*k1+2*k0)-2*z*z*H-3*z*z*k2/2+7*z*z*k0/2-5*z**4*p/2+z**6*s/2
    A=2*z*z*(k1*k1+k0*k2)
    if diff:
        dC=2*(z**2*(2*H-3*k0/2+2*z**2*p-z**4*s/2)+z**2*k2-3*z**2*k0+3*z**4*p-z**6*s)
        dA=2*z**3*k1*(k2+3*k0)
        return dC+dA
    return C+A

def alpha(T,h):
    T=B(T)
    x=7*(T/B('91.19')).log()-8*(T/30000).log().max(0)/3-(2+B(h)/3)*(T/100000).log().max(0)
    return 1/(B('8.47')+x/(2*pi))
def ideal(T,m):
    z=B(m)/T
    br=bs=fr=fs=B(0)
    for j in range(1,512):
        y=z*j;k=y.bessel_k(1)
        p=z*z/(j*j)*(y.bessel_k(0)+2*k/y)
        d=z**3*k/j
        r=15*(3*p+d)/pi**4
        s=15*(3*p+3*d/4)/pi**4
        br+=r; bs+=s
        fr+=r if j%2 else -r
        fs+=s if j%2 else -s
        tail=B(0,r/((z).exp()-1))
        if tail.rad()<B('1e-16'):break
    return fr+tail,fs+tail,br+tail,bs+tail

def gas(T):
    a=ideal(T,1100);b=ideal(T,30000);c=ideal(T,100000)
    return [('SM',B('106.75'),B('106.75')),('L',8*a[0],8*a[1]),('Q',48*b[0],48*b[1]),('DUU',36*c[0],36*c[1]),('Lscalar',8*a[2],8*a[3]),('Dscalar',12*c[2],12*c[3])]
def gas_sum(T,h):
    state=gas(T)[:4+2*h]
    return tuple(sum(s[j] for s in state) for j in [1,2])
def pref(T,g):
    return 1/(2*pi**2*B('.938272')*T*(g*pi*pi/90).sqrt())
def kernel(T):
    return 4*30000**2*coeff(T,30000)+3*100000**2*coeff(T,100000)
def rate(T,h=1,L=0,q=0):
    g,s=gas_sum(T,h);al=alpha(T,h)
    a=al*kernel(T)+L*B('.013625')*1100**2*coeff(T,1100)
    r=2*B(3).log()
    u=54*(r-B('.75'))/6+16*(B(1)/4+3*(r-1+B(11)/96)/8)
    # Match the archived decimal zeta(3) input.
    a+=q*al**3*B('1.202056903')*T*T*u/(2*pi*pi)
    return pref(T,g+1)*a,s
def Fparts(T,h,L,q):
    r=2*B(3).log()
    u=54*(r-B('.75'))/6+16*(B(1)/4+3*(r-1+B(11)/96)/8)
    return (kernel(T),L*B('.013625')*1100**2*coeff(T,1100),q*B('1.202056903')*T*T*u/(2*pi*pi))
def mix(k,a):
    return a*k[0]+k[1]+a**3*k[2]
# For quadrature-free extrapolation from gas at the root endpoints:
# on 1000 to 5500 GeV d g_rho/d ln T < 100.
def cover(lo,hi,sgn,g0,t0,h,L,q):
    if sgn<0:
        assert hi<=t0 or hi is t0
        g=(g0-100*(B(t0)/lo).log()).max(B('107.75'))
        r=pref(lo,g)*mix(Fparts(hi,h,L,q),alpha(lo,h))
        done=r<1
    else:
        assert lo>=t0 or lo is t0
        g=(g0+100*(B(hi)/t0).log()).min(B('208.25'))
        r=pref(hi,g)*mix(Fparts(lo,h,L,q),alpha(hi,h))
        done=r>1
    if done:return 1
    assert hi-lo>B('0.00000001'), (lo,hi,r)
    a=(lo+hi)/2
    return cover(lo,a,sgn,g0,t0,h,L,q)+cover(a,hi,sgn,g0,t0,h,L,q)
def inside(lo,hi,h,L,q):
    c=7*alpha(lo,h)/(2*pi)
    x,y,w=Fparts(hi,h,L,q)
    dx=sum(n*m*m*coeff(lo,m,True) for m,n in [(30000,4),(100000,3)])
    dy=B('.013625')*1100**2*L*coeff(lo,1100,True)
    a,b=alpha(lo,h),alpha(hi,h)
    num=(lo/hi)**3*(b*dx+dy)+2*b**3*(lo/hi)**2*w-c*(a*x+3*a**3*w)
    assert num>0
    return num/mix((x,y,w),a)-1-100/(2*B('107.75'))

def main():
    z=B(30000)/5500;d=B(2).sqrt()
    gb=15/pi**4*z*z*(-z/d).exp()*(2+d*z)/(1-(-z).exp())
    gl=15/pi**4*B('1.1')**2*(pi**2/6)
    dg=16*gl+96*gb
    assert dg<100
    slope=z-B('3.5')-alpha(1000,1)*7/(2*pi)-dg/(2*B('107.75'))
    assert slope>1
    print('dg upper, heavy slope lower',dg.str(9),slope.str(9))
    lo=5500
    for hi in [6500,10000,20000,60000,150000,537000]:
        r=pref(hi,B('208.25'))*alpha(hi,0)*kernel(lo)
        assert r>1
        print('high T minimum',lo,hi,r.str(9))
        lo=hi
    t=10**10
    r=pref(t,B('107.75'))*alpha(t,1)*kernel(t)
    assert r<1
    print('formal high extrapolation upper',t,r.str(9))
    for h,L,q,T in [(1,0,0,'4968.2566'),(0,0,0,'4945.8164'),(1,1,0,'4196.2894'),(1,1,1,'4091.1877'),(1,1,3,'3807.5178')]:
        lo=B(T);hi=lo+B('.0001')
        a,sl=rate(lo,h,L,q)
        b,sh=rate(hi,h,L,q)
        print('hybrid L q low high signs',h,L,q,lo.str(11),hi.str(11),a.str(13),b.str(13))
        assert a<1 and b>1
        gs=sl.union(sh)
        print('gs deltaN',gs.str(11),(4*(B('10.75')/gs)**(B(4)/3)/7).str(10))
        if T=='4968.2566':
            for u,v in zip(gas(lo),gas(hi)):
                print(u[0],*[a.union(b).str(10) for a,b in zip(u[1:],v[1:])])
        if L:
            e=inside(lo,hi,h,L,q)
            print('minimum logarithmic slope in bracket',e.str(8))
            assert e>0
            left=cover(B(1000),lo,-1,1+gas_sum(lo,h)[0],lo,h,L,q)
            right=cover(hi,B(5500),1,1+gas_sum(hi,h)[0],hi,h,L,q)
            print('cells below and above',left,right)
if __name__=='__main__':main()
