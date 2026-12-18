"""Independent exact checks of the proposed repair. Arb integrates its photon cut."""
import sympy as S
from flint import arb as A,ctx
ctx.prec=192
d,W,K,x,U=S.symbols('d W K x U',positive=True)
L=1+d
M=1+2*d
g=2*d
gap=M**2-1
k0=d/3-d*d
kb=d*(7+5*d)/3
m0=1-3*g**2/4-3*k0
b0=M**2-g**2/4-3*kb
print('bare',S.factor(m0),S.factor(b0))
# exact rest strain derivatives
mc=m0+(1+x)**2*(3*g**2/4+3*k0)
bc=b0+(1+x)**2*(g**2/4+3*kb)
a=(1-g**2*(1+x)**2/(bc-mc))/S.sqrt(mc)
assert S.simplify(a.subs(x,0)-1/L)==0
assert S.simplify(a.diff(x).subs(x,0))==0
assert S.simplify(mc.diff(x).subs(x,0)-2*d)==0
assert S.simplify((bc-mc).diff(x).subs(x,0)-3*gap)==0
p2=W**2-L**2
for e in (W-d,W+d):
    assert S.expand((1+p2-e**2)*(M**2+p2-e**2)-g**2*p2)==0
b=S.factor((2*d+3*gap/2-(3*gap**2+4*g*g*p2)/(8*d*W))/(2*(W-d)))
assert S.simplify(b-d+2*d*(W-L)**2/(W*(W-d)))==0
print('static residual at W=2 d=1/4',(b-d).subs({W:2,d:S.Rational(1,4)}))
# W,W' are on-shell shifted daughter energies, rest kinetic mass L.
V=K+2*d-W
s=(K+2*d)**2-K**2
dot=W*V-(s-2*L**2)/2
assert S.expand((W+L)*(V+L)-dot-d*(W+V+2*L)-K*M)==0
assert S.factor((s-4*L**2).subs(K,2+1/d))==0

def show(*xs):
    print(*(x.str(12) if isinstance(x,A) else x for x in xs))
def rate(k,d):
    L=1+d; M=1+2*d; s=4*d*(k+d)
    beta2=1-4*L*L/s
    assert beta2>0
    # normalized angular average 3/4 integral_{-1}^1 (1-u²) R(u) du
    B=k*k*beta2/4
    X=k*k/4
    Y=(k/2+d+L)**2
    pref=(k*M)**2/(4*X*Y)
    a=B/X; b=B/Y
    # coefficient at order n in u², with positive remainder
    value=A(0)
    for n in range(512):
        value+=3*(a**(n+1)-b**(n+1))/((a-b)*(2*n+1)*(2*n+3))
    tail=a**512/((1-b/a)*(1-a))
    assert tail<A('1e-30')
    integral=pref*value.union(value+tail)
    answer=s*beta2.sqrt()**3/(48*A.pi()*k)*integral
    assert answer>0
    show('K, speed, angular factor, width/e²',k,beta2.sqrt(),integral,answer)
for k in (7,8,12):rate(A(k),A(1)/4)
