"""From stationary finite amplitudes to overlap geometry. Python standard library."""
from cmath import exp, phase
from math import sqrt,acosh,pi,fsum,cos
from random import Random
from itertools import combinations
from statistics import NormalDist
def packet(z,m):
    # Directed junction ladder. Final probability of no exit kept separately.
    v=1+0j
    out=[]
    for _ in range(m):
        out.append(v*sqrt(1-abs(z)**2))
        v*=z
    assert abs(sum(abs(x)**2 for x in out)+abs(v)**2-1)<1e-12
    return out,abs(v)**2
def gram(coords):
    return [[sqrt((1-abs(a)**2)*(1-abs(b)**2))/(1-a.conjugate()*b) for b in coords] for a in coords]
def det(x):
    if not x:return 1
    return sum((-1)**j*e*det([r[:j]+r[j+1:] for r in x[1:]]) for j,e in enumerate(x[0]))
def stats(g,i,j,k):
    p,q,r=g[i][j],g[j][k],g[k][i]
    a,b,c=abs(p)**2,abs(q)**2,abs(r)**2
    return a,b,c,p*q*r
def predict(a,b,c):
    return (a*b+b*c+a*c-a*b*c)/2
def root(g,i=0):
    return [[1-g[u][i]*g[i][v]/g[u][v] for v in range(len(g))] for u in range(len(g))]
def consistency(g):
    h=root(g)
    return max(abs(h[i][j]*h[j][k]-h[j][j]*h[i][k]) for i in range(len(g)) for j in range(len(g)) for k in range(len(g)))
def triangular(g):
    return max(abs(t.real-predict(a,b,c)) for a,b,c,t in (stats(g,*ix) for ix in combinations(range(len(g)),3)))
def dist(a):
    return 2*acosh(max(1,1/sqrt(a)))
def test():
    rng=Random(500)
    trials=0
    for n in range(3,7):
        for _ in range(35):
            nodes=[.84*sqrt(rng.random())*exp(2j*pi*rng.random()) for i in range(n)]
            g=gram(nodes)
            a,b,c,t=stats(g,0,1,2)
            assert dist(a)<=dist(b)+dist(c)+1e-10
            assert triangular(g)<1e-11 and consistency(g)<1e-11
            h=root(g)
            anchor=max(range(n),key=lambda i:h[i][i].real)
            y=[x/sqrt(h[anchor][anchor].real) for x in h[anchor]]
            f=gram(y)
            for i in range(n):
                for j in range(n):
                    # Rephase to make G0i real positive
                    w=g[0][i]/abs(g[0][i])*(g[0][j]/abs(g[0][j])).conjugate()
                    assert abs(g[i][j]*w-f[i][j])<1e-10
            prod=1.
            for i,j in combinations(range(n),2):
                prod*=1-abs(g[i][j])**2
            assert abs(det(g)-prod)<1e-11
            for m in (96,160):
                P=[packet(x,m) for x in nodes]
                for j,k in combinations(range(n),2):
                    x,px=P[j];y,py=P[k]
                    actual=sum(a.conjugate()*b for a,b in zip(x,y))
                    assert abs(actual-g[j][k])<1e-10
                    assert abs(actual-g[j][k])<=sqrt(px*py)+1e-13
            trials+=1
    print('exact-kernel reconstruction, determinant, finite bank 96 and 160 tests',trials)
    # All triples satisfiable, single network impossible.
    t=(47+1j*sqrt(128**2-47**2))/128
    g=[[1 if i==j else (t if i<j else t.conjugate())/4 for j in range(4)] for i in range(4)]
    assert triangular(g)<1e-13 and consistency(g)>.2
    print('four equal-pair adversary triad error <1e-13, anchored defect %.9f determinant %.9f vs geometric %.9f'%(consistency(g),det(g).real,(15/16)**6))
    # Distinct networks for a pair-calibrated loop.
    a,b,c=1/9,1/5,1/5
    w=predict(a,b,c)
    assert abs(w-1/25)<1e-14
    gap=w-1/135
    print('cyclic detector gap %.9f probability difference %.9f'%(gap,gap/2))
    from math import ceil
    print('known calibration normal-design n, 1pct two-sided 90pct power',ceil(((NormalDist().inv_cdf(.995)+NormalDist().inv_cdf(.9))/gap)**2))
    # Pair-only forecast with independent estimates, ±1 exchange outcomes and local delta method.
    grad=[(b+c-b*c)/2,(a+c-a*c)/2,(a+b-a*b)/2]
    fac=1+sum(p*p*(1-r*r) for p,r in zip(grad,(a,b,c)))
    print('with noisy pairs per setting n',ceil(fac*((NormalDist().inv_cdf(.995)+NormalDist().inv_cdf(.9))/gap)**2))
    # A common launch shift and a shifted ring are conventional controls.
    z=[.4,.4*exp(.7j),.4*exp(2j)]
    h=gram(z)
    A=stats(h,0,1,2)
    B=stats(gram([x*exp(.64j) for x in z]),0,1,2)
    assert max(abs(x-y) for x,y in zip(A,B))<1e-12
    print('same device triangle',*['%.7f'%x for x in (*A[:3],A[3].real,A[3].imag)])
    # Two-gap check using a common geometric counter.
    a,b,c,t=stats(gram([2**-.5,1j*2**-.5,-2**-.5]),0,1,2)
    assert abs(a-.2)+abs(b-.2)+abs(c-1/9)<1e-13
    print('0499 |G| adjacent adjacent doubled; loop real and imaginary',*['%.8f'%x for x in (sqrt(a),sqrt(b),sqrt(c),t.real,t.imag)])
    print('0499 normalized second visibility ordinary, prompt %.8f %.8f'%(1/sqrt(17),5/sqrt(1321)))
    # Prompt family: same adjacent calibration, additive phases.
    from math import atan
    z=exp(2j*atan(2/3))
    H=lambda x:.25*(1+x)/(1-.5*x)
    T=H(z)**2*H(z*z).conjugate()
    print('prompt loop vs disk closure %.8f %.8f'%(T.real,predict(.2,.2,abs(H(z*z))**2)))
    print('0499 score budget and two scores',round(1-.8**2,4),2*.5**2)
if __name__=='__main__':test()
