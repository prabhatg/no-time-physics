from panel import *
from math import comb
def stats(name,R):
    good=[q for q in R if min(q['near'],q['far'])>0]
    print(name,'total nonempty excluded150 excluded199',len(R),len(good),*[sum(q['lo'+tag]>2200000000 for q in good) for tag in ['150','199']])
    print('log10 ceiling and far199 ceiling x1e9',max(q['log10ceil'] for q in good),max(q['far199ceil'] for q in good))
    for x in ['unc','x1','x512']:
        a,b=(x+y for y in (('Lapse','Agree') if x=='unc' else ('lapse','agree')))
        print(x,'accuracy agreement joint',sum(q[a]==1 for q in good),sum(q[b]==1 for q in good),sum(q[a]==q[b]==1 for q in good))
def d(q,p):return q*(q/p).log()+(1-q)*((1-q)/(1-p)).log()
def rate(R,mult):
    fails=A(0)
    for q in R:
        for k in [4,6]:
            for n,r in [(q['near'],A('.5')),(q['far'],A(1))]:
                t=2*A.pi()*r*k/10
                for side in [-1,1]:
                    a=prob(t*(1+side*A('.00245')))
                    fails+=(-2*B*mult*n*d(a,prob(t))).exp()
    return fails
def anti(n):
    # Conditional on the remaining three counts, the far count
    # must land in a contiguous interval of positive log odds
    # with max log odds / min log odds <= 1.01².
    p=prob(2*A.pi()*A('.6'))
    low=1250;high=1700
    extra=(-n*d(A(low)/n,p)).exp()+(-n*d(A(high)/n,p)).exp()
    mass=A(comb(n,low))*p**low*(1-p)**(n-low)
    c=[A(0)];l=[]
    for j in range(low,high+1):
        c.append(c[-1]+mass)
        mass*=A(n-j)/(j+1)*p/(1-p)
        l.append(logit(A(j)/n))
    assert 1-c[-1]<extra
    top=A(0);z=0
    for j in range(len(l)):
        while z<len(l) and l[j]<=A('1.0201')*l[z]:z+=1
        if z<len(l):assert l[j]>A('1.0201')*l[z]
        v=c[z]-c[j]
        if v>top:top=v
    print('one far site conditional agreement cap x1e9, tail x1e9',ceil(top+extra),ceil(extra))
    assert top+extra<A('.90')
def physical():
    # direct work bound from equal power and the finite-time circular swap
    eta=2*(A(1)/4).atanh()
    for k in [150,199]:
        g=g2[k].sqrt()
        assert A('0.00003')<g<A('0.00006')
        f=A.pi()/(2*eta*A('1.25')*g)
        print('old gap, lower area multiplier',k,floor(f,0))
    t=A('.8')
    # Independent control with far local beta scaled by .8.
    for k in [4,6]:
        b=A.pi()*k/10
        u=logit(prob(2*t*b))/logit(prob(b))
        assert u.contains(A('1.6')) and u<A('1.8')
    print('far thermal factor 4/5 gives ratio 1.6')
if __name__=='__main__':
    T=load('panel.csv')
    R=[q for q in T if q['old']]
    assert len(R)==21
    assert [q['key'] for q in R]==old
    stats('21',R)
    for m in ['fixed','poisson']:
        stats(m,[q for q in T[16:] if q['mode']==m])
    stats('all',T)
    anti(2*B)
    assert any(q['far']==1 for q in R)
    for mult in [1,512]:
        print('union failure sum multiplier',mult,rate(R,mult).str(11))
    assert rate(R,512)<A('.1')
    print('attempts each multiplier 1 and 512',*[sum(q['near']+q['far'] for q in R)*4*B*h for h in [1,512]])
    physical()
