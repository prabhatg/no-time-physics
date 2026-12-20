"""Independent even-sector recurrence and uniform sign certification."""
from flint import arb as R,ctx
from math import factorial
from itertools import combinations
ctx.prec=160
a=R('0.08')
m,h=R('.0656413936337'),R('1.25114250128')
def news(M):
    x=(4+m*m-M*M)/4
    return (x*x-m*m)*(1/x+1/(2-x))
L,U=news(m),news(h)
H=[L,-L,U,-U]
P=[R(t)/100 for t in (50,25,1,24)]
def say(name,*v):
    print(name,*['%.10f'%float(z.mid()) for z in v])
def cert(name,z):
    print(name, '%.8f %.8f'%(float(z.lower()),float(z.upper())))
# Even propagator, reduced to an n-vector. Taylor remainders from max row sums.
def calc(w,lab,area):
    # q = D^(-1) K^n D 1
    q=[R(1)]*len(w)
    f=[R(0)]*len(w)
    for n in range(20):
        f=[x+(-area**2)**n/factorial(2*n+2)*y for x,y in zip(f,q)]
        u=sum(y*z for y,z in zip(q,w))
        q=[(1-2*z)*y+3*u for y,z in zip(q,w)]
    err=(4*area**2)**20/factorial(42)/(1-4*area**2/(43*44))
    f=[x+R(0,err) for x in f]
    total=rep=R(0)
    share=[R(0)]*4
    for j,k in combinations(range(len(w)),2):
        pr=2*area**4*w[j]*w[k]*(f[j]+f[k])**2
        total+=pr
        if lab[j]==lab[k]:rep+=pr
        for d in (lab[j],lab[k]):share[d]+=pr/2
    share=[x/total for x in share]
    avg=sum(z*x for z,x in zip(H,share))
    return total,total/area.sin()**4,avg,rep/total,*share
single=sum(t*s for t,s in zip(P,H))
say('unit_LL_and_LH_H; single',L,U,single)
for d in (1,3):
    for t in ('0.04','0.08','0.4','1.2'):
        w=[p/d for p in P]*d
        tup=calc(w,list(range(4))*d,R(t))
        say('d='+str(d)+' t='+t+' p2 ratio H repeat paths',*tup)
        if t=='0.08':
            D=1-sum(p*p/d for p in P)
            assert abs(tup[1]-D)<R('.005')
            assert max(abs(z-p*(1-p/d)/D) for z,p in zip(tup[4:],P))<R('.005')
            assert (1 if d==3 else -1)*tup[2]>0
# Box certification. Keep f_j+f_k in [lo,hi] for all partial modes by alternating series.
lo=1-8*a*a/24
hi=1-6*a*a/24+32*a**4/720
theta=(hi/lo)**2-1
say('weight lo hi ratio-minus-one',lo,hi,theta)
e=R('.002')
B=[z+R(0,e) for z in P]
add=R(0,R('.01'))
# The weak numerator and denominator are enclosed separately.
def box(d):
    phi=[]
    for p in B:
        phi.append(d/4-(p-R(d)/2)*(p-R(d)/2)/d if d==1 else p*(1-p/d))
    D=sum(phi)
    T=sum(x*z for x,z in zip(phi,H))
    return T/D+R(0,L*theta)
one=sum(x*z for x,z in zip(B,H))
a1,a3=box(1),box(3)
cert('box-single',one+add)
cert('box-one-label',a1+add)
cert('box-three-label',a3+add)
assert one+add>0 and a1+add<0 and a3+add>0
bound=(-a1.upper()-R('.01'))/(L-a1.upper())
assert bound>0
say('sufficient repeat ceiling',bound)
# Hidden degenerate spin or other internal labels.
delta=R('.025')
rows=[]
for i in (0,1):
    w=P.copy()
    v=(w[i]-(w[i]**2-2*delta).sqrt())/2
    w[i]-=v
    w.append(v)
    t=calc(w,[0,1,2,3,i],a)
    say('hidden split path '+str(i+1)+' weak_sublabel_weight p2 ratio H repeat paths',v,*t)
    rows.append(t)
assert rows[0][2]>R('.01') and rows[1][2]<-R('.01')
assert abs(rows[0][1]-rows[1][1])<R('.0001')
assert abs(rows[0][3]-rows[1][3])<R('.0001')
say('split differences: relative rate, repeat, H',*[abs(rows[0][i]-rows[1][i]) for i in (1,3,2)])
