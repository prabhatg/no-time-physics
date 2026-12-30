"""Pizzocaro et al. PRResearch 8, 033250 (2026). Tables II and III. Python 3.11+."""
from decimal import Decimal as D, localcontext
from itertools import combinations
from math import exp, sqrt, fsum, erfc
from statistics import NormalDist

# Printed table order. First label is numerator, second denominator.
# Central ratio, relative uncertainty in parts per 10^18, parenthetical error.
data = [
    ("HN","1.75757282146831299",58,10),
    ("HP","1.757572821468313043",56,99),
    ("HI","2.17747319413456473",61,13),
    ("HS","2.62931420989890908",61,16),
    ("EP","1.072007373634205480",27,29),
    ("NP","0.9999999999999999929",7.7,77),
    ("NI","1.238909231832259570",24,30),
    ("NS","1.495991618544900563",15,23),
    ("PI","1.238909231832259569",22,27),
    ("PS","1.495991618544900560",15,22),
    ("IS","1.207507039343337718",27,32)]
# Table III, row indices one-based, thousandths. All other pairs set to zero.
rho={
    (1,2):925,(1,3):882,(1,4):887,(1,6):-45,
    (1,7):-27,(1,8):-13,(1,10):7,(1,11):4,
    (2,3):864,(2,4):883,(2,5):5,(2,6):38,
    (2,9):-22,(2,10):-20,(3,4):814,(3,7):322,
    (3,9):320,(3,11):-269,(4,6):-13,(4,7):-5,
    (4,8):219,(4,10):212,(4,11):143,(5,6):37,
    (5,9):-15,(5,10):-22,(6,7):120,(6,8):117,
    (6,9):-92,(6,10):-234,(6,11):-29,(7,8):28,
    (7,9):867,(7,10):-18,(7,11):-750,(8,10):866,
    (8,11):506,(9,10):49,(9,11):-720,(10,11):491}
assert len(rho)==40
N=NormalDist()
alpha=.05/3/10
cut=N.inv_cdf(1-alpha/2)
edges=[r[0] for r in data]
tri=[''.join(t) for t in combinations('HNPIS',3)]
res={}
rows={}
steps=[]
with localcontext() as ctx:
    ctx.prec=70
    for _,r,_,_ in data:
        steps.append(float(D(10)**D(D(r).as_tuple().exponent+18)/D(r)))
    for label in tri:
        a,b,c=label
        i,j,k=(edges.index(s) for s in (a+b,b+c,a+c))
        r,t,u=(D(data[h][1]) for h in (i,j,k))
        r0=(r*t/u).ln()*D('1e18')
        assert abs(r0-(r.ln()+t.ln()-u.ln())*D('1e18'))<D('1e-48')
        res[label]=float(r0)
        rows[label]={i:1,j:1,k:-1}
def cov(a,b,s,ind=False):
    def entry(i,j):
        if i==j:return 1.
        if ind:return 0.
        return rho.get(tuple(sorted((i+1,j+1))),0)/1000
    return fsum(x*y*s[i]*s[j]*entry(i,j) for i,x in rows[a].items()
                for j,y in rows[b].items())
def joint(origin,s,ind=False):
    # Cholesky solve in the six-cycle basis rooted at origin.
    basis=[a for a in tri if origin in a]
    assert len(basis)==6
    L=[[0.]*6 for _ in basis]
    v=[]
    for i,a in enumerate(basis):
        for j,b in enumerate(basis[:i+1]):
            x=cov(a,b,s,ind)-fsum(L[i][k]*L[j][k] for k in range(j))
            L[i][j]=sqrt(x) if i==j else x/L[j][j]
        v.append((res[a]-fsum(L[i][j]*v[j] for j in range(i)))/L[i][i])
    q=fsum(z*z for z in v)
    return q,exp(-q/2)*(1+q/2+q*q/8)
def power(d,s):
    return N.cdf(d/s-cut)+N.cdf(-d/s-cut)
if __name__=='__main__':
    primary=[s for _,_,s,_ in data]
    alternate=[step*d[-1] for d,step in zip(data,steps)]
    print('Units 1e-18 log ratio. Row cutoff |z| %.8f'%cut)
    print('tri value sd z p_two LR0vsfree power_20 delta80 independent_sd last_digit_radius')
    for a in tri:
        sd=sqrt(cov(a,a,primary))
        z=res[a]/sd
        left,right=0,12*sd
        for _ in range(60):
            mid=(left+right)/2
            if power(mid,sd)>.8:right=mid
            else:left=mid
        vals=[res[a],sd,z,erfc(abs(z)/sqrt(2)),exp(-z*z/2),
              power(20,sd),right,sqrt(cov(a,a,primary,True)),sum(steps[i] for i in rows[a])/2]
        print(a,*['%.7g'%x for x in vals])
    for tag,s,ind in [('published',primary,False),('parentheses',alternate,False),('independent',primary,True)]:
        pairs=[joint(origin,s,ind) for origin in 'HNPIS']
        q,p=pairs[0]
        assert all(abs(score-q)<1e-8 for score,_ in pairs)
        maxz=max(abs(res[a])/sqrt(cov(a,a,s,ind)) for a in tri)
        print('%s joint Q6 %.9f nominal_p %.9f max_abs_z %.8f'% (tag,q,p,maxz))
    # Conservative triangle check with uncertainty/correlation rounding and response rounding.
    worst=0.
    for a in tri:
        err=0.
        for i,x in rows[a].items():
            gradient=0.
            for j,y in rows[a].items():
                m,n=primary[i],primary[j]
                e,f=(.5 if r>=10 else .05 for r in (m,n))
                if i==j: value,unc=1,0
                else:
                    z=rho.get(tuple(sorted((i+1,j+1))))
                    value,unc=(z/1000,.0005) if z is not None else (0,.001)
                gradient+=2*x*y*value*n
                # Assume the true correlation matrix PSD. The error variance is nonnegative.
                err+=unc*(m*n+m*f+n*e)
            err+=abs(gradient)*(.5 if primary[i]>=10 else .05)
        minvar=cov(a,a,primary)-err
        bound=(abs(res[a])+sum(steps[i] for i in rows[a])/2)/sqrt(minvar) if minvar>0 else float('inf')
        worst=max(worst,bound)
        print('conservative',a,'variance lower %.6f z upper %.6f'%(minvar,bound))
    print('worst rounded z upper %.6f'%worst)
