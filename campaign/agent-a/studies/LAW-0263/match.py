from flint import arb as A,ctx
from math import factorial as fac
ctx.prec=192
def out(label,*xs):print(label,*[A(x).str(12) for x in xs])
pi=A.pi();B=16*pi*pi;M=A('2.435e18');G=A(1555850)
f=(M*A('.938272')).sqrt(); m=A(1100); a=m/f; v=A(246)
H=G**4/(3*M*M); b=A('.017554'); T=3*b
ell=A('2.0071e-12');D=A(45000);R=A(37123000)
gy=A('.36');g=A('.65')
def split(n,y):
    u=(y*v)**2/2
    def poly(x):return (x*x-m*m)*(x-n)-x*u
    def root(s):
        l=A(0);r=A('.1')
        for _ in range(110):
            q=(l+r)/2
            if s*poly(s*m-q)>0:r=q
            else:l=q
        assert s*poly(s*m-l)<0 and s*poly(s*m-r)>0
        return l.union(r)
    h,k=root(1),root(-1)
    x=m-h
    return h+k,abs(2*x*u/v/(2*x*(x-n)+x*x-m*m-u))
def yuk(n):
    d=A('.001991465')
    return (2*d*(n+d-m*m/(n+d))).sqrt()/v
def gauge(c,s,w):return 192*c*c*s*s*w/(B**3*H)
def main():
    out('f H² treeMagnitude/H²',f,H,T)
    out('N y gap_keV |dm/dv| hard/H² portal portal_v/H² HiggsShiftGeV²')
    for n in [G,A(1250),A(1500),A(2000),A(3000),A(10000)]:
        y=A('.32') if n is G else yuk(n)
        d,der=split(n,y)
        scale=(a*y*n/B)**2/H
        k=2*(a*y)**2/B
        out('N',n,y,d*10**6,der,-12*scale,k,k*v*v/H,2*(y*n)**2/B)
        assert abs(d-A('.001991465'))<A('1e-9')
        if n is G: assert 191000000<12*scale<193000000
        if n==1250: assert 12*scale<T
    w2=(v*g/2)**2; z2=(g*g+gy*gy)*v*v/4
    wz=(g*g+gy*gy)*(A(1)/4+(gy*gy/(g*g+gy*gy)-A('.5'))**2)
    for mu in (z2.sqrt(),A(1250),G):
        out('EW_mu_and_vector/H²',mu,2*(a/B)**2/H*sum(w*q*(14-12*(q/mu**2).log()) for w,q in [(g*g,w2),(wz,z2)]))
    wide=3*A(3).log()-4*A(2).log()
    r=A('.01'); narrow=(1+r)*(1+r).log()+(1-r)*(1-r).log()
    out('contrasts',wide,narrow)
    for name,c,s,w in [('L_D2',a,R,gy**4/6),('L_Q',a,D,9*g**4/4+gy**4/12),
             ('D_D2',ell,R,2+gy**4/9),('D_Q',ell,D,4+gy**4/18),
             ('D_10',ell,A(10**7),2+gy**4/9)]:
        K=gauge(c,s,w)
        out(name+' Ks/H² local_MS wide narrow tolerance_a_ratio',K,-4*K/9,K*wide/4,K*narrow/4,(4*T/(K*wide)).sqrt())
        if name=='L_D2': assert K*narrow/4>7500
        if name=='L_Q': assert K*narrow/4>1
        if name=='D_D2':assert K*wide/4>T
    for hy,st in [('.32','.65'),('.36','1'),('.41','1.2')]:
        out('coupling stress gY gs L_D2_wide D_D2_wide',A(hy),A(st),wide*gauge(a,R,A(hy)**4/6)/4,wide*gauge(ell,R,2*A(st)**4+A(hy)**4/9)/4)
    # Common shell. Linear response of the mass and quadratic response of its square.
    for cut in (G,A(10**7),R,f):
        t=2*(cut/f)**2/B
        def mean(C):return sum(h*fac(j+1)*t**j for j,h in enumerate(C))
        def sq(C):return sum(h*k*(i+j+1)*fac(i+j+1)*t**(i+j) for i,h in enumerate(C) for j,k in enumerate(C))
        for i,U in enumerate(([1],[0,2,-1],[0,0,3,-2])):
            F=[ell]+[(D/f-ell)*h for h in U]
            sl=gauge(a,R,gy**4/6)*wide/4
            sd=gauge(1,R,2+gy**4/9)*wide/4
            out('shell cut i slope_change/ell linearL sepL localL sepD localD',cut,i,mean(F)/ell-1,mean(U),sl*mean(U)**2,sl*sq(U),sd*mean(F)**2,sd*sq(F))
    # one free massive Dirac color triplet at its threshold
    J=A('.0755')**4*A('1e-10')/(4*f/(M*A(6).sqrt()))
    out('Jbudget D2vac/limit slope_limit',J,18*R**4/(4*B*J),A('.1')*ell)
if __name__=='__main__':main()
