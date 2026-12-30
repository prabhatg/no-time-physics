"""Tridiagonal variational test of a spatial harmonic, no Gaussian shape used in the bound."""
from slitcheck import ETA,ALT,extract
def floor(l,n):
    # test positivity of a lower Schur complement at candidate e<=0
    assert (n+1)**2>l
    lo,hi=-l,0.
    for _ in range(58):
        e=(lo+hi)/2
        piv=-e
        for j in range(1,n+1):
            piv=j*j-e-(.5 if j==1 else .25)*l*l/piv
            if piv<=0:break
        if piv>l*l/(4*((n+1)**2-l)):lo=e
        else:hi=e
    return lo-1e-11
def bound(x,n,invert):
    def f(l):
        e=floor(l,n)
        return -(l*x+e) if invert else (x-e)/l
    a,b=.0001,36.
    for _ in range(53):
        l,h=(2*a+b)/3,(a+2*b)/3
        if f(l)<f(h):b=h
        else:a=l
    l=(a+b)/2
    return (-1 if invert else 1)*f(l),l
def checked(x,invert=False):
    t,l=bound(x,14,invert)
    u,_=bound(x,24,invert)
    assert abs(t-u)<1e-8
    return t,l
print('eta n V Vceiling trial_lambda phase_F_floor phase_F_thermal n_max nominal and V minus bar')
for eta in ETA,ALT:
    for n,v,d,_ in extract():
        a=1+2*n
        upper,l=checked(1/(16*eta**2*a))
        f,_=checked(v,True)
        g,_=checked(v-d,True)
        assert f>=v*v/(4*(1-v*v))-1e-8
        print(*('%.7g'%x for x in (eta,n,v,upper,l,64*eta**4*f,4*eta**2/a,(1/(16*eta**2*f)-1)/2,(1/(16*eta**2*g)-1)/2)))
