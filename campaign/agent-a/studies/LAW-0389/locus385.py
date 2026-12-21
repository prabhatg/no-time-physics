"""Certify all radial crossings of the principal cut inside the coefficient box."""
from flint import arb as R,acb as C,arb_poly as P,acb_poly as Q,ctx
ctx.prec=384
pi=R.pi()
scale=4*(pi/24).sqrt()
r0=R(1)/1000
outer=R(512)
N=260
# F/a = sum (B_n + D_n log z) z^n
B=[R(0),R(6).sqrt()/4]
D=[R(0),R(0)]
coef=[]
for n in range(N+2):
    k=(R(2)+R(n)/2).gamma()/R(n+1).gamma()/R(n+3).gamma()
    coef.append(k)
    if n>=N: continue
    d=R(n+1).digamma()+R(n+3).digamma()-(R(2)+R(n)/2).digamma()/2
    m=k/scale**(n+2)
    D.append(m)
    B.append(-m*(d+scale.log()))
from functools import lru_cache
# Majorize omitted D^j terms j=0..3 by C_n 356^(n+2) (n+2)^3 (n+18)
# (apply D three times to u^(n+2) times one log). Two-step ratio < .01.
q=R(356)**2/(2*(N+1)*(N+2)*(N+3))*((R(N+4)/(N+2))**4)
tail=sum(coef[n]*R(356)**(n+2)*(n+2)**3*(n+18)/(1-q) for n in (N,N+1))
assert q<1 and outer/scale<356 and (scale/r0).log()+pi<14 and tail<R('1e-125')
pad=C(R(0,'1e-125'),R(0,'1e-125'))
B,D=P(B),P(D)
@lru_cache(maxsize=100)
def shift(m):
    # First shift both polynomials to the same real center.
    t=P([m,1])
    b,e=B(-t),D(-t)
    out=[]
    for k in range(4):
        out.append((b,e))
        b,e=t*b.derivative()+e,t*e.derivative()
    return out
def lip(x):
    x=R(x)
    m=round(float(x.mid()))
    s=x-m
    l=C(x.log(),pi)
    return tuple(C(b(s))+l*e(s)+pad for b,e in shift(m))
def cross(z,w):return z.real*w.imag-z.imag*w.real
def path(x,v):
    d,e,f,g=v
    den=cross(e,f)
    a,b=cross(f,d)/den,cross(d,e)/den
    h=e+a*f+b*g
    return a,b,cross(f,h)/(x*den),cross(h,e)/(x*den)
def locus(x):
    return path(x,lip(x))
# Isolate c(l)=c(r) by a contracting Newton map on a product of closed intervals.
l0=R('18.57755259159419')
r1=R('40.97757472984827')
width=R('1e-12')
L=l0+R(0,width)
H=r1+R(0,width)
def close():
    al,bl,dl,el=locus(l0)
    ar,br,dr,er=locus(r1)
    det=dr*el-dl*er
    def apply(x,y):
        return (-er*x+dr*y)/det,(-el*x+dl*y)/det
    assert max(abs(x).upper() for x in apply(al-ar,bl-br))<width/4
    a,b,u,v=locus(L)
    c,d,j,k=locus(H)
    p,r=apply(u,v)
    q,s=apply(-j,-k)
    assert abs(1-p)+abs(q)<R(.5) and abs(r)+abs(1-s)<R(.5)
    assert a>R('.136') and a<R('.137')
    print('crossing pair',L.str(16),H.str(16),'at',a.str(12),b.str(12))
P0=R('.02')
P1=R('.03')
def upper(x,y):return P0< x and P1<y
def verify(x,case):
    v=lip(x)
    d,e,f,g=v
    if case==0 and abs(d)>R('.8')*abs(e)+R('.15')*abs(f):return True
    if not cross(e,f)<0:return False
    a,b,u,w=path(x,v)
    if case==0 and (abs(a)>R('.8') or abs(b)>R('.15')):return True
    if not cross(d+P0*e+P1*f,e+a*f+b*g)>0:return False
    if case==0:
        return a<R('-.05') or a>R('.14') or b<R('.02') or b>R('.05')
    if not (a>R('-.05') and a<R('.14') and b>R('.02') and b<R('.05')):
        # On the short extensions only a monotonicity is needed.
        if not (case==1 and x<R('18.57') or case==6 and x>41):return False
    if case==1:return u<0 and upper(a,b)
    if case==6:return u>0 and upper(a,b)
    if not a<R('.136'):return False
    return (case==2 and a>P0 or case==3 and b<P1 or
            case==4 and a<P0 or case==5 and b>P1)
def cover(lo,hi,case,n=0):
    x=(lo+hi)/2
    if verify(x+R(0,(hi-lo)/2),case):return 1
    assert n<35,(x,case)
    return cover(lo,x,case,n+1)+cover(x,hi,case,n+1)
if __name__=='__main__':
    close()
    count=0
    # The middle loop progresses through right, lower, left, upper half-planes.
    edges=[r0,18,20,23,28,34,39,42,outer]
    for left,right,c in zip(edges,edges[1:],[0,1,2,3,4,5,6,0]):
        count+=cover(R(left),R(right),c)
        print('through',right,'cells',count,flush=True)
