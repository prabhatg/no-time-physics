"""Physical-volume conditioning, exact shell profiles and inverse-volume counterchecks."""
from flint import arb as R,ctx
from pathlib import Path
from math import factorial,comb
ctx.prec=224
pi=R.pi()
def out(*args): print(*(x.str(13) if isinstance(x,R) else x for x in args))
def interval(l,h):
    assert l<h
    return l.union(h)
# Flat reference. Set a=x^2. Positive Darboux sums for the nested past-cone integral.
def volume(z,N=8192):
    dx=1/(1+z).sqrt()/N
    lo=hi=left=right=R(0)
    def f(x):return 2/(R('.3')+R('.7')*x**6).sqrt()
    b=dx*N
    fb=f(b)
    for j in range(N-1,-1,-1):
        a=dx*j
        fa=f(a)
        right+=fa*dx
        lo+=a**8*fb*left**3
        hi+=b**8*fa*right**3
        left+=fb*dx
        b,fb=a,fa
    return interval(lo,hi)*dx*4*pi/3
raw=[tuple(map(R,l.split())) for l in Path('bao.dat').read_text().splitlines() if l and not l.startswith('#')]
V0=volume(R(0),32768)
conv=1/(3*V0.sqrt())
out('V0, coefficient',V0,conv)
rate=R('.0001')
out('q jump defect in H units, TV lower',3/(2*rate),(1-(-4*rate).exp())/2)
# Normalize the pinned Skellam distribution with a geometric tail.
def weights(r):
    t=[r**(2*i)/factorial(i)**2 for i in range(25)]
    ratio=r*r/25**2
    assert ratio<1
    S=sum(t)+R(0,1)*t[-1]*ratio/(1-ratio)
    M=sum(i*a for i,a in enumerate(t))+R(0,1)*t[-1]*ratio*(25/(1-ratio)+ratio/(1-ratio)**2)
    return S,M/S
r=R('.1')
S,m=weights(r)
out('normalization, conditional mean pairs, endpoint probability',S,m,S*(-2*r).exp())
out('variance retained, unconditional variance if matched, J/A',m/r,r/m,1/(2*m).sqrt())
for frac in ['.1','.5','1','2','5']:
    a=r*R(frac)
    out('volume multiplier, bridge retention',frac,weights(a)[1]/a)
f=[]; b=[]; lo=[]; hi=[]
for z,_,_,d,e,_ in raw:
    f.append(volume(z,32768)/V0)
    b.append(R('.3')*(1+z)**3+R('.7'))
    lo.append(d-3*e)
    hi.append(d+3*e)
    assert lo[-1]*b[-1].sqrt()<R('29.5')<hi[-1]*b[-1].sqrt()
    out('z, f, b, ruler range if null',z,f[-1],b[-1],lo[-1]*b[-1].sqrt(),hi[-1]*b[-1].sqrt())
cells=[a-bb for a,bb in zip([R(1)]+f,f+[R(0)])]
assert all(p>0 for p in cells)
# Gaussian control using the original bound and the conditioned normalization.
def gaussian(A):
    q=[1/x-1 for x in f]
    K=R(1)
    for i in range(1,6):
        K*=((hi[0]/lo[i])**2-(lo[0]/hi[i])**2)/(2*pi*(q[i]-q[i-1])).sqrt()
    moments=[R(1),(2/pi).sqrt()]
    for i in range(2,6):moments.append((i-1)*moments[-2])
    return K*sum(comb(5,i)*(b[0]/A)**(5-i)*q[0].sqrt()**i*moments[i] for i in range(6))
N=8
for C in (1,4):
    A=conv*96*pi**2/C
    J=A/(2*m).sqrt()
    out('C, A, jump, unit-jump required mean, original Gaussian upper',C,A,J,A*A/2,gaussian(A))
    assert gaussian(A)<R('.0014')
    # A negative residual kills positivity. With both zero and positive
    # residuals the allowed scale intervals are disjoint.
    assert all(bb-J/x<0 for bb,x in zip(b,f))
    for i in range(6):
        for j in range(6):
            assert lo[i]**2*(b[i]+J/f[i])>hi[j]**2*b[j]
    # Even max first residual vs min last is too steep for every K<=N.
    qmin=(b[-1]+J/f[-1])/(b[0]+N*J/f[0])
    qmax=(hi[0]/lo[-1])**2
    out('minimum steep ratio, largest accepted',qmin,qmax)
    assert qmin>qmax
# Polynomial convolution: two independent occupancy vectors, sum squared multinomial probabilities.
c=[R(1)]+[R(0)]*N
for P in cells:
    c=[sum(c[k-i]*P**(2*i)/factorial(i)**2 for i in range(k+1)) for k in range(N+1)]
passfrac=tot=R(0)
for k in range(N+1):
    pk=r**(2*k)/factorial(k)**2/S
    ok=c[k]*factorial(k)**2
    if k==1:assert ok.overlaps(sum(x*x for x in cells))
    out('pairs, conditional prob, box pass given pairs',k,pk,ok)
    passfrac+=pk*ok
    tot+=pk
rem=r**(2*N+2)/factorial(N+1)**2/S/(1-r*r/(N+2)**2)
assert (1-tot).overlaps(R(0,1)*rem)
out('tail cap, conditional pass lower and upper',rem,passfrac,passfrac+rem)
out('pin AND pass lower',passfrac*S*(-2*r).exp())
assert passfrac>R('.95')
# Unbounded pair source with an independent homogeneous DC mode
p=R('.01')
out('global-mode rival: jump/A, empty lower, conditional excess kurtosis at half volume',1/(2*p).sqrt(),(-p).exp(),2/p)
# Bounded jump bound for the *empty* branch. It says nothing about cancellations.
for C in (1,4):
    A=conv*96*pi**2/C
    out('C, upper on empty probability for |J|<=1 by S>=1+r^2',C,1/(1+(A*A/2)**2))
