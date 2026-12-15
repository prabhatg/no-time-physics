"""LAW-0175 independent phase challenge. All numerical bounds via Arb."""
from math import isqrt
from flint import arb, ctx
import z3 as z

ctx.prec=192
tau=2*arb.pi()
c=4/arb(6).sqrt()
alpha=c/tau
assert c.sin()>arb(99)/100 and c.sin()<1

def floor(x):
    return int(x.floor().unique_fmpz())

def bracket(x):
    n=floor((x*10**13).lower())
    assert arb(n)/10**13 < x < arb(n+2)/10**13
    return f"{n}..{n+2}"

def convergents(x):
    a,b,p,q=0,1,1,0
    while True:
        j=floor(x)
        a,b,p,q=p,q,a+j*p,b+j*q
        if q>50000:
            return
        if q>1:
            yield p,q
        x=1/(x-j)

def phase(k):
    x=-alpha*k
    return tau*(x-floor(x))

def local_orders(q):
    L=isqrt(q-2)+1
    ds=sorted(L*(j+1)-i for i in range(L) for j in range(L))
    assert ds==list(range(1,L*L+1)) and L*L>=q-1
    return 2*L

print("VERIFIED integer brackets in units 1e-13. sin c",bracket(c.sin()))
print("p/q N gap gap^2/2 3*gap^2/2 cusp_at_widest_cell")
for p,q in convergents(alpha):
    n=local_orders(q)
    assert abs(alpha-p/arb(q)) < 1/arb(q*q)
    angles=sorted(phase(k) for k in range(q))+[tau]
    gaps=[b-a for a,b in zip(angles,angles[1:])]
    assert all(g>0 for g in gaps)
    H=arb(0)
    for g in gaps:
        H=H.max(g)
    assert H<3*tau/q
    # One common source per site. Histories 0, AB, BC, ABC in turns of 1/7 rad.
    values=[arb(i)/7 for i in [1,2,4]]
    def overlap(v):
        a,b=next((a,b) for a,b in zip(angles,angles[1:]) if a<v<b)
        p=(v-a)/(b-a)
        return (1-p)*(a.cos()+I*a.sin())+p*(b.cos()+I*b.sin())
    from flint import acb
    I=acb(0,1)
    A,B,C=map(overlap,values)
    # AB vs BC cancels B identically, including rounding noise.
    assert abs(A*C.conjugate()-(-I*3/7).exp())<H**2
    assert abs(A*B*C-I.exp())<3*H**2/2
    print(f'{p}/{q}',n,*[bracket(x) for x in (H,H**2/2,3*H**2/2,(1-H.cos())/H)])

def test(name,*expr,expect=z.unsat):
    s=z.SolverFor('QF_NRA')
    s.add(*expr)
    out=s.check()
    print("VERIFIED",name,out)
    assert out==expect

x,y,t,u=z.Reals('x y t u')
# Rotate z0 to 1. d=x+iy, e=t+iu. Unit endpoints.
unit=[(1+t+x)**2+(u+y)**2==1,(1+t-x)**2+(u-y)**2==1]
test("radial identity",*unit,x+x*t+y*u!=0)
test("central norm",*unit,x*x+y*y>1)
test("radial bound",x+x*t+y*u==0,x*x>(x*x+y*y)*(t*t+u*u))
test("nonzero scalar",*unit,x==z.Q(-1,2),y==z.Q(1,2),t==z.Q(-1,2),u==z.Q(1,2),expect=z.sat)
# Even allowing independent errors on the diagonals.
eps=z.Q(1,100)
test("d bound",x>=0,x*x<=z.Q(9,25)+eps,x>=z.Q(61,100))
test("e bound",x>=0,x*x<=z.Q(1,25)+4*eps,x>=z.Q(283,1000))
test("coherent separation",x>z.Q(99,100),z.Q(9,25)*x-eps<=2*z.Q(61,100)*z.Q(283,1000))
test("square cost",x>0,t>0,x<=3*t, x*x/2>9*t*t/2)
print("CONDITIONAL coherent Im bracket",bracket(9*c.sin()/25),"classical ceiling 6/25")
