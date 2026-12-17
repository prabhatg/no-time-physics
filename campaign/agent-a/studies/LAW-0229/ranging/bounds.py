from flint import arb as B, ctx
from z3 import Reals, Solver, sat, unsat, Q
ctx.prec=180
one=B(1)
pi=B.pi()
def fmt(*seq):
    return ' '.join('%.10g'%float(a) for a in seq)

# From the analytic complex-envelope error of LAW-0228. The first
# and last tips are both at least 399 after pulse center.
for K in [1,2,4]:
    k=B(K)/2
    a=(4+k*k).sqrt()
    F=abs(3*pi**4*a.sin()/(a*(a*a-pi*pi)*(a*a-4*pi*pi)))
    A=B(3)/2
    b=A/(2*a)
    d=b+(A-1+B(2)/5)*(1/(a-k)+1/(a+k))
    u=B(399)
    err=B('.75')*(d+1)*(A+1)*u**(A+1)/(F*(u-1-b)**(A+2))
    print('K, complex error, max endpoint phase difference',K,fmt(err,2*err.asin()))
    assert 2*err.asin()<B('.2')

def h(z):return z*z*(3-z)/(1+z)
def gap(z):return (1-z)/z.sqrt()
def invert(y):
    assert 0<y<1
    l=B(0)
    u=one
    for _ in range(105):
        m=(l+u)/2
        if h(m)<y:l=m
        elif h(m)>y:u=m
        else:
            b=B('1e-28')
            assert h(m-b)<y<h(m+b)
            l,u=m-b,m+b
            break
    return gap(u),gap(l)
z=(3-B(5).sqrt())/2
J=h(z)
print('normalized overlap, gap',fmt(J,gap(z)))
assert J>one/4 and (gap(z)-1).contains(0)
phase=B('.20')/(32*pi)
print('Each row: exponent, epsilon, time-relative, chord-relative, A factor, K factor, M relative, c relative')
for n in [6,9,12]:
    lam=B(10)**n
    e=(12*B(480).log()/lam).sqrt()
    r=(1+e)/(1-e)
    Dt=r**(one/4)
    Glo=invert(J*r)[0]/Dt
    Ghi=invert(J/r)[1]*Dt
    # A true setting and any fitted candidate both explain the counts
    # within the same Poisson confidence events. Include bias both ways.
    a=(1+phase)/(1-phase)*Dt**2
    lmin=invert(J*r*r)[0]/Dt**2
    lmax=invert(J/(r*r))[1]*Dt**2
    k=max(lmax,1/lmin)
    def W(t):return (B(t)/a**2,B(t)*a**2)
    def X(t):return (B(t)/k**2,B(t)*k**2)
    u,v=W(17)
    p,q=W(32)
    X1,X2,X4=X(1),X(4),X(16)
    smin=(p-v)/(X4[1]-X1[0])
    smax=(q-u)/(X4[0]-X1[1])
    assert smin>0 and u>smax*X1[1]
    mmin=(u-smax*X1[1]).sqrt()/4
    mmax=(v-smin*X1[0]).sqrt()/4
    M=max(1-mmin,mmax-1)
    C=max(1-smin.sqrt(),smax.sqrt()-1)
    print(n,fmt(e,Dt-1,max(1-Glo,Ghi-1),a,k,M,C))
    # Simultaneous confidence enclosure of the held-out residual.
    low=(X2[0]-X1[1])/(X4[1]-X1[1])
    high=(X2[1]-X1[0])/(X4[0]-X1[0])
    assert 0<low<high<1
    for name,middle in [('affine','20'),('curved','19.28')]:
        lo,hi=W(middle)
        bot=lo-(v+(q-v)*high)
        top=hi-(u+(p-u)*low)
        print(name,'possible residuals',fmt(bot,top),'classified',bool(top<B('-.36') or bot>B('-.36')))
        if n==12:
            assert Dt-1<B('.001') and max(1-Glo,Ghi-1)<B('.001')
            assert M<B('.01') and C<B('.02')
            if name=='curved':assert top<B('-.36')
            else:assert bot>B('-.36')
# Controls and exact eliminations
b,s,t,d,l=Reals('gapSq speedSq curvature timeScale density')
def check(name,expected,*expr):
    solver=Solver()
    solver.add(*expr)
    result=solver.check()
    assert result==expected
    print(name,result)
    if result==sat:print('witness',*(str(v)+'='+str(solver.model()[v]) for v in (b,s,t,d,l) if solver.model()[v] is not None))
check('one frequency cannot identify velocity',sat,b>0,s==4,b+s==17)
check('two distinct k fix affine law',unsat,b+s==17,b+16*s==32,(b-16)**2+(s-1)**2>0)
check('curved alias',sat,b>0,s>0,t==Q(1,50),b+s+t==17,b+16*s+256*t==32,b+4*s+16*t==Q(482,25))
check('third observation excludes curvature in this family',unsat,b+s+t==17,b+16*s+256*t==32,b+4*s+16*t==20,t!=0)
check('density-scale alias',sat,d==2,l>0,l*d**4==1)
check('sixteen versus fifteen',sat,d>0,16*d==15,d!=1)
