from fractions import Fraction as Q
from math import comb
from flint import arb as A, ctx
import csv,sys
ctx.prec=640
def a(x):return A(x.numerator)/x.denominator if isinstance(x,Q) else A(x)
def show(x):return "%.10g"%float(x)
def P(t):return t/3+4*t*t/15
def W(t):return 1-6*t/5+6*t*t/7-t**3/3+3*t**4/55
def gap(t):
    h=[comb(4,k)*(-t)**k for k in range(5)]
    return Q(1,10)-sum(12*b*e/((2*m+2)*(2*m+3)*(2*k+2*m+4)*(2*k+2*m+5))
                          for k,b in enumerate(h) for m,e in enumerate(h))/W(t)**2
def tail(D,sig):
    # Alternating Bessel series and independent Arb Bessel evaluation
    x=a(D*sig).sqrt()
    f=2*x*x.bessel_j(1)/a(sig)
    term=total=D
    for j in range(1,22):
        term= -term*D*sig/(4*j*(j+1))
        total+=term
    assert f>a(total) and f<a(total-term)
    return f
def read(d,j):
    t=j*d*d/4
    h=d*d/2
    V=P(t)-h/12
    M=1-2*t/3+t*t/5
    means=[1/(2*(1-t))]+[tail(M+n*V,d*d)/(2*a(1-t)) for n in (0,1,4)]
    assert all(0<b<1 for b in means)
    # blind analyzer losses included, all attempts are in the denominator
    for b in means:
        y=a(b) if isinstance(b,Q) else b
        p=(1+y)/2
        assert abs((p*A('.8')-(1-p)*A('.6')+p*A('.6')-(1-p)*A('.8'))/2-A('.7')*y)<A('1e-45')
    return t,V,M,gap(t),means
def delta(z,i):return z[1][i]-z[0][i]
def shots(N,d):
    # pi>3. m is a conservative integer lower gate, >= 1/2 of a
    # lower bound on mean size up to flooring, HE radius based on m.
    m=int(N*10000*3*d**4*Q(3,4)**4/48)
    assert m>=32
    ec=2/A(m//2).sqrt()
    et=ec*525/4
    em=40/(7*A(N).sqrt())
    direct=2*em
    ev=32*(em+direct)/7
    return m,et,direct,ev
def bound(num,den,e1,e2):
    assert num==den and den>0
    if a(den)<=e2:return 'open'
    z=(e1+e2)/(a(den)-e2)
    assert z<A('.01') or z>A('.01')
    return show(z)
def attacks():
    for i in range(1,5):
        d=Q(1,2**i)
        big,small=([read(w,j) for j in (1,3)] for w in (d,d/2))
        lo,hi=big
        for j,(t,v,m,g,b) in zip([1,3],big):
            assert abs(b[1].mid()-b[2].mid())>0
            print('record d,j,t,V,M,deficit,direct,neutral,q,2q',d,j,*map(show,[t,v,m,g,*b]))
        t,v,m,g,b=hi
        dv=delta(big,1)
        dt=delta(big,0)
        assert P(t)-P(lo[0])==dv
        assert v-4*small[1][1]==t*t/5
        assert 16*delta(small,1)-dv==dt
        naive=lambda z:Q(175,4)*delta(z,3)/(z[1][1]/z[1][2]-z[0][1]/z[0][2])
        # flip the x polarization at the midpoint on both settings
        # Var(min(x,d-x))=d²/48. The second component is unchanged.
        flip=dv-dt/4
        drift=dv-d*d/48
        # hidden constant increase in high setting has no effect on the nested estimate
        assert v-d*d/48-4*(small[1][1]-d*d/192)==t*t/5
        directblind=a(Q(175,4)*delta(big,3))/((b[2]/b[1]-1)-(lo[4][2]/lo[4][1]-1))
        print('K d, naive, extrapolated, finite-tail naive, H drift, flip, full-record upper',d,
               *map(show,[naive(big),(4*naive(small)-naive(big))/3,directblind,dv/drift,dv/flip,
                           (4*Q(3,4)+12*Q(3,4)**2*d*d)/(4*Q(3,4)+12*Q(3,4)**2*d*d-Q(1,2))]))
        # Same normalized fields with K/2 and a second hidden copy
        for j in [1,3]:
            s=Q(j,4)
            for x in (Q(0),d/2,d):
                f=4*s-Q(1,2)+12*s*s*x*x
                assert (f+1+f)/2==4*s+12*s*s*x*x
        # geometry only visibility attack at high s from low s
        loss=((1-t)/(1-lo[0]))**4
        print('high-from-low minimum retention, direct mean separation',show(loss),show(b[0]-lo[4][0]))
        print('aperture d, min radius, energy contrast at min area, area per unit-energy shot at 1%, radius',
              d,*map(show,[d/2,2*A.pi()*a(d)**3/4/A(2).sqrt(),50*A(2).sqrt()/a(d),
                           (50*A(2).sqrt()/a(d)/A.pi()).sqrt()]))
def rows():
    yield ['log10N','d','count_min','half_count_min','order','direct','order_two_width','direct_two_width','leading_cancel']
    for i in range(1,5):
        d=Q(1,2**i)
        big,small=([read(w,j) for j in (1,3)] for w in (d,d/2))
        lo,hi=big
        t,v=hi[:2]
        for log in (6,9,12,15,18):
            N=10**log
            m,ec,ea,ev=shots(N,d)
            mh,eh,eb,ew=shots(N,d/2)
            single=lambda e:bound(P(t)-P(lo[0]),delta(big,1),14*e/15,2*ev)
            nested=lambda e:bound(t*t/5,v-4*small[1][1],e/10,ev+4*ew)
            leading=bound(delta(big,0),16*delta(small,1)-delta(big,1),2*ec,32*ew+2*ev)
            yield [log,str(d),m,mh,single(ec),single(ea),nested(ec),nested(ea),leading]
if __name__=='__main__':
    if len(sys.argv)>1:csv.writer(sys.stdout,lineterminator='\n').writerows(rows())
    else:attacks()
