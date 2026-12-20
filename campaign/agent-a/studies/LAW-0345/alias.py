"""Analytic alias witnesses in Q(sqrt(2)), followed by direct lag checks."""
from math import sin,pi,sqrt,fsum,comb
from sympy import Rational as Q, sqrt as root, expand, prod
r=root(2)
def iv(x):
    z=expand(x.xreplace({r:-r}))
    return expand(z/expand(x*z))
def atoms(power,c,rates):
    # (-4)^power times the product of the two powered sines, times sin(c*t)
    for j in range(power+1):
        for k in range(power+1):
            x=c+(power-2*j)+(power-2*k)*r/2
            sign=1 if x>0 else -1
            y=expand(x*x)
            d=(-1)**(j+k)*comb(power,j)*comb(power,k)
            yield sign*x,expand(sign*d*prod(y+s*s for s in rates))
def pretty(x):
    return f'{float(x):.13g}'
for p,c,rates,test in [(1,Q(1,2),[],1),(6,Q(1,64),[1,2],3)]:
    rows=list(atoms(p,c,rates))
    assert all(w>0 and d!=0 for w,d in rows)
    M=expand(sum(w*d for w,d in rows if d>0))
    assert M>0 and expand(sum(w*d for w,d in rows if d<0))==-M
    spectra=[[(w,sg*d) for w,d in rows if sg*d>0] for sg in [1,-1]]
    print('power',p,'carrier',c,'counts',*[len(z) for z in spectra],'common raw kinetic',M)
    X=[expand(sum(d for w,d in z)*iv(M)/2) for z in spectra]
    print('X',*map(pretty,X),'difference',pretty(X[0]-X[1]))
    assert expand(X[0]-X[1])!=0
    for s in rates+[test]:
        R=[expand(sum(w*d*iv(expand(w*w+s*s)) for w,d in z)*iv(M)) for z in spectra]
        print('s',s,'2W',*map(pretty,R),'difference',pretty(R[0]-R[1]))
        assert (expand(R[0]-R[1])==0)==(s in rates)
    spectra=[[(float(w),float(d)/float(M)) for w,d in z] for z in spectra]
    def diff(t):
        a,b=[fsum(d*sin(w*t) for w,d in z) for z in spectra]
        return a-b
    for h in [pi,pi*sqrt(2)]:
        err=max(abs(diff(h*n)) for n in range(1,129))
        print('step',pretty(h),'max error',format(err,'.1e'))
        assert err<1e-12
    print('mixed impulse difference',pretty(diff(pi*(sqrt(2)-1))))
