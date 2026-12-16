"""Rebuild the graviton difference in both schemes. Exact unless explicitly Arb."""
from rows import rows, P, B, A, X, MP
from flint import arb_mat, acb, ctx
from math import factorial
from fractions import Fraction as F
import z3 as z

def show(tag,*vals):
    print(tag,*[v.str(14) for v in vals])

# Heat-trace tower in LAW-0203, x=m².
S=[64,0,84,0,2]
D=[0,64,0,11,0]
xi=[F(23,96),0,F(131,504),0,F(1,6)]
x=[F(2)**i for i in range(-1,4)]
c=[s-2*d for s,d in zip(S,D)]
def grav(y):
    g=[s*(1-6*r)+d for s,d,r in zip(S,D,y)]
    assert sum(g)==sum(a*b for a,b in zip(g,x))==0
    return sum((i-1)*a*b for i,(a,b) in enumerate(zip(g,x)))
assert all(sum(a*b**j for a,b in zip(c,x))==0 for j in range(3))
assert sum((i-1)*a*b*b for i,(a,b) in enumerate(zip(c,x)))==0
assert grav(xi)==8 and grav([F(1,4)]*5)==-4
assert B.overlaps(int(grav(xi))*A(2).log()/3)
assert (sum(S)+3*sum(D))==375
show('old B, M_P², Mbar², log slope',B,MP**2,MP**2/(8*A.pi()),-A(375)/30)
print('old C/log 2, common ξ=1/4 C/log 2',grav(xi),grav([F(1,4)]*5))

s,d,a,b,q,t,m=z.Reals('s d a b q t m')
def unsat(tag,*conditions):
    solver=z.SolverFor('QF_NRA')
    solver.add(*conditions)
    assert solver.check()==z.unsat
    print(tag,'UNSAT')
unsat('sign reversal',s>=0,d>=0,s+d>0,-(s+3*d)/30>=0)
unsat('affine change',a+4*q*b-4*(a+q*b)+3*a!=0)
unsat('pair identity',q>0,t>=0,t/(t+4*q)-4*t/(t+q)+3!=12*q*q/((t+q)*(t+4*q)))
def f(t):
    return 3/(1+5*t+4*t*t)
unsat('tangent violation',m>=0,t>=0,f(t)<f(m)-3*(5+8*m)*(t-m)/(1+5*m+4*m*m)**2)

def coefficient(n):
    beta=F(factorial(n)**2,factorial(2*n+1))
    return (-1)**n*beta*sum((s+d*(2*n+1))*u**(1-n) for s,d,u in zip(S,D,x))/(n*(n-1)*(2*n+3))
def R(q):
    assert 0<q<=1
    v=sum(coefficient(n)*q**n for n in range(2,81))
    return A(str(v)).union(A(str(v+coefficient(81)*q**81)))/B

def direct(q):
    def kernel(v,analytic):
        w=q*v*(1-v)
        e=(1-2*v)**2
        y=acb(0)
        for s,d,x0 in zip(S,D,x):
            u=A(str(x0))
            if not (u+w).real>0:
                return acb('nan')
            y+=(s*e+d*(1-2*e))*((u+w)*(1+w/u).log()-w)
        return y
    with ctx.workprec(150):
        value=acb.integral(kernel,0,1,abs_tol=1e-27,rel_tol=1e-27)/B
        assert value.imag.contains(0)
        return value.real
old=R(F(1))-4*R(F(1,4))
cross=direct(A(1))-4*direct(A(1)/4)
assert abs(old-A('.44392331348'))<A('1e-10') and old.overlaps(cross)
show('old p(.5) series and independent Acb',old,cross)
def moments(n):
    raw=[P/(k+1) for k in range(n+1)]
    for a,U,y,H,j,h in rows:
        assert h==0 and 0<a<U<1
        C=2*H
        D=2*(H-y)
        for k in range(n+1):
            raw[k]+=j*(U**(k+1)*y**3-3*a*D/2)/(k+1)
            D=(U**(k+1)*y-a*C/2)/(k+1)
            C=D+a*C
    return [v/B for v in raw]

M=moments(6)
assert M[0].contains(1)
show('M0..M6', *M)
new=X(A(1),rows)-4*X(A(1)/4,rows)+3
assert new>f(M[1])>old*A('1.01')
show('p(.5) Jensen floor, actual, new/old',f(M[1]),new,new/old)
show('replica M_P² ceiling (ξ=0), ratio to target, formal log slope',
     M[2]/(6*A.pi()),M[2]/(3*B),-M[2]/30)
