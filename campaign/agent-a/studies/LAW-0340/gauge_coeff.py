"""Small exact coefficient challenge. Units of displacement are 1/(n+1)."""
from itertools import permutations
from fractions import Fraction

def order(p,d):
    # d=0,1 for mu=d/8. Clear edge denominators with D per rank step.
    n=len(p)
    l=n+1
    v=(0,)+p+(l,)
    D=(4+d)*2**n
    edges=[[] for _ in v]
    for i in range(1,l+1):
        for j in range(i):
            if v[j]>=v[i]:
                continue
            k=sum(v[j]<y<v[i] for y in v[j+1:i])
            c=(1-2*k+k*(k-1)//2)*4*2**(n-k)*D**(i-j-1)
            edges[i].append((j,c,i-j,v[i]-v[j]))

    # Separate scalar chain sum and marked chain sum.
    def chain(i):
        if i==0:
            return 1,0
        g=h=0
        for j,c,a,b in edges[i]:
            x,y=chain(j)
            g+=c*x
            h+=c*(y+x*a*b)
        return g,h
    g,h=chain(l)
    terms=[]
    for s in (0,1,-1):
        # Abelian stores 2/B times imaginary linear term.
        # SU2 stores coefficients of I, iX, iY, I (twice quadratic), iZ.
        f=[(1,0,0,0,0,0)]
        for i in range(1,l+1):
            out=[0]*6
            for j,c,a,b in edges[i]:
                w,t,x,y,r,z=f[j]
                phase2=(i+j)*b if s==0 else 2*b*(i if s==1 else j)
                vals=(w,t+w*phase2,x+a*w,y+b*w,
                      r-(a*a+b*b)*w-2*(a*x+b*y),
                      z+s*a*b*w+b*x-a*y)
                for ix,val in enumerate(vals):
                    out[ix]+=c*val
            f.append(out)
        w,t,x,y,r,z=f[l]
        assert w==g and x==y==l*g and r==-2*l*l*g
        terms.append((t-l*l*g-s*h,z-s*h))
    assert terms[0]==terms[1]==terms[2]
    assert terms[0][0]==terms[0][1]
    return terms[0][0],D**l*l*l

total=0
for n in range(7):
    for d in [0,1]:
        values={p:order(p,d) for p in permutations(range(1,n+1))}
        for p,(x,y) in values.items():
            rev=tuple(n+1-t for t in reversed(p))
            assert values[rev]==(-x,y)
        nonzero=sum(x!=0 for x,y in values.values())
        peak=max(Fraction(abs(x),y) for x,y in values.values())
        print('n',n,'mu',Fraction(d,8),'orders',len(values),
              'nonzero',nonzero,'max absolute raw antisymmetric term',peak)
        total+=nonzero
assert total>0
