from rows import rows,P,B,A,J
import mpmath as mp
import z3 as z

def show(tag,*vals):
    print(tag,*[v.str(12) for v in vals])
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
M=moments(65)
assert M[0].contains(1)
for k in range(2,8):
    show('M'+str(k),M[k])
    assert M[k]**2<M[k-1]*M[k+1]
    assert M[k]<M[k-1]

# Numerical, explicit direct t integrals at midpoint inputs, independent of recurrence.
mp.mp.dps=34
def mid(a):
    return mp.mpf(a.mid().str(38,radius=False))
def quad(g):
    v=mp.quad(g,[0,1])/3
    for a,U,y,H,j,h in rows:
        x=mid(a)
        v+=mid(j)*mp.quad(lambda t:g(t)*(1-x/t)**mp.mpf('1.5'),[x,mid(U)])
    return v*3/(8*mp.log(2))
def check(v,w):
    assert abs(mid(v)-w)<mp.mpf('2e-10')*abs(w)
for k in range(2,8):
    val=quad(lambda t:t**k)
    check(M[k],val)
    print('direct M'+str(k),mp.nstr(val,13))

m,n,o,p,r=M[2:7]
D=m*o-n*n
b=(m*p-n*o)/D
c=(n*p-o*o)/D
u=(b-(b*b-4*c).sqrt())/2
v=b-u
wu=(v*m-n)/(v-u)
wv=m-wu
assert 0<u<v<1 and 0<wu and 0<wv
show('one mass squared, weight',n/m,m)
show('two squared masses, weights',u,v,wu,wv)
for k in range(4):
    assert (wu*u**k+wv*v**k).overlaps(M[k+2])
loss=r-(wu*u**4+wv*v**4)
show('M6 held-out deficit and fraction',loss,loss/r)
assert loss>0
a=(o-p)/(n-o)
wa=(n-o)/(a*(1-a))
w1=n-a*wa
w0=m-w1-wa
assert 0<a<1 and w0>0 and w1>0 and wa>0
show('upper middle node, weights at 0, middle, 1',a,w0,wa,w1)
for k in range(4):
    assert ((w0 if k==0 else A(0))+wa*a**k+w1).overlaps(M[k+2])

# Kernel interpolation identities, cleared of denominators.
q,x,h=z.Reals('q x h')
g=lambda t:t*(t-1)*(t-h)**2
s=z.Solver()
s.add(q>0,h>0,h<1,x>=0,x<=1,z.Or(g(x)>0,g(-q)<=0))
assert s.check()==z.unsat
print('Z3 upper envelope polynomial signs',s.check())

def approx(q,k):
    return sum((-1)**i*M[i+2]/q**(i+1) for i in range(k))
def lower(q):
    return wu/(q+u)+wv/(q+v)
def upper(q):
    return w0/q+wa/(q+a)+w1/(q+1)
lost=r-b*p+c*o
extra=(wa*a**4+w1)-r
assert lost>0 and extra>0 and lost.overlaps(loss)
def relwidth(q):
    return (lost+extra)/(q*(q+a)*(q+1)*(m*q+m*b-n))
assert b>n/m
for Q in (2,4,10,40):
    q=A(Q)
    # Independent historical closed form t²/(Q+t) = t-Q+Q²/(Q+t)
    ref=M[1]-q*M[0]+q*q*J(q,rows)/B
    check(ref,quad(lambda t:t*t/(Q+t)))
    assert (approx(q,62)).overlaps(ref)
    # Sharpen the historical interval by the signed geometric remainder.
    ref=ref.intersection(approx(q,62).union(approx(q,63)))
    f=approx(q,5)
    S=m/(q+n/m)
    T=lower(q)
    W=upper(q)
    assert S<T and approx(q,4)<T and f>ref
    # The two-pole kernel weights p(x)^2/(q+x) are nonnegative.
    # Integral of p²x^k, with p=x²-bx+c.
    def sq(k):
        return M[k+6]-2*b*M[k+5]+(b*b+2*c)*M[k+4]-2*b*c*M[k+3]+c*c*M[k+2]
    def deficit(N):
        return sum((-1)**i*sq(i)/q**(i+1) for i in range(N))/(q*q+b*q+c)**2
    dt=deficit(24).union(deficit(25))
    gap=relwidth(q)
    assert dt>0 and dt.overlaps(ref-T) and gap.overlaps((W-T)/T)
    assert T*gap>dt and (W-ref).overlaps(T*gap-dt)
    # use polynomial remainder to avoid subtracting overlapping balls
    err=(approx(q,63)-f).union(approx(q,62)-f)
    assert -err>0 and -err<M[7]/q**6
    assert (-err/ref>A('.01')) if Q==2 else (-err/ref<A('.01'))
    show('Q, J, five terms, relative error, cap',q,ref,f,-err/ref,M[7]/q**6/ref)
    show('relative one pole deficit, two pole deficit, upper-lower over lower',(ref-S)/ref,dt/ref,gap)

# A finite counterexample to spectral positivity at small Q if the finite
# high-frequency polynomial were used over the whole axis.
for i in range(2,6):
    q=A('.125')
    low=q*approx(q,i);high=2*q*approx(2*q,i)
    assert low<0 or low>high
    show('terms '+str(i)+' QJ at 1/8 and 1/4',low,high)

# Locate two close 1% gates by checking the four endpoints with intervals.
def errors(q):
    exact=approx(q,62).union(approx(q,63))
    return 1-m/(q+n/m)/exact,approx(q,5)/exact-1
for index in [0,1]:
    l=A('1.9')
    h=A('2.1')
    for _ in range(20):
        midq=(l+h)/2
        value=errors(midq)[index]
        if value>A('.01'):l=midq
        elif value<A('.01'):h=midq
        else:break
    assert errors(l)[index]>A('.01')>errors(h)[index]
    show('one-percent bracket '+str(index),l,h)

# Three μ poles after reserving the full constant photon density. Fit moments 0..5.
from flint import arb_mat
def soft():
    raw=[M[k]-P/((k+1)*B) for k in range(7)]
    mat=arb_mat([[raw[i+j] for j in range(3)] for i in range(3)])
    sol=mat.solve(arb_mat([[-raw[i+3]] for i in range(3)]))
    c0,c1,c2=(sol[i,0] for i in range(3))
    def f(t):
        return ((t+c2)*t+c1)*t+c0
    roots=[]
    for i in range(100):
        lo=A(i)/100
        hi=A(i+1)/100
        if not f(lo)*f(hi)<0:continue
        for _ in range(50):
            t=(lo+hi)/2
            if f(lo)*f(t)<0:hi=t
            elif f(t)*f(hi)<0:lo=t
            else:break
        assert 0<lo<hi<1 and f(lo)*f(hi)<0
        roots.append(lo.union(hi))
    assert len(roots)==3
    W=arb_mat([[t**i for t in roots] for i in range(3)]).solve(arb_mat([[v] for v in raw[:3]]))
    ws=[W[i,0] for i in range(3)]
    assert all(w>0 for w in ws)
    show('photon kept, other nodes', *roots)
    show('photon kept, other μ weights', *ws)
    for k in range(6):
        assert raw[k].overlaps(sum(w*t**k for w,t in zip(ws,roots)))
    gap=raw[6]+c2*raw[5]+c1*raw[4]+c0*raw[3]
    assert gap>0 and gap.overlaps(raw[6]-sum(w*t**6 for w,t in zip(ws,roots)))
    show('photon kept, M6 deficit and fraction',gap,gap/M[6])
    show("three pole plus photon worst relative error bound Q ≥ 2",gap*3/(32*M[2]))
soft()
