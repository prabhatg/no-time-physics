"""Certify every positive-mass cut crossing of the (3,-4) mean inverse."""
from math import factorial as fac
from flint import arb, arb_poly, ctx
ctx.prec=320
pi=arb.pi()
alpha=pi/24
j=1/(2*pi*arb(6).sqrt())
T=320

# g_n(x) exp(-x^4) = (d_x^2+3/x d_x)^n [(3-4x^4)exp(-x^4)]
def radial(p):
    q={}
    for m,c in p.items():
        for b,a in [(m-2,m*(m+2)),(m+2,-8*m-24),(m+6,16)]:
            if a:q[b]=q.get(b,0)+a*c
    return q
p={0:3,4:-4}
const=arb(0)
for k in range(6):
    if k:const+=abs(p.get(0,0))*alpha**(arb(k)/2)/arb(T)**k
    p=radial(p)
def norm(b):
    def mom(x):return ((x+1)/4).gamma()/4
    pp=sum(c*d*mom(b+n+m) for n,c in p.items() for m,d in p.items())
    return alpha**(3-(1+b)/4)*(mom(b)*pp).sqrt()
B=norm(arb(1));C=norm(arb(3)/2)
ratio=(2*const+(B+(pi/2).sqrt()*arb(T)**(arb(1)/4)*C)/arb(T)**5)/6
print('tail radial norms',B.str(13),C.str(13))
print('relative large-s remainder',ratio.str(13))
assert ratio<1

N=192
def w(n):
    a=arb(n+2)/2
    return pi/2*a.gamma()/(alpha**a*4**n*fac(n)*fac(n+1))
tail=20*w(N)*T**N*(N+2)**4
print('joint series tail',tail.str(8))
assert tail<arb('1e-95')
err=arb(0,tail.upper())
A=[];L=[]
for n in range(N):
    x=arb(n+2)/2
    a=(x.digamma()-alpha.log())/4-arb(2).log()-(arb(n+1).digamma()+arb(n+2).digamma())/2
    b=j*w(n)*(-1)**n
    A.append(b*(1+(2*n+1)*a))
    L.append(b*(2*n+1)/2)
P,Q=arb_poly(A),arb_poly(L)
# On t>0, upper cut F(-t) = 1+t(P+Q log t) + i pi t Q up to series tail.
# Shift each polynomial to the center of a unit tile before evaluating it.
roots=[]; checks=0; count=0
for i in range(T):
    center=arb(i)+arb(1)/2
    X=arb_poly([center,1])
    p=P(X);q=Q(X);qp=q.derivative()
    def real(t):return 1+t*(p(t-center)+err+(q(t-center)+err)*t.log())
    def cut(t):return q(t-center)+err
    def sign(x):
        if x>0:return 1
        if x<0:return -1
        return 0
    def tile(x,h,level=0):
        global checks,count
        checks+=1
        assert level<60
        t=arb(x,h)
        if sign(cut(t)):return
        # Beyond 100 only test whether a zero could have positive real part.
        if i>=100 and real(t)<0:return
        slope=sign(qp(t-center)+err)
        lo=x-h;hi=x+h
        u=sign(cut(lo));v=sign(cut(hi))
        if slope and u and v:
            if u==v:return
            assert v==slope and i<100 and lo>0
            for _ in range(85):
                b=(lo+hi)/2
                s=sign(cut(b))
                assert s
                if s==v:hi=b
                else:lo=b
            z=arb((lo+hi)/2,(hi-lo)/2)
            r=real(z)
            assert sign(r)
            mass=z/r
            assert mass.rad()<arb('1e-14')
            roots.append((z,r,mass,slope))
            return
        count+=1
        tile(x-h/2,h/2,level+1);tile(x+h/2,h/2,level+1)
    tile(center,arb(1)/2)
print('tiles visited, bisections',checks,count)
print('t, Re F, eta=t/Re F, sign Q prime')
for z,r,mass,slope in roots:
    print(z.str(18),r.str(18),mass.str(18),slope)
assert len(roots)==6
assert Q(0)>0
pos=[(m,s) for z,r,m,s in roots if m>0]
assert len(pos)==2 and pos[0][1]==pos[1][1]==-1
assert pos[0][0]>arb('1e-8') and pos[1][0]>pos[0][0]
print('physical thresholds in increasing eta, each contributes one upper half-plane zero')
for m,_ in pos:print(m.str(18))
