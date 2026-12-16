"""Exact polynomial projections, location-score bounds and finite exposure."""
from flint import fmpq as Q, fmpq_poly as P, arb as A,ctx
from functools import lru_cache
ctx.prec=180
X=P([0,1])
I=lambda p:p.integral()(1)
def W(h):return P([6*v/((i+2)*(i+3)) for i,v in enumerate(h.coeffs())])
def probs(h):
    return 6*X*(1-X)*h,X**2*W(h),(1-X)**2*W(h(1-X))(1-X)
def report(*xs):print(*(f'{float(x):.10g}' if isinstance(x,(Q,A)) else x for x in xs))
@lru_cache(None)
def stats(t):
    b=1-X**2*t
    p,f,g=probs(b**4)
    dp,df,dg=probs(-4*X**2*b**3)
    w=I(p);dw=I(dp)
    def calc(v,d,n):
        q=I(p*v)/w**(n+1)
        return q,I(dp*v+p*d)/w**(n+1)-(n+1)*q*dw/w
    c,dc=calc(f/3,df/3,1)
    assert (c,dc)==calc(g/3,dg/3,1)
    # Ordered apex above, below, or in the middle
    up,du=calc(f*f/15,2*f*df/15,2)
    dn,dd=calc(g*g/15,2*g*dg/15,2)
    mid,dm=calc(f*g/90,(df*g+f*dg)/90,2)
    z=up+dn+2*mid-c*c
    z2=c*(1-c)-2*z
    assert z>0 and z2>0 and -dc>=Q(4,525)
    if t==0:assert (c,z,z2)==(Q(1,10),Q(1,100),Q(7,100))
    def law(c,u,d,m):
        chain=6*m
        fork=3*(u-2*m)
        vee=3*(d-2*m)
        one=3*c-2*(fork+vee)-3*chain
        return [-(one+fork+vee+chain),one,fork,vee,chain]
    p3=law(c,up,dn,mid);p3[0]+=1
    d3=law(dc,du,dd,dm)
    assert min(p3)>0 and sum(p3)==1 and sum(d3)==0
    assert sum(v*i for v,i in zip(p3,[0,1,2,2,3]))==3*c
    assert sum(v*(Q(i,3)-c)**2 for v,i in zip(p3,[0,1,2,2,3]))==4*z/3+z2/3
    FI=lambda l,v:sum(k*k/x for x,k in zip(l,v))
    coarsen=lambda l:l[:2]+[l[2]+l[3],l[4]]
    pair=FI(coarsen(p3),coarsen(d3))
    joint=FI(p3,d3)
    # Full coordinate likelihood with projective score removed.
    score=-4*X**2-b*dw/w
    proj=(2-4*X)*b-8*t*X**2*(1-X)
    def inner(s,r):return I(6*X*(1-X)*b**2*s*r)/w
    assert inner(score,b)==inner(proj,b)==0
    raw=inner(score,score)
    cap=raw-inner(score,proj)**2/inner(proj,proj)
    pair_rate=dc**2/(4*z)
    assert 0<pair<=joint<=3*cap and pair_rate<=cap<=raw
    # 3-event linearized ratio checked independently against denominator
    assert dc**2/(4*z/3+z2/3)<=pair
    return w,c,z,z2,dc,pair,joint,pair_rate,cap,raw,p3,d3

def info():
    print('t W c zeta1 zeta2 dc I3pair I3joint fractional_gain large_pair_per_event projective_cap raw_cap large_pair_over_projective_cap')
    ts=[Q(0)]+sorted(Q(j,4*4**i) for j in (1,3) for i in range(1,6))
    for t in ts:
        w,c,z,z2,dc,pair,joint,rate,cap,raw,probs,slopes=stats(t)
        report(t,w,c,z,z2,dc,pair,joint,joint/pair-1,rate,cap,raw,rate/cap)
        print('  three-event probability law and derivative (empty, one, upper apex, lower apex, chain)')
        report(*probs);report(*slopes)
        if not t:print('  flat exact',*stats(t)[:10])
        print('  gains positive, at least 1 percent',joint>pair,joint*100>=101*pair)
def old_gate(N,d):
    return int(N*10000*3*d**4*Q(3,4)**4/48)
def new_gate(N,d):
    low=3*N*10000*d**4*W((1-X*X/4)**4)(1)/24
    m=int((A(low)-4*A(low).sqrt()).floor().unique_fmpz())
    assert 2<=m<=low and (low-m)**2>=16*low
    return m

def et(m,t,old=False):
    he=2/A(m//2).sqrt()
    if old:return he*525/4
    _,c,z,z2,*_=stats(t)
    # iid Bernstein with exact projection variance and |p-c| <= 1-c.
    u=A(8)-(A(19)/20).log()
    a=u*A(1-c)/(3*m)
    projection=2*(a+(a*a+2*u*A(z)/m).sqrt())
    remainder=(2*A(z2)/(A(m)*(m-1))*(10*A(8).exp())).sqrt()
    result=projection+remainder
    assert result<he or result>he
    return min(he,result)*525/4
def output(num,nn,ee):
    if A(num)<ee:return 'open'
    val=(nn+ee)/(A(num)-ee)
    assert val<A('.01') or val>A('.01')
    return val
def design(d,N,mode):
    m=(new_gate if mode=='new' else old_gate)(N,d)
    lo=d*d/4;hi=3*lo
    E=lambda t:et(m,t,mode=='old')
    l,h=E(lo),E(hi)
    direct=80/(7*A(N).sqrt())
    V=32*(direct*3/2)/7
    P=lambda t:t/3+4*t*t/15
    y=P(hi)-P(lo)
    a=output(y,7*(l+h)/15,2*V)
    b=output(y,14*direct/15,2*V)
    c=output(hi*hi/5,h/10,5*V)
    e=output(hi*hi/5,direct/10,5*V)
    f=output(hi-lo,l+h,34*V)
    return m,l,h,a,b,c,e,f
def results():
    print('width log10N gate m e_low e_high order direct order_two_width direct_two_width cancel')
    for i in range(1,5):
        for p in (6,9,12,15,18):
            for mode in ('old','fixed','new'):
                report(Q(1,2**i),p,mode,*design(Q(1,2**i),10**p,mode))
if __name__=='__main__':info();results()
