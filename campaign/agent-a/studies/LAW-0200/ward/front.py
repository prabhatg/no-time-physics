"""Finite spatial Fourier sums, Arb enclosure. Indices sorted with full weights."""
from flint import arb as A, ctx
from itertools import combinations_with_replacement
ctx.prec = 240


def test(w, rounded):
    L = 4*w
    a = 2*A.pi()/w
    t = A.pi()/4
    b = []
    for i in range(2*w+1):
        c = (2*A.pi()*i/L).cos()
        d = ((3*(2+a.cosh())/(2+c)-2).acosh()/a)**2 - 1 if rounded else 2*(1-c)/(a*a)
        b.append((d, 1 if i in (0,2*w) else 2, (i*A.pi()/8).cos()))
    G = J = A(0)
    Lc = [A(0), A(0)]
    Ls = [A(0), A(0)]
    C = [A(0), A(0)]
    R = [A(0), A(0)]
    for i,j,k in combinations_with_replacement(range(2*w+1),3):
        x,m,d = b[i]
        y,n,e = b[j]
        z,r,f = b[k]
        E = (1+x+y+z).sqrt()
        mult = m*n*r*(1 if i == k else 3 if i==j or j==k else 6)
        I = mult/E
        G += I
        J += E*mult
        I *= (d+e+f)
        s,c = (t*E).sin_cos()
        Lc[0] += mult*(d+e+f)*c
        Lc[1] += mult*(d+e+f)*c*(4*c*c-3)
        Ls[0] += mult*(d+e+f)*s
        Ls[1] += mult*(d+e+f)*s*(4*c*c-1)
        C[0] += I*c
        C[1] += I*c*(4*c*c-3)
        R[0] += I*s
        R[1] += I*s*(4*c*c-1)
    G /= (2*L**3)
    for b in range(2):
        H, F = C[b]/(6*L**3), R[b]/(3*L**3)
        q = 1 - 2*F*H/G + F*F
        p = q/(1+q)
        d = p-A(1)/2
        assert A(1)/4 < p < A(3)/4 and abs(d)>0
        def tick(x):
            return int((x*10**40).floor().unique_fmpz())
        print(w, int(rounded), 2*b+1, *map(tick,[G,H,F,d,J/(2*L**3),Lc[b]/(3*L**3),-Ls[b]/(6*L**3)]), flush=True)


for w in (8,12,16,24,32,48,64):
    for r in (True,False):
        test(w,r)
