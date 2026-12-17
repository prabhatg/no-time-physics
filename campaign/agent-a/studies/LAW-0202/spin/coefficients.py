"""Rigorous work and mass coefficients from one momentum law."""
from flint import arb as A,ctx
from math import comb
ctx.prec=100
p=A.pi()
def radius():
    R=A(1)/12
    r=p*R/2
    u,v=r.sinh(),r.cosh()
    s=(p*(1+R)/2).sinc()-(v-1)
    b=(v-1)/r
    assert s>0 and 16*v*v<17
    l1=p*p*((s*s-3*b*b)/2-3*(b*v+u*u/r)**2)
    h1=2-18*u*u-48*v*v*u*u
    loss=(2*r).cosh()-1
    l2=2-5*loss
    h2=2-7*loss
    for l,h in [(l1,h1),(l2,h2)]:
        assert l>0 and h>0 and 3*(1+R)/(2*(l*h).sqrt())<3
    return R
def rule():
    panels,n=8,12
    radius_disc=radius()
    err=9*(1/(panels*radius_disc))**(2*n)/((2*n+1)*comb(2*n,n)**2)
    nodes=[]
    for i in range(panels):
        for j in range(n):
            x,w=A.legendre_p_root(n,j,weight=True)
            nodes.append(((2*i+1+x)/(2*panels),w/(2*panels)))
    assert all(0<x<1 and w>0 for x,w in nodes)
    assert sum(w for x,w in nodes).contains(1)
    return nodes,A(0,err)
def evaluate():
    nodes,err=rule()
    g=z=f=d=A(0)
    for s,w in nodes:
        a=2*(s/2).sin_pi()**2
        angular=[(2*(s*x/2).sin_pi()**2,v) for x,v in nodes]
        for j,(x,v) in enumerate(angular):
            b=a+x
            g+=s*w*v/(b*(b+2)).sqrt()
            c=b+a*x
            for k in range(j+1):
                y,u=angular[k]
                weight=3*s*s*w*v*u/(2 if k==j else 1)
                h=b+y
                z+=weight/(h*(h+2)).sqrt()
                h1=c+y*(1+b)
                t=weight/(h1*(h1+2*(1+h))).sqrt()
                f+=t
                d+=(8*h/3)*t
    return g+err,z+err,f+err,d+17*err
def output(*values):
    def low(x):return int((x*10**10).lower().floor().unique_fmpz())
    return ' '.join(f'{low(x)} {-low(-x)}' for x in values)
if __name__=='__main__':
    G,Z,F,H=evaluate()
    assert A('.25272')<G<A('.25274')
    assert A('.15493')<Z<A('.15494')
    assert A('.08538')<F<A('.08540')
    print('G3 Z0 F10',output(G,Z,F))
    scalar=3*Z
    wilson=Z+2*F
    log=3/(8*p*p)
    assert scalar>wilson>0
    print('scalar Wilson chiral-log',output(scalar,wilson,log))
    print('omit seagull scalar Wilson',output(-Z,2*F-Z))
    for q in [A(1)/8,4*p/137]:
        static=q*G/2
        previous=-(1-3*(1-(-q/32).exp())/8).log()/4
        print('q static switching ratio',output(q,static,previous,static/previous))
        for k in [4,8,12,16,24,32]:
            a=A(1)/2**k
            print('k',k,'scalar Wilson chiral-log static',output(q*scalar/a**2,q*wilson/a,q*log*(1/a).log(),static/a))

    print('Wilson-white',output(1+2*H))
    raw=open('../static/work.log').readlines()
    def interval(key):
        a,b=map(int,next(s for s in raw if s.startswith(key+' ')).split()[1:])
        return A(a).union(A(b))/10**18
    q=interval('q')
    C=interval('C')
    assert A('.125')<q<A('.126') and A('1.74e-9')<C<A('1.75e-9')
    _,l,h=map(int,open('contact.log').readlines()[-1].split())
    O=A(l).union(A(h))/10**8
    for k in [8,10,12,13,14,15,16,20]:
        a=A(1)/2**k
        c=C/(a*a)
        assert (abs(O*c)>1 if k>=15 else abs(O*c)<1)
        print('contact',k,'c, scalar, Wilson, overlap contact only, static',output(c,(scalar*q+3*c)/(a*a),(wilson*q+(1+2*H)*c)/a,c*O,(G*q+c)/(2*a)))
