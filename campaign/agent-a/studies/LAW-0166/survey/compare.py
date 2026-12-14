"""Rational enclosures of transverse/radial ratios and projected residuals."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from boxes import Q, Box, root
from roll import S, div, D0, cosine, box
from math import isqrt

def history(n, count):
    # Independently assemble the same monotone integral bounds as ../roll.py.
    # a = i/n. Source u = a^3 d(delta)/d(H0 t), vacuum fraction D.
    m = n//1100
    assert n == 1100*m
    nodes = range(m,n+1)
    base = [0]*m + [S*n**3*(30000*i+9*n)//(100000*i**4) for i in nodes]
    def inv(d,up):
        return [0]*m + [isqrt(S**3//(base[i]+d[i]+1-up))+up for i in nodes]
    dl = [D0]*(n+1)
    dh = [D0+S//4]*(n+1)
    xl = [0]*(n+1)
    xh = [div(13*S*i**3,25*n**3,1) for i in range(n+1)]
    def bound(d,x,up):
        e = inv(d,up)
        u = [0]*(n+1)
        new_x = [0]*(n+1)
        new_d = [D0]*(n+1)
        for i in range(m,n):
            k = i+up
            u[i+1] = u[i] + div(7*((i+1)**3-i**3)*cosine(x[i+1-up],up)*e[k],10*n**3*S,up)
            new_x[i+1] = new_x[i] + div(n**3*u[k]*e[k]*((i+1)**3-i**3),3*S*(i*(i+1))**3,up)
        for i in range(n-1,m-1,-1):
            new_d[i] = new_d[i+1] + div(n**6*u[i+up]**2*((i+1)**6-i**6),6*S*(i*(i+1))**6,up)
        return new_d,new_x
    for _ in range(count):
        low, left = bound(dh,xh,0)
        high, right = bound(dl,xl,1)
        for i in nodes:
            dl[i],dh[i] = max(dl[i],low[i]),min(dh[i],high[i])
            xl[i],xh[i] = max(xl[i],left[i]),min(xh[i],right[i])
            assert dl[i]<=dh[i] and xl[i]<=xh[i]
    print('mesh',n,'iterations',count,'delta',box(xl[n],xh[n]).show(10))
    flat = [D0]*(n+1)
    def predictor(d1,d2):
        left,right = inv(d2,0),inv(d1,1)
        # exact weight integral of a^-2. E^-1 is increasing.
        il,ih = [0]*(n+1),[0]*(n+1)
        for i in range(n-1,m-1,-1):
            il[i] = il[i+1]+div(left[i]*n,i*(i+1),0)
            ih[i] = ih[i+1]+div(right[i+1]*n,i*(i+1),1)
        def F(z):
            a = 1/(1+z)
            i = n*a//1
            assert m<=i<n
            length = 1/a-Q(n,i+1)
            I = box(il[i+1],ih[i+1])+length*box(left[i],right[i+1])
            # D decreases in a. Re-evaluate E at exactly the reported z.
            e2 = Q('.3')/a**3+Q('.00009')/a**4+box(d1[i+1],d2[i])
            return I*sqrt_box(e2)
        return F
    return predictor(dl,dh),predictor(flat,flat)

def sqrt_box(x):
    assert x.lo>0
    return Box(root(x.lo,2).lo,root(x.hi,2).hi)

def score(n):
    roll,flat = history(n,7)
    sums = [Box(0) for _ in range(6)]
    power = Box(0)
    print('tracer F_roll F_flat projected_R projected_L gap/rolling_sd Fcolumn_R Fcolumn_L')
    for line in Path('desi.txt').read_text().splitlines():
        if line.startswith('#'): continue
        tag,*data = line.split()
        z,M,m,H,h,r,F,f = map(Q,data)
        assert -1<r<0
        def sigma(x,corr):
            return sqrt_box(m*m+(h*x)*(h*x)-2*corr*m*h*x)
        a,b = roll(z),flat(z)
        gap = (a-b)*H/sigma(a,r)
        power += gap*gap
        q = [(M-x*H)/sigma(x,c) for c in (r,0) for x in (a,b)]+[(F-x)/f for x in (a,b)]
        for j,x in enumerate(q):
            sums[j] += x*x
        print(tag,*(x.show(6) for x in [a,b,*q[:2],gap,*q[-2:]]))
    print('sums projected R,L / corr=0 R,L / direct F R,L')
    print(*(x.show(5) for x in sums))
    print('R-L projected score',(sums[0]-sums[1]).show(5))
    print('Euclidean gap in projected bin errors',sqrt_box(power).show(5))
if __name__ == '__main__':
    for n in (8800,35200):
        score(n)
