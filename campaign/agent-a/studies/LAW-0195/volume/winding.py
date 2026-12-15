"""Independent direct sum with bounded ultraviolet remainder for winding comparison."""
from flint import arb as R,ctx
ctx.prec=132
m=R(39)/20
kappa=(1-m*m/4).sqrt()
theta=(m/2).asin()
goal=theta/(2*R.pi()*m*kappa)
slope=goal*(1/(2*kappa*theta)-1/m+m/(4*kappa*kappa))
assert slope>0
K=32768

def control(k,d):
    l=2*R.pi()*k
    p=R(d)/(2*k)
    gamma=(1+4*p*p/(m*m)).sqrt()
    pred=(-1)**(d+1)*(-gamma*kappa*l).exp()/(2*m*kappa*slope)
    lshift=pred-abs(pred)/1000
    hshift=pred+abs(pred)/1000
    lo=m+lshift
    hi=m+hshift
    assert l*kappa>10 and 0<lo<hi<2 and 4*p*p+hi*hi<9
    assert p*p*100<121 and K/k>4
    r=R(d%2)/2
    start=K+1+r
    lsum=hsum=R(0)
    for j in range(K+1):
        q=(j+r)/k
        a=(1+(q+p)**2).sqrt()
        b=(1+(q-p)*(q-p)).sqrt()
        D=(a+b)**2-4*p*p
        u=(a+b)/(a*b)
        if j==0 and d%2==0:u/=2
        lsum+=u/(D-lo*lo)
        hsum+=u/(D-hi*hi)
    tail=R(3).zeta(start)*k**3/2
    err=3*R(5).zeta(start)*k**5
    assert (lsum+tail+err)/l<goal<(hsum+tail-err)/l
    def pp(x):
        a=int((10**16*x).floor().unique_fmpz())
        assert a<10**16*x<a+1
        return a
    print(k,d,pp(lshift),pp(hshift)+1)
    return lo,hi

print('k d invariant_drift_lower_1e16 invariant_drift_upper_1e16')
for k in (8,10):
    r,s=control(k,0)
    a,b=control(k,2*k)
    control(k,2*k+1)
    t=R(8).sqrt()
    scorelo=(t-(b*b+4).sqrt())/(t-(r*r+4).sqrt())
    scorehi=(t-(a*a+4).sqrt())/(t-(s*s+4).sqrt())
    assert scorelo*100>99 and scorehi*100<101
print('both localized even scores within 1%, all six winding drifts within 0.1%')
