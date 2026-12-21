"""Conditional one-loop heat-kernel and stochastic bridge checks, outward intervals."""
from flint import arb as R,ctx
from pathlib import Path
from math import comb
ctx.prec=192
pi=R.pi()
def out(*xs):print(*[x.str(12) if isinstance(x,R) else x for x in xs])
def interval(l,h):
    assert l<h
    return l.union(h)
def cutoff(t):
    if not t:return R(1)
    x=R(t)**2
    return (-x).exp()-x*(-(-x).ei())
for t in ['.001','.1','1','2','5']:
    out("mass/cutoff and Wilson weight",t,cutoff(t))
C=1+3*cutoff('1')
out("3 threshold partners C, spacing^2/G",C,C/(12*pi))
for n in [0,3]:
    for xi in [R(0),R(1)/6]:
        c=1+n-24*xi
        out("sterile xi C",n,xi,c)
        if xi.contains(R(1)/6):assert c.contains(n-3)
        else:assert c.contains(1+n)
for q in [R('.5'),R(1),R('1.5')]:
    out("ghost exponent, conformal with singlets",q,24*(1-q))
for a in ['.01','.02']:
    c=96*pi*pi/R(a)
    out('alpha required C,length,unit-SM mark',a,c,(8*pi/R(a)).sqrt(),1/c)
    for s in [1,4]:
        out('extra unit scalars',s,(c-s).ceil())
out('number phase floor for mean count 1e6',(R(1)/(4+R('1e-6'))).sqrt())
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
V0=volume(R(0))
conv=1/(3*V0.sqrt())
out('V0 H0^4, A/alpha',V0,conv)
q0=R(0)
d=raw[0][3]
sd=raw[0][4]
K=R(1)
for i,(z,_,_,D,S,_) in enumerate(raw):
    V=volume(z)
    q=V0/V-1
    dq=q-q0
    b=R('.3')*(1+z)**3+R('.7')
    assert dq>0
    if i==0:
        q1,b1=q,b
    else:
        width=((d+3*sd)/(D-3*S))**2-((d-3*sd)/(D+3*S))**2
        K*=width/(2*pi*dq).sqrt()
    out('z, volume, q, mean E2',z,V,q,b)
    q0=q
out('transition coefficient',K)
def bound(A):
    # first point W=max(0,b1/A + sqrt(q1) Z); W<= b1/A + sqrt(q1) |Z|.
    moments=[R(1),(2/pi).sqrt()]
    for i in range(2,6):moments.append((i-1)*moments[-2])
    m=sum(comb(5,i)*(b1/A)**(5-i)*q1.sqrt()**i*moments[i] for i in range(6))
    return K*m
for label,L in [('SM',1/(12*pi)),('SM+3',4/(12*pi)),('Planck',R(1)),('100 equal contributors',100/(12*pi)),('tuned',8*pi/R('.02'))]:
    alpha=8*pi/L
    out(label,'L2/G, length/lP, density G^2, alpha, A, ratio to .02',L,L.sqrt(),1/L**2,alpha,conv*alpha,alpha/R('.02'))
    a=conv*alpha
    out('six-box upper before cap, half-prefactor upper',bound(a),bound(a/2))
    out('first P(E²≤0)',(-b1/(a*(2*q1).sqrt())).erf()/2+R('.5'))
    if label!='tuned':assert alpha>R('.2')
    if label in ("SM","SM+3"):assert bound(a)<R(".0014")
out('entropy length comparison SM', (118*12*pi).sqrt())
out('reference difference A=.07031 to alpha',R('.07031')/conv)
