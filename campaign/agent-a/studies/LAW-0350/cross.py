"""Outward-rounded proof over all root orientations of the LAW-0349 twins.
R is the normalized de Sitter embedding, R.R=1. G in function code denotes
the previous diamond volume. The Gram matrix of X,Y has off-diagonal g.
The minimum root chord follows from reverse Cauchy in the timelike
orthogonal complement of their spacelike plane. Adapted to python-flint.
"""
from flint import arb as R,ctx
ctx.prec=192
def G(x,k):
    return 2*(-(1-k*x).log()-k*x)/k**2
def enc(f,hi):
    lo=R(0)
    assert f(lo)<0 and f(hi)>0
    for _ in range(60):
        m=(lo+hi)/2
        if f(m)<0:lo=m
        elif f(m)>0:hi=m
        else:break
    return lo.union(hi)
s=[]
for a,b in [('.014589448741','.014589448743'),('.153369014728','.153369014730')]:
    k=R(a).union(R(b))
    x,y,w=[enc(lambda z:G(z,k)-R(v),R(3)) for v in ('.01','5.76','2.25')]
    def F(l):
        return G(l,k)+2*l*l*(x-l)*(y-l)/((x*y-l*l)*(1-k*l))
    assert x>R('.099') and y>R('.099') and 3*k<1
    l=enc(lambda z:F(z)-R('.0078073320020915394864511226'),R('.099'))
    Q=(x-l)*(y-l)/(l*(1-k*x)*(1-k*y))
    g=1-2*k*Q
    assert 0<g and g<1
    a,b,c=[(1+k*z)/(1-k*z) for z in (x,y,w)]
    # Both projected roots are past timelike. The causal past of X
    # fixes their shared orientation in the orthogonal complement.
    # stable sum/difference eigenbasis of G
    n1=(a+b)**2/(2*(1+g))+(a-b)**2/(2*(1-g))-1
    n2=2*c*c/(1+g)-1
    rmin=(1-(a+b)*c/(1+g)+(n1*n2).sqrt())/(2*k)
    print('K',k,'x y w',x,y,w,'Q',Q,'g',g,'norms',n1,n2,'rmin',rmin)
    assert n1>0 and n2>0 and rmin>1
    s.append((k,x,y,w))
def area(t,branch,index):
    k,x,y,w=s[branch]
    if index:x=y
    p=t*(x+w)+(1+R(branch)/4)*(1-k*x)*(1-k*w)
    L=2*x*w/(p+(p*p-4*t*t*x*w).sqrt())
    l=t*L
    z=k*l
    assert z.abs_upper()<R('.25')
    U=R(0)
    for i in reversed(range(18)):U=U*z+R(2)/(i+2)
    U+=R(0,R('.25')**18*2)  # |tail| ≤ (1/10)(1/4)^18/(1-1/4)
    return L*L*(U+2*(x-l)*(w-l)/((x*w-l*l)*(1-z)))
# First coarse enclosures may be inconclusive. Require complete coverage.
for n in [128,256,512,1024,2048,4096]:
    count=0
    for i in range(n):
        t=R(i).union(R(i+1))/n
        u,v,w,z=[area(t,b,j) for j in [0,1] for b in [0,1]]
        if 97*u>100*v and 103*w<100*z:count+=1
    print('all t=1/r in [0,1], total boxes',n,'proving X2(5r/4)<.97 X1(r) and Y2(5r/4)>1.03 Y1(r)',count)
    if count==n:break
assert count==n

