from optimum import *
U,w,g,L,Q,s,R=root()
# all rates in [1.477,1.5]; subtract alpha(t-m) x
x=A('.023');q=A('.00382');alpha=A('.055')
assert A('1.477')<s<A('1.5') and Q*(A('1.5')/s).sqrt()<q
C=A(0)
for (a,c,d,j,h),u in zip(rows0,U):
    # -r' >= rmin/(t-a)^2
    if j==0:low=d/h
    elif h==0:low=(c+d)/j
    else:
        assert c>0 and h<0 and d<0 and (3*d+c).contains(0) and (5*h+2*j).contains(0)
        low=A(".95")*c/j
    m=L*w*low-4*q
    assert m>0
    span=u-a
    l=a+span*A('.8');r=a+span*A('1.2')
    # near strip sensitivity, density and monotonicity
    M=L+m/(A('1.2')*span**2)
    T=(1-a/r).sqrt()**3*(j+max(A(0),h))
    V=K(l,q)/A('1.477')+alpha*r
    cost=T*V*V/M
    # far left upper derivative K/rho <=3/1.477
    # far right: t-u>=.2 span
    left=m/(4*span)-x*(3/A('1.477')+alpha*l)
    right=m/(6*span)-x*(K(r,q)/A('1.477')+alpha*u)
    pr('m left right cost',m,left,right,cost)
    assert left>0 and right>0 and L>alpha*x
    C+=cost
# K'' >= -K/(2rho²) and K(v) <= 1.5/1.477 K(s)
curv=B/80*A('1.5')/A('1.477')**3
pr('curvature, switch, gain',curv,C,alpha-curv-C)
assert alpha>curv+C
