"""Arb evaluation of finite shell responses under a change of preparation frame."""
from flint import arb as R, ctx
ctx.prec=640
def fmt(t,d=11):return R(t).str(d)
def pos(x):
    if x<0:return R(0)
    if x>=0:return x
    return (x+abs(x))/2
def cut(a,b,u,v,h,c):
    if h==0:
        return (v-u)*(pos(c-a)*(c+a)-pos(c-b)*(c+b))/4
    L=(-R(h)).exp()
    U=R(h).exp()
    A=L+(U-L)*(1-v)/2
    B=L+(U-L)*(1-u)/2
    def term(t):return (pos(c-a*t)**2-pos(c-b*t)**2)/(2*t)
    return (term(A)-term(B))/(U-L)
def bands(tag,a,b,u,v,h):
    I=(b*b-a*a)*(v-u)/4
    prev=R(0); total=R(0);hit=R(0)
    dist=[]
    for j in range(42):
        c=R(2)**j
        W=(c*c if j==0 else 3*c*c/4)/(2*(R(7)/8)*R(8)**(-j))
        J=cut(a,b,u,v,h,c)
        share=J-prev
        rate=2*share/(3*W)
        hit+=rate
        total+=3*share*W/2
        dist.append((j,rate))
        prev=J
    assert prev.contains(I) or abs(prev-I)<R('1e-90')
    rs=(total/I**2-1).sqrt()
    assert 0<hit<1
    inv=1/(10000*I).sqrt()
    pct=[]
    for q in (5,50,95):
        cumul=R(0)
        for j,rate in dist:
            cumul+=rate
            if cumul>hit*q/100:
                pct.append(j)
                break
    print('shell rapidity mean hit condJ_5_50_95 RSD invRSD cutoff2_mean_ratio',tag,h,fmt(I),fmt(hit),*pct,fmt(rs),fmt(inv),fmt(cut(a,b,u,v,h,R(2))/I))
    assert inv>0
    if tag=='sphere':
        assert inv<R('.01')
        if h==26:assert rs>R('1e20')
for h in (0,1,2,26):
    bands('sphere',R(1),R(2),R(-1),R(1),h)
    if h==0:
        # Integral from 1 to 2 of r e^r dr
        logrs=1-(R(150).log())
    else:
        A=(-R(h)).exp()
        B=R(h).exp()
        # Integral of exp(2B)-exp(B) minus A endpoint, scaled by exp(-2B).
        F=(1-(-B).exp())/B-((2*A-2*B).exp()-(A-2*B).exp())/A
        logrs=B+(F.log()-(B-A).log())/2-R(150).log()
    print('tilt h log10_RSD',h,fmt(logrs/R(10).log(),15))
    if h in (0,26):
        for k in [R(1)/1000,R(1)]:
            d=k*k/2
            for u,v,sign in [(1-d,R(1),'+'),(R(-1),d-1,'-')]:
                bands(('mm' if k<1 else 'fm')+sign,R(1)/2,(1+k)/2,u,v,h)
for mass in (R('.938272'),R(56)*R('.938272')):
    g=R(244)*10**9/mass
    print('mass_GeV eta244',fmt(mass),fmt((g+(g*g-1).sqrt()).log()))
