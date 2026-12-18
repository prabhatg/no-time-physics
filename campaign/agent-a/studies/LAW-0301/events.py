"""Interval enclosures for count, time and transverse registers."""
from flint import arb as A,ctx
ctx.prec=192
K=8*A.pi()/3
def emit(*a):
    print(*(v.str(10) if isinstance(v,A) else v for v in a))
for m in [1,8,11,16,17,24]:
    M=A(m);q=(-M).exp();p=1-q
    R=M*q/p
    alpha=K*R.sqrt()
    assert (alpha<A('.14162'))==(m>=11) and (alpha<A('.00803'))==(m>=17)
    emit('M mean-alpha response-alpha chi',m,alpha,K/R.sqrt(),R)
    w=q;h=A(0)
    for i in range(1,257):
        w*=M/i
        h+=w/i
    # Tail after 256, upper ratio 24/257
    h=(h+A(0,w.upper()/(1-A(24)/257)))/p
    rho=(q-h)/(q+h)
    emit('half variance, time & transverse correlation, failure',h/4,rho,q)
    for e in [A('0.01'),A('0.1')]:
        response=(q-(-M*(1+e)).exp())/(p*e)
        floor=K*(M*e**2/((M*e**2).exp()-1)).sqrt()
        assert alpha>=floor*response
        emit('frozen fractional slope, noise floor for unit slope',response,floor)
for target in [A('.14162'),A('.00803')]:
    emit('required r above',(K/target)**2)
for rate in [4096,2**21]:
    emit('rate, alpha floor',rate,K/A(rate).sqrt())
    for l in (1,8,128,4096):
        x=A(l)
        b=1-(-x).exp()
        var=2*b+x/rate
        emit('length, time correlation, transverse correlation',l,-b*b/var,0)
        # L1 spatial sections with heights 1..L, common base, second apex L ticks later
        v=w=c=0
        for j in range(l):
            k=4*j*j+2 if j else 1
            a=A(l-j);t=1-(-a).exp()
            v+=k*(l-j)
            w+=k*(2*t+a/rate)
            c+=k*((1+(-x).exp())*t+a/rate)
        assert v==l*l*(l*l+2)//3
        emit('cone alpha, regression',K*(w/v).sqrt(),c/w)
# If a cell is retained and both halves are occupied, two normalized readings sum to a constant.
for m in [8,11,17]:
    # Continuous iid nonconstant positive event marks cannot exactly replicate the fixed total.
    keep=(1-(-A(m)/2).exp())**2
    emit('both halves populated, time or space',m,keep)
