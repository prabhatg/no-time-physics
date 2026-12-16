from flint import arb as A,ctx
ctx.prec=370
rows=[(2,64,0),(4,0,64),(8,84,0),(16,0,11),(32,2,0)]
Z0=sum((s+4*d)*(A(a)/64).expint(1)/3 for a,s,d in rows)
Z=4*A.pi()*A('137.036')
B=8*A(2).log()/3
P=16*Z/17
def show(label,*values):
    print(label,*[v.str(13) for v in values])
def old(q):return Z0/(1/(q+A(1)/4)+1/(16*(q+1)))
U=A('0.0001')
T=A(10)**5
r=A(65)/68
c=16*Z0/65
b=576*Z0/18785
L=16*Z0/17
def values(m):
    a=4*m*m
    v=(1-a/U).sqrt()
    z=32*(v.atanh()-v)
    g=A(21)*(U*v**3-3*a*(v.atanh()-v))/6
    return a,v,z,g
guess=U.sqrt()*(-1-P/32).exp()
lo=guess*(1-A('1e-40'))
hi=guess*(1+A('1e-40'))
assert values(lo)[2]>P>values(hi)[2]
m=lo.union(hi)
a,v,z,g=values(m)
assert P.overlaps(z)
show('m, z, spent_stress, remaining_fraction',m,z,g,1-g/B)
def Y(q):
    if q==0:return A(0)
    h=(1+a/q).sqrt()
    return 32*q*(v.atanh()-h*(v/h).atanh())
def inv(q):
    return c+Y(q)+L*q/(1+q/T)+b*q/(q+r)
worst=16/T+16*U/c
assert worst/(1-worst)<A('.0002')
assert c/(P+L+b/r)<A('0.25')
show('tree mass-squared upper, slope ratio, worst relative guarantee, static contact fraction upper',
    c/(P+L+b/r),(P+L+b/r)/(L+b/r),worst/(1-worst),c/(c+b+L*T))
for q in map(A,('0','.25','1','4','16')):
    rel=old(q)/inv(q)-1
    assert abs(rel)<A('.0002')
    show('Q, inverse, transfer error',q,inv(q),rel)
# Recover the three tree masses by the zeros of the scalar inverse between poles.
def bare(k):
    return c-k*P-L*k/(1-k/T)-b*k/(r-k)
for i,(left,right) in enumerate([(A(0),r),(r,T),(T,2*T)]):
    for _ in range(120):
        x=(left+right)/2
        y=bare(x)
        if y>0:left=x
        else:assert y<0;right=x
    assert bare(left)>0 and bare(right)<0
    x=left.union(right)
    assert x>U
    show('tree mass^2, squared relative coupling',x,Z/(P+L/(1-x/T)**2+b*r/(r-x)**2))
    # Root of the full line above the physical cut, using principal real logs off support.
    if i==0: start=2*U
    else:start=[0,r,T][i]
    end=[r,T,2*T][i]
    def full(k):
        h=(1-a/k).sqrt()
        force=32*(-k)*(v.atanh()-h*(v/h).atanh())
        return bare(k)+k*P+force
    for _ in range(95):
        y=(start+end)/2
        z=full(y)
        if z>0:start=y
        else:assert z<0;end=y
    if i<2:
        assert full(start)>0 and full(end)<0
        show('dressed mass^2 above support',start.union(end))
    else:
        assert full(2*T)>0
show('raw area added, contact magnitude, nominal rate upper',
    126*U*(m*m/U).expint(2)/(48*A.pi()),126*U*(m*m/U).expint(2)/(48*A.pi()),21*U**2/12)
assert (150-48+4*75)/6+8==75
