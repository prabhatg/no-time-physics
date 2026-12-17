"""Validated Taylor transport in orbital angle on a half-cycle. No numerical ODE input."""
from flint import arb as A, arb_series as S,ctx
ctx.prec=144
ctx.cap=16
one=A(1);zero=A(0)
def jets(x,e,k,n):
    p=1+e.sqrt()*S([x,1]).cos()
    w=p**A('-.75')
    b=-w*(k*k+p.sqrt()*(7*p-3)/4)
    # solutions of F'=B F about identity. Rows 0 and 1 mix with w,b respectively.
    coeff=[(one,zero,zero,one)]
    for j in range(n):
        a,c,d,g=zero,zero,zero,zero
        for i in range(j+1):
            l,r,s,t=coeff[j-i]; W=w[i]; B=b[i]
            a+=W*s;c+=W*t;d+=B*l;g+=B*r
        coeff.append(tuple(v/(j+1) for v in (a,c,d,g)))
    return coeff,w,b
def integrate(e,k,steps=40,n=12):
    h=A.pi()/steps
    a,b,c,d,T=one,zero,zero,one,zero
    for j in range(steps):
        x=j*h
        F,w,_=jets(x,e,k,n-1)
        B,v,g=jets(x+A('0.5 +/- 0.5')*h,e,k,n)
        # interval scalar upper bound for max norm of arbitrary partial step
        cap=((abs(v[0])+abs(g[0]))*h).exp()
        T+=h*v[0]
        L=[A(0,h**n*cap*(abs(B[n][i])+abs(B[n][i^1]))) for i in range(4)]
        for i in range(n):
            for l in range(4): L[l]+=F[i][l]*h**i
        i,j,r,s=L
        a,b,c,d=i*a+j*c,i*b+j*d,r*a+s*c,r*b+s*d
    assert (a*d-b*c).contains(1)
    return 1+2*b*c,2*b*d,2*a*c,2*T
def show(tag,*x):print(tag,*[v.str(10) for v in x])
if __name__=='__main__':
    for de,dk in [('0','0'),('.0001','.0001'),('.001','.001')]:
        e=A('.5',de);k=A('.35',dk)
        a,b,c,t=integrate(e,k)
        show('e k trace b c period',e,k,2*a,b,c,t)
    e=A('.5','.0005');k=A('.35','.0005')
    a,b,c,T=integrate(e,k)
    show('box lower a b c Tupper',a.lower(),b.lower(),c.lower(),T.upper())
    assert a>A('1.48') and b>A('.24') and c>A('4.97') and T<A('8.02')
    err=A('.02')
    assert a-err+4*(b-err)>A('2.3') and c-err+4*(a-err)>4*A('2.3')
    # H/m, local drag and one-cycle comparison in units of the frozen dimensionless time
    G=A('1555848.307');M=A('2.435e18'); f=(M*A('.938272')).sqrt()
    m=A(32).sqrt()*G**2/f; h=G**2/(A(3).sqrt()*M*m)
    assert 12*h<A('1e-9')
    # maximum log norm <1.04 before stretching time. A Duhamel overestimate.
    Cmax=A('1.709').sqrt()*(7*A('1.709')-3)/4+A('.351')**2
    assert Cmax<A('3.06')
    # min 7u^6/4-3u²/4 = -1/(2 sqrt(7))
    assert A('3.06')-1<2*A('1.04')
    eps=A('2e-7')
    action=eps*T*(A('1.05')*T).exp()
    show('H/m maxC matrixError',h,Cmax,action)
    assert action<A('.01')
    # slow drift persists for 50 returns from the interior
    assert 50*9*A('2e-9')<A('.0001')
    # Complete initial momentum shell with the volume diluted at most by a factor .999
    phase=A('.999')*(m/G)**4*A('.349')**2*A('.0006')/(2*A.pi()**2)
    show('phase',phase)
    for n in [20,24,40,48,50]:
        s=A('2.3')**n/2
        lower=phase*(s*s/4-A('.5'))
        both=phase*(s/2-1)
        show('cycles vacuumOut arbitrarySum',A(n),lower,both)
        if n==24:assert lower>1
        if n==48:assert both>2
