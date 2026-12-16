from thermal import *
from flint import arb_series as Series
from math import factorial
ctx.cap=7
ctx.prec=134
mom={}
for l in open('moments.log'):
    j,g,*v=map(int,l.split())
    def ball(t):return A(t,12)/10**13
    mom[j]=ball(g)/10**9,[A(1)]+[ball(t) for t in v]
old={int(q['key']):q for q in rows('old154.csv') if q['truth']==0 and q['agree']==1}
# A degree 6 analytic expansion in E at m. |E-m|<.007.
def value(r,tag,weighted):
    m=A(tag)/100
    t=r*2*(A(1)/4).atanh()
    assert t<A('.65') and r>A('.25') and m-(m*m-A('.02')).sqrt()<A('.007')
    E=Series([m,A('.01')],prec=7)
    g,mu=mom[tag]
    B=(E*(2*A.pi()*r)).exp()
    n=1/(B-1)
    v=(E+m)*(t/2)
    y=Series([0,A('.01')*t],prec=7)
    D=Series([1,0,-A(1)/12,0,A(1)/360,0,-A(1)/20160],prec=7)
    # D((E-m)t) sinc expansion
    D=Series([D[i]*(A('.01')*t)**i for i in range(7)],prec=7)
    H=(v.sin()/v)**2
    if weighted:
        D=D*(A(2)/3)/(1-(y/(2*A.pi()))**2)**2
        H=H*(A(2)/3)/(1-(v/A.pi())**2)**2
    eps=5*A('.014')**7/(1-A('.014'))
    def f(z):return (sum(z[i]*mu[i] for i in range(7))+A(0,eps.upper()))*t*t*g
    return [f(z) for z in (n*D+(1+n)*H,(1+n)*D+n*H,n*D,(1+n)*D)]
def thermal_bound(grps,tag,c):
    ratios=[];ready=A(1)
    for g in grps:
        a,b=[sum(x) for x in list(zip(*g))[2*c:2*c+2]]
        ratios.append((b/a).log()*100/tag)
        ready*=min(A(1),32768*a)*min(A(1),32768*b)
    return ratios[1]/ratios[0],ready
table=list(csv.DictReader(open('hann.csv')))
source=rows('original.csv')
for w in [0,1]:
    caps=[A(0),A(0)]
    counts=[0,0]
    for i in list(old)+[-1]:
        G=radii(source[i]) if i>=0 else [[A('.5')],[A(1)]]
        x=[[[value(r,tag,w) for r in g] for g in G] for tag in [199,150]]
        for c in [0,1]:
            (a,r),(b,s)=[thermal_bound(g,t,c) for g,t in zip(x,[199,150])]
            z,=[u for u in table if int(u['key'])==i and int(u['hann'])==w and int(u['rotatingOnly'])==c]
            err=max(abs(a/2-1),abs(b/2-1))
            spread=max(a,b)/min(a,b)-1
            assert err<A('.1') if z['lapse']=='1' else err>A('.1')
            assert spread<A('.01') if z['agree']=='1' else spread>A('.01')
            if i>=0:
                if r*s>caps[c]:caps[c]=r*s
                counts[c]+=int(z['agree'])
    print('Hann flag, certified counts, maxReadLog10 ceils',w,*counts,*[int((a.log()/A(10).log()).ceil().unique_fmpz()) for a in caps])
