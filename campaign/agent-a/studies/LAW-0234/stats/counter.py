"""Check the biased thermal rival over a continuous interval, independently of interpolation."""
from flint import arb as A,ctx
ctx.prec=128
p=A('.0086543123993')
c=p/(1-2*p)
v0=A('1.003')
x0=c*(v0**3-1)
ratio=x0/(v0*v0*(x0+3*v0*(v0-1)))
target=A("10.36560")
def profile(v):
    def eq(u,v):
        x=c*(u**3+v**3-2)
        val=(u*u-ratio*v*v)*x+3*(u**3*(u-1)-ratio*v**3*(v-1))
        grad=2*u*x+(u*u-ratio*v*v)*3*c*u*u+3*u*u*(4*u-3)
        return val,grad
    u=A(1)
    for _ in range(10):
        f,j=eq(u,v.mid())
        u=(u-f/j).mid()
    f,j=eq(u,v)
    box=u+A(0,abs(f/j).upper()*2+A('1e-24'))
    J=eq(box,v)[1]
    U=u-f/J
    assert J>0 and box.contains_interior(U) and box>1
    u=U
    x=c*(u**3+v**3-2)
    y=[u,v]
    P=[x+3*yi*(yi-1) for yi in y]
    l=sum(a*a*b for a,b in zip(y,P))
    t=l.log()/4-u.log()
    e=x/(u*u)
    j=[6*a-3+2*b/a for a,b in zip(y,P)]
    b=[3*c*a*a/d for a,d in zip(y,j)]
    xp=-4*sum(a*q for a,q in zip(b,P))/(1+sum(b))
    yp=[(-4*q-xp)/d for q,d in zip(P,j)]
    pp=[q*(-4-2*f/a) for q,f,a in zip(P,yp,y)]
    jp=[6*f+2*h/a-2*q*f/(a*a) for f,h,a,q in zip(yp,pp,y,P)]
    z=[4*h+i*f for h,i,f in zip(pp,jp,yp)]
    xpp=sum(6*c*a*f*f-s*o for a,f,s,o in zip(y,yp,b,z))/(1+sum(b))
    upp=(-xpp-z[0])/j[0]
    w=1+yp[0]/u
    g=-xp/x
    assert w>0 and yp[1]<0
    C=2+(2-g)/w
    Cs=((g*g-xpp/x)+(C-2)*(upp/u-(yp[0]/u)**2))/(w*w)
    return l,t,e,C,Cs
l,h=A('1.6957199999'),A('1.6957200001')
assert profile(l)[0]<target<profile(h)[0]
_,t0,e0,*_=profile(A('1.69572','1.1e-10'))
l,h=A('1.3'),A('2.4')
print('tag endpoints',round(float(profile(l)[1]-t0),6),round(float(profile(h)[1]-t0),6))
assert profile(l)[1]-t0 < A('-.30') and profile(h)[1]-t0>A('.30')
def verify(v):
    _,t,E,C,Cs=profile(v)
    s=t-t0
    if s>A('.30') or s<A('-.30'):return True
    E=E/e0*(A('.30')*s).exp()
    R=A('.01')*(4*s).exp()
    U=C-A('.30')
    dE=E*(4-U)-4*R
    dP=(E*((4-U)*(1-U)-Cs)-4*R)/3
    return E>R and E*(1-U)>R and dP>0 and dE>dP and C>1
todo=[(l,h)]
n=0
while todo:
    a,b=todo.pop()
    m=(a+b)/2
    n+=1
    assert n<1000000 and b-a>A('1e-10')
    try:
        if verify(m+A(0,(b-a)/2)):continue
    except AssertionError:pass
    todo.extend([(a,m),(m,b)])
print("Verified C>1 and positive subluminal barotrope for offset .30. Boxes including splits",n)