assert M[2]/(3*B)<A('.02')

# Endpoint Radau on [0,L], with optional fixed photon. Rescale t=L*s.
def radau(raw,e,L):
    raw=[v/L**j for j,v in enumerate(raw)]
    aux=[(1-2*e)*(raw[k+1]-e*raw[k]) for k in range(6)]
    sys=arb_mat([[aux[i+j] for j in range(3)] for i in range(3)])
    c=sys.solve(arb_mat([[-v] for v in aux[3:]]))
    def poly(r):
        return ((r+c[2,0])*r+c[1,0])*r+c[0,0]
    nodes=[A(e)]
    for i in range(128):
        l=A(i)/128
        r=A(i+1)/128
        if not poly(l)*poly(r)<0:continue
        for _ in range(48):
            x=(l+r)/2
            if poly(l)*poly(x)<0:r=x
            elif poly(x)*poly(r)<0:l=x
            else:break
        assert 0<l<r<1 and poly(l)*poly(r)<0
        nodes.append(l.union(r))
    assert len(nodes)==4
    mat=arb_mat([[v**j for v in nodes] for j in range(4)])
    sol=mat.solve(arb_mat([[v] for v in raw[:4]]))
    weights=[sol[i,0] for i in range(4)]
    assert all(w>0 for w in weights)
    for j in range(7):
        assert raw[j].overlaps(sum(w*t**j for w,t in zip(weights,nodes)))
    show('Radau nodes',*[L*v for v in nodes])
    show('Radau weights',*weights)
    show("Radau weight lower endpoints",*[v.lower() for v in weights])
    if L<1:
        # h_q(t) = [1-W(t)/W(-q)]/(t+q) integrates exactly.
        # W=(t-L)p(t)^2, p monic cubic orthogonal for (L-t)dμ.
        M7=moments(7)[7]-P/(8*B)
        err=(L**7)*sum(u*aux[i+3] for i,u in enumerate([c[j,0] for j in range(3)])) + L**7*raw[6]-M7
        def norm(q):return (L+q)*L**6*poly(-q/L)**2
        a=A(1)/4
        floor=err*(1/((L+a)*norm(a))-1/norm(A(1)))
        ceil=err/(a*norm(a))
        assert ceil>floor>0
        naive=sum(w*f(L*t) for w,t in zip(weights,nodes))
        assert naive.overlaps(new-floor.union(ceil)-photon)
        show("photon preserved, certified p deficit",floor,ceil)
        return new-floor.union(ceil)-photon
    return sum(w*f(L*t) for w,t in zip(weights,nodes))

hi=radau(M,0,A(1))
lo=radau(M,1,A(1))
show('M0..6 sharp p bounds',lo,hi)
assert f(M[1])<lo<new<hi
photon=P/B*(A(5)/2).log()
raw=[v-P/B/(j+1) for j,v in enumerate(M)]
assert all(u<A('.127') for _,u,*_ in rows)
alt=radau(raw,1,A('.127'))+photon
show("photon preserved, alternative p lower and upper",alt.lower(),alt.upper())
assert lo<alt<new

# Diagnostics added after initial score. Count the unfiltered G loops, keeping B.
groups=sum(j*6 for a,u,y,H,j,h in rows)
assert groups.contains(91)
tail=A(91)/6*(1-A('.127'))**A('1.5')*(A(8)/5).log()/B
assert tail>old
show('91 groups unfiltered, no photon, log slope and p tail floor',-groups/6,tail)
# Continuum scalar replicas with the full unfiltered cut t ≥ 4m².
pmax=M[2]/30*A(4).log()/B
assert pmax<old
# Even a free overall weight λ cannot fit the UV slope and induced B at ξ=0.
induced_floor=A(375)/3*A(-2).exp()/2
assert induced_floor>B
show('replica p ceiling, B floor after matching log slope',pmax,induced_floor)

# extension.md. Massless uncut integral after matching B via cutoff 1.
uniform=A(4).log()/10
assert 2*uniform<old
show("all minimal scalar mixtures after matching B, p ceiling and ratio",uniform,uniform/old)
unsat("reversed exponential pair",s>=0,s<=t,t<=1,s**4-4*s+3<t**4-4*t+3)
