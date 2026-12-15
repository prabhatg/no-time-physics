"""Positive recurrence for moments of t=(2+cos k)/3."""
def deltas(N,F):
    lo=hi=F
    c=d=0
    yield lo,hi
    for n in range(N+1):
        den=3*(n+1)
        c,d=(lo+3*n*c)//den,(hi+3*n*d+den-1)//den
        lo,hi=c+lo//3,d+(hi+2)//3
        yield lo,hi
# Polynomial 2 T(a,b), where (1-R^2 T) multiplies H^{-2}.
T=((-2,11,-15),(8,-36,48),(-6,21,-27))
# 4 S=(3-3a)(5-9b) where S=(1-cos x)(1-3cos^2(y/2))/2
# Recompute 1-cos x=3-3a and 1-3cy=(5-9b)/2.
def term(n,v):
    x,y,z=v
    t=x*(-2*x+11*y-15*z)+y*(8*x-36*y+48*z)+z*(-6*x+21*y-27*z)
    s=(3*x-3*y)*(5*x-9*y)
    return 4*(n+1)*(2*x**4-z*z*t)+3*s*y*y
def enclosure(N,F):
    v=[*deltas(N,F)]
    # Each n contributes term/(18 F^4). Any product of four
    # moments in [0,1] changes by at most 4 maxwidth/F.
    width=0
    a=0
    for n in range(N):
        x,y,z=v[n:n+3]
        width=max(width,*(h-l for l,h in (x,y,z)))
        a+=term(n,(x[0],y[0],z[0]))
    b=4*width*F**3*(2*(2+sum(abs(x) for r in T for x in r))*N*(N+1)+3*84*N)
    return a,b,width
if __name__=='__main__':
    N,F=100000,10**30
    a,b,w=enclosure(N,F)
    print(N,F,a,b,w)
