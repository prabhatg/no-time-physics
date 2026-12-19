from glue import A,show,parts
from flint import arb_mat
def e(x):return (-A(x)).exp()
lam=A(1)/100
nu=10000-1-lam
q=1-(1-lam)/nu
for rep,h,b,d in [(8,(9*q*q-1)/8,0,A(1)/2),(6,(9*q*q-3*q)/6,1,A(1)/12)]:
    v=lam+nu*(1-h)
    w=lam**2*d**2/(v*v-b*b)
    def row(R,T,D):
        x=(1-w)*e(v*R*D);y=w*e(b*R*D)
        return (x+y)**(T//D),(x*v+y*b)/(x+y),-(x+y).log()/D
    a=row(1,8,1)[0];z=row(8,1,1)[0]
    show('rotate',rep,a,z,z/a)
    assert z>a
    for R in [1,2,4,8]:
        for D in [1,2]:
            W,F,V=row(R,8,D)
            show('rep R strip W force transverse-force V',rep,R,D,W,F,V/R,V)
def tilt(t):
    g=e(2*(1+t))/2
    return (e(t)+g*(e(t)+2*e(A(5)*t/2)+5*e(4*t)))/(1+8*g*e(A(9)*t/4))
u=[1]
for x in [1,3,A(9)/2]:
    u=[p-e(x)*q for p,q in zip([0]+u,u+[0])]
z=sum(u[i]*u[j]*tilt(4+i+j) for i in range(4) for j in range(4))
assert z<0
show('adjoint Hankel quadratic form',z)
for c,k in [(A(9)/4,0),(A(5)/2,1),(A(1),1)]:
    def W(r,t):
        B,Z=parts(r,t)
        return e(c*B+k*Z)
    for x in ['.01','.05',1,5,20]:
        r=A(x)
        F=k+(c-k)*e(r)
        show('c k R F',c,k,r,F)
        if r<1:assert abs(F/c-1)<A('.05')
        if r>10:assert abs(F-k)<A('1e-7')
    for x in ['.1',1,4]:
        r=A(x)
        a=[W(r,A(1+3*i)/10) for i in range(5)]
        for i in range(5):
            assert (a[i]-W(A(1+3*i)/10,r)).contains(0)
        for j in [2,3]:
            z=arb_mat([[a[i+l] for i in range(j)] for l in range(j)]).det()
            if c>1:assert z>0
            else:assert z.contains(0)
            show('c R size determinant',c,r,j,z)
    for x in [1,2,4]:
        show('aspect c R T W',c,x,A(1)/x,W(A(x),A(1)/x))
for x in ['.01','.1',1,4,20]:
    R=A(x);d=A('.975');b=1-d
    h=d*e(R)
    show('crossed R F3 F8/F3 F6/F3',R,b+h,9*h/(4*(b+h)),(b+5*h/2)/(b+h))
    # center mismatch triangle for two adjacent rectangles of equal width
    def mismatch(x,t):
        return 2*(1-e(t*(x-d*(1-e(x)))))/3
    for t in [A('.01'),A('.001')]:
        gap=mismatch(2*R,t)-2*mismatch(R,t)
        if R<10 or t<A('.01'):assert gap>0
        else:assert gap<0
        show('independent center gap',R,t,gap)
