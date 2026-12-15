"""Check one complex coordinate at a time. Others remain real."""
from flint import acb as Z,arb as A,ctx
import functools, itertools, sys
ctx.prec=92
pi=A.pi()
C=3*((pi/4).cosh()+2)
@functools.lru_cache(40000)
def part(l,u,m,y):
    return Z(A((l+u)/2,(u-l)/2),A((m+y)/2,(y-m)/2))
def sc(z):
    r=abs(z).upper()
    if r<A('0.6'):
        return 1-z*z/6+z**4/120+Z(A(0,r**6/4500),A(0,r**6/4500))
    return z.sin()/z
def asc(z):
    # asinh(z)/z
    if abs(z)<A('0.45'):
        return 1-z*z/6+3*z**4/40+Z(A(0,abs(z).upper()**6/15),A(0,abs(z).upper()**6/15))
    if z.real>0 or z.real<0:
        b=z.real.mid()
        u=b.asinh()/b
        if abs(z.imag)<1:
            t=Z(z.real,A(0,abs(z.imag).upper()))
            return u+(z-b)/z*(1/(1+t*t).sqrt()-u)
        raise ValueError()
    if abs(z.imag)<1:
        return 1/(1+Z(A('0.5','0.5'))*z*z).sqrt()
    raise ValueError()
@functools.lru_cache(40000)
def comp(R,S):
    r,s=part(*R),part(*S)
    theta=r*s*pi
    z=theta/2
    h=s*sc(z)
    d=2+theta.cos()
    if not d.real>0:return None
    c=(3/d).sqrt()
    f=h*c*asc(c*z.sin())
    return h*h,f*f
@functools.lru_cache(40000)
def current(R,S):
    r,s=part(*R),part(*S)
    theta=r*s*pi
    z=theta/2
    h=s*sc(z)
    out=[]
    for p in (pi/4,-pi/4,Z(0)):
        p=Z(p)
        d=2+p.cos()
        g=2+(p-theta).cos()
        if not(g.real>0 and (C-3*g).real>0):return None
        b=2*C*(p-z).sin()/(d.sqrt()*g.sqrt()*((C-d).sqrt()*(C-3*g).sqrt()+(C-3*d).sqrt()*(C-g).sqrt()))
        j=b*asc(b*z.sin())
        if not abs(j)<4:return None
        out.append(h*j)
    return out
nr=0
one=(1.,1.,0.,0.)
def good(B):
    global nr
    nr+=1
    r,s=B
    try:
        k,w=comp(r,one)
        a,b=comp(r,s)
        if not(abs(k)<9 and abs(a)<9 and k.real>A('.3') and a.real>-A('.05') and b.real>-A('.05')):return False
        # Each subordinate contribution is >= -.05, including an unseen t.
        if not w.real>A('.25'):return False
        for f,x in [(one,w.real-A('.1')),(s,w.real+b.real-A('.05'))]:
            c=current(r,f)
            if c is None or not all(x.sqrt()-j.real>A('.04') for j in c):return False
        return True
    except (TypeError,ValueError):
        return False
def visit(B,n):
    if good(B):return
    if n==0:
        print('fail',B,nr);sys.exit(1)
    i,j=max(itertools.product(range(2),(0,2)),key=lambda ij:(B[ij[0]][ij[1]+1]-B[ij[0]][ij[1]])*(2 if ij[0]==0 else 1))
    a,b=B[i][j:j+2]
    for l,h in ((a,(a+b)/2),((a+b)/2,b)):
        D=B.copy()
        D[i]=D[i][:j]+(l,h)+D[i][j+2:]
        visit(D,n-1)
if __name__=='__main__':
    z=1/float(sys.argv[1])
    for i in range(2):
        a=[(0.,1.,0.,0.)]*2
        a[i]=(-z,1+z,0.,z)
        visit(a,32)
        print('proved tube',i,z,nr,flush=True)
