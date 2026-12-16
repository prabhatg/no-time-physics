"""Enclose two FLRW histories with the same instantaneous ratio of metric volumes."""
from flint import arb as R,ctx
ctx.prec=150
p=R('.0086543123993')
c=p/(1-2*p)
def data(u,v):
    y=[u,v]
    x=c*(u**3+v**3-2)
    t=[x+3*z*(z-1) for z in y]
    J=[6*z-3+2*a/z for z,a in zip(y,t)]
    h=[3*c*z*z/j for z,j in zip(y,J)]
    g=4*sum(a*b for a,b in zip(t,h))/(x*(1+sum(h)))
    w=[1+(x*g-4*a)/(z*j) for z,a,j in zip(y,t,J)]
    assert all(a>0 for a in [x,*t,*J,*w])
    V=w[1]*v**4/(w[0]*u**4)
    C=[2+(2-g)/z for z in w]
    W=w[1]/w[0]
    chi=t[1]*v*v/(t[0]*u*u)
    Y=v/u
    b=chi/(Y*Y)
    assert b>Y and Y>1
    residual=c*(1+Y**3)*u**3+3*(b-Y**2)*u*u/(b-1)-3*(b-Y)*u/(b-1)-2*c
    assert residual.contains(0) and (2-C[0]-W*(2-C[1])).contains(0)
    # Parent pointwise signs in the original (unexpanded Schur) form.
    D=x*(g/2-1)
    L=[3*a/x for a in t]
    K=[3+2*D/z for z in y]
    assert all(a>0 for a in K)
    def positive(a,b,d):
        det=a*d-b*b
        assert a>0 and det>0
        return det
    G=[z*z*a*(3-(4*x-2*D/a)/(3*z))+c*z**4*(4*a-1) for z,a in zip(y,w)]
    positive(G[0],c*u*u*v*v*(2*sum(w)-1),G[1])
    cc=[z*z*(k+2*l)/(4*a)+3*c*z**4/4 for z,k,l,a in zip(y,K,L,w)]
    off=3*c*u*u*v*v/4
    det=positive(cc[0],off,cc[1])
    inv=[cc[1]/det,cc[0]/det]
    cross=-off/det
    bb=[z*l for z,l in zip(y,L)]
    s0=[j*j*i-a*(2*l-3)+3*c*z*z for j,i,a,l,z in zip(bb,inv,w,L,y)]
    s1=[2*(1+a)/z-2*j*i for j,i,a,z in zip(bb,inv,w,y)]
    positive(s0[0],bb[0]*cross*bb[1]+3*c*u*v,s0[1])
    positive(s1[0],-sum(bb)*cross,s1[1])
    return [V,*C,W,chi,W*chi,b-Y]

def block(u,lo,hi):
    def step(l,r):
        I=R(l).union(R(r))
        assert I.contains(R(l)) and I.contains(R(r))
        return data(u,I)
    return step(lo,hi)
def report(title,result):
    print(title,*(format(float(x),'.10g') for x in result))
print('V C_L C_R W chi radiation ratio b-Y (midpoints)')
a=data(R(1),R('1.2'))
report('A',a)
assert a[1]>R('.82') and a[2]<R('-.1') and a[1]-a[2]>R('.92')
u=R('1.35')
lo=1.4
hi=1.6
for _ in range(30):
    m=(lo+hi)/2
    if data(u,R(m))[0]<a[0]:lo=m
    else:hi=m
assert data(u,R(lo))[0]<a[0]<data(u,R(hi))[0]
print('B v bracket',lo,hi)
b=block(u,lo,hi)
report('B',b)
assert b[1]<R('-.1') and b[2]<0 and b[1]-b[2]<R('.6')
assert a[5]>b[5]
print('bracket C_L C_R C_L-C_R',*[str(x) for x in [b[1],b[2],b[1]-b[2]]])
print("pointwise signs G S0 S1 positive")
