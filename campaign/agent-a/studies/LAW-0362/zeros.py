"""Argument principle on the physical sheet of the minimal four-dimensional symbol."""
from flint import arb as R,acb as C,arb_poly as P,acb_poly as Q,ctx
ctx.prec=224
pi=R.pi()
scale=4*(pi/24).sqrt()
r0=R(1)/1000
outer=R(128)
N=160
# F/a = sum (B_n + D_n log z) z^n
B=[R(0),R(6).sqrt()/4]
D=[R(0),R(0)]
coef=[]
for n in range(N+2):
    k=(R(2)+R(n)/2).gamma()/R(n+1).gamma()/R(n+3).gamma()
    coef.append(k)
    if n>=N: continue
    d=R(n+1).digamma()+R(n+3).digamma()-(R(2)+R(n)/2).digamma()/2
    m=k/scale**(n+2)
    D.append(m)
    B.append(-m*(d+scale.log()))
# Each parity tail ratio of the monomial coefficients at |u|<=90.
q=R(90)**2/(2*(N+1)*(N+2)*(N+3))
tail=sum(coef[n]*R(90)**(n+2)*((n+1+14)/(1-q)+2*q/(1-q)**2) for n in (N,N+1))
assert outer/scale<90 and (scale/r0).log()+pi<14 and tail<R('1e-60')
assert 8*pi/((pi/8).sin()**6*outer**2)<1
B,D=P(B),P(D)
A,E=Q(B),Q(D)
def val(z):
    z=C(z)
    return A(z)+z.log()*E(z)
def newton(z):
    z=C(z)
    for _ in range(14):
        z=(z-val(z)/(A.derivative()(z)+E.derivative()(z)*z.log()+E(z)/z)).mid()
    return z
# Real interval shift before evaluation avoids cancellation. Include both endpoints.
err=R(0,'1e-60')
pad=C(err,err)
def chart(x):
    for i,t in enumerate([x.real,x.imag,-x.real,-x.imag]):
        if t>0:return i
def sample(a,b,depth,out):
    m=(a+b)/2
    h=abs(b-a)/2
    var=P([-m,1])
    u=R(0,h.upper())
    rect=C(B(var)(u))+C((m+u).log(),pi)*D(var)(u)+pad
    j=chart(rect)
    if j is None:
        assert depth<25,(m,rect)
        sample(a,m,depth+1,out)
        sample(m,b,depth+1,out)
    else:
        out.append((float(a),float(b),j))
def tree(a,b,depth,out):
    m=(a+b)/2
    h=(b-a)/2
    var=Q([m,1])
    u=C(R(0,abs(h.real).upper()),R(0,abs(h.imag).upper()))
    rect=A(var)(u)+(m+u).log()*E(var)(u)+pad
    j=chart(rect)
    if j is None:
        assert depth<20
        tree(a,m,depth+1,out)
        tree(m,b,depth+1,out)
    else:out.append(j)
def turns(charts):
    distinct=[v for i,v in enumerate(charts) if i==0 or v!=charts[i-1]]
    delta=[(b-a+2)%4-2 for a,b in zip(distinct,distinct[1:])]
    assert -2 not in delta
    print('charts',distinct,'quarter turns',sum(delta))
    return sum(delta)
if __name__=='__main__':
    print('series terms',N,'tail <1e-60, exterior bound',float(8*pi/(pi/8).sin()**6/outer**2))
    print('numerical center',newton(C(-25,4)).str(18))
    pieces=[]
    sample(outer,r0,0,pieces)
    print('lip segments',len(pieces))
    assert (val(-outer)+pad).real>0 and (val(-r0)+pad).real<0
    k=turns([0]+[j for a,b,j in pieces]+[2])
    assert k==6
    # Positive outer edge traversed CCW. Clockwise inner circle has winding -1.
    print('off-cut count',(2*k-4)//4)
    center=C('-25.38404131','3.795224817')
    for eps in ['1e-6','1e-8']:
        corners=[center+C(i,j)*R(eps) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
        out=[]
        for a,b in zip(corners,corners[1:]+corners[:1]):tree(a,b,0,out)
        print('square half-side, segments',eps,len(out))
        assert turns(out+[out[0]])==4
    # Generalized path control F3^2=a^2 z^2(z+3b)/(z+b)^3
    # M3=(3/2)b log 3. Only zero off the cuts after continuation to z=0 is simple there.
    a=4/R(6).sqrt()
    b=a*R(3).sqrt()
    print('b, M3, entire moment',*(x.str(11) for x in [b,3*b*R(3).log()/2,a*R.const_euler().exp()]))
    # Static potential for the generalized free scalar control, excluding contact.
    import math
    from scipy.integrate import quad
    def band(angle,r):
        t=float(b)*(1+2*math.sin(angle)**2)
        return -8*float(b)**2*math.sin(angle)**4*math.exp(-r*math.sqrt(t))/(math.pi*float(a)*t)
    for r in [0,.1,1,2,5]:
        q=quad(band,0,math.pi/2,args=(r,),epsabs=1e-13,epsrel=1e-13)[0]
        assert -math.exp(-r*math.sqrt(float(b)))-1e-12<=q<=-math.exp(-r*math.sqrt(3*float(b)))+1e-12
        print('r/L, static ratio',r,round(1+q,10))
