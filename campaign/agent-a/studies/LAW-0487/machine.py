"""No timed switching. Integrated transient master equation and independent word checks."""
from itertools import product
from math import sqrt,cos,pi
from fractions import Fraction as F

def words():
    # B moves 00->01. A toggles the winding bit iff B bit is set.
    # Chronological actions left-multiply the initial basis ket.
    for n in range(0,13,2):
        count=odd=0
        for xs in product('AB',repeat=n):
            x=y=m=0
            for letter in xs:
                if letter=='A':
                    m ^= y
                    x ^= 1
                else: y ^= 1
            if x or y: continue
            count+=1
            odd+=m
            for a,b,c in product([0,1],repeat=3):
                value,phase=c,1
                for letter in xs:
                    if letter=='A': value ^= a
                    if letter=='B' and b and value: phase *= -1
                assert value==c and phase==(-1)**(a*b*m)
        print('length closed odd',n,count,odd)
words()
# First-hit probability by jump index. Start at 0, stop on reaching +/-4.
dist={0:F(1)}
hist={}
for j in range(1,513):
    nxt={}
    for pos,p in dist.items():
        for v in (pos-1,pos+1):
            nxt[v]=nxt.get(v,F(0))+p/2
    hist[j]=nxt.pop(4,0)+nxt.pop(-4,0)
    dist=nxt
assert hist[4]==F(1,8)
assert abs(sum(j*p for j,p in hist.items())-16)<1e-12
assert abs(sum((j-16)**2*p for j,p in hist.items())-160)<1e-11
print('exit by jumps',[(n,round(float(sum(hist[j] for j in range(1,n+1))),7)) for n in (4,8,16,32,64)])
# Last attempt succeeds with survival per hop s. Check Chebyshev formula.
for s in [.95,.98,.99,1.]:
    p=1/(8/s**4-8/s**2+1)
    assert abs(p-sum(float(w)*s**j for j,w in hist.items()))<1e-12
    print('hop survival %.2f eventual hit %.8f'%(s,p))

def solve(rows):
    # Gauss-Jordan with pivoting
    n=len(rows)
    for i in range(n):
        k=max(range(i,n),key=lambda j:abs(rows[j][i]))
        rows[k],rows[i]=rows[i],rows[k]
        piv=rows[i][i]
        assert abs(piv)>1e-12
        rows[i]=[v/piv for v in rows[i]]
        for j in range(n):
            if i!=j and rows[j][i]:
                t=rows[j][i]
                rows[j]=[a-t*b for a,b in zip(rows[j],rows[i])]
    return [row[-1] for row in rows]

def master(edges,r,loss,dephase):
    # Phase transform by (-i)^j for chain/ring. Pure dephasing damps all
    # off-diagonal density entries at rate dephase. Readout at 4.
    n=5 if len(edges)==4 else 8
    k=[[0.]*n for _ in range(n)]
    for i,h in enumerate(edges):
        j=(i+1)%n
        k[j][i],k[i][j]=h,-h
    for i in range(n): k[i][i]=-(loss+r*(i==4))/2
    rows=[]
    for i,j in product(range(n),repeat=2):
        row=[0.]*(n*n)+[float(i==j==0)]
        for l in range(n):
            row[n*l+j]-=k[i][l]
            row[n*i+l]-=k[j][l]
        if i!=j: row[n*i+j]+=dephase
        rows.append(row)
    v=solve([row.copy() for row in rows])
    assert max(abs(sum(a*b for a,b in zip(row,v))-row[-1]) for row in rows)<1e-9
    mean=sum(v[::n+1])
    prob=r*v[4*n+4]
    assert abs(prob+loss*mean-1)<1e-9
    return prob,mean
fold=[sqrt(2),1,1,sqrt(2)]
for r in [.5,1,2,sqrt(5),3,5,10]:
    p,mean=master(fold,r,0,0)
    assert abs(mean-r-5/r)<1e-10
    print('sink %.6f yield %.7f mean %.7f'%(r,p,mean))
for d in [0,1e-4,.01,.1,1,10]:
    for loss in [0,.01,.05]:
        p,m=master(fold if d==loss==0 else [1.]*8,sqrt(5),loss,d)
        if not d:
            assert abs(m-master(fold,sqrt(5),loss,0)[1])<1e-9
        print('monitor %g loss %g hit %.7f duration %.7f'%(d,loss,p,m))
for defect in [.001,.01,.05,.1]:
    p,m=master([1,1+defect,1,1]*2,sqrt(5),.01,0)
    print('one edge defect %.3f loss .01 yield %.8f'%(defect,p))

# Untagged one-port reflection. For a uniform square, the sign change
# remains a gate at zero. Perturbing a hopping can close that resonance.
def reflection(x,t,u,gamma=2):
    # t,u are couplings on perpendicular edge pairs
    def r(p,q): return (p-1j*gamma*q)/(p+1j*gamma*q)
    y=x*x-t*t-u*u
    return r(y*y-4*t*t*u*u,x*y),r(y,x)
for bound in [.1,.25,.5]:
    largest=0
    for j in range(1,1001):
        x=j*bound/1000
        a,b=reflection(x,1.,1.)
        loss=abs((a+b)/2)**2
        y=x**6*(x*x-2)**2
        assert abs(loss-y/(64+y))<1e-10
        largest=max(largest,loss)
    print('wide band %.2f min pass %.10f'%(bound,1-largest/2))
for eps in [0.,.001,.01,.05,.1]:
    a,b=reflection(.001,1.,1.+eps)
    print('x=.001 imbalance %.3f pass %.8f'%(eps,1-abs(a+b)**2/8))
# Small monitoring and uniform loss jointly vanish, in units of J/hbar.
# In the stationary dark-population equation D=(B+D)/2 - loss*D/dephase.
r=sqrt(5)
for ratio in [0.,.5,1.,10.]:
    target=r+5/r+(.75*r+3/r)/(1+2*ratio)
    for d in [1e-4,1e-5,1e-6]:
        p,m=master([1.]*8,r,ratio*d,d)
        print('ratio %.1f d %.1g mean %.7f limiting %.7f'%(ratio,d,m,target))
        # Scale convergence check to the smallest d below.
        if d==1e-6: assert abs(m-target)<.001
# Clock-free contrast: compare two labeled exits at matched loss.
from math import comb
p0,m0=master(fold,r,.01,0)
p1,m1=master([1.]*8,r,.01,.01)
print("loss ratio %.9f => %.9f as rates vanish together"%((1-p1)/(1-p0),1+(.75*r+3/r)/(3*(r+5/r))))
discord=(1-p1)*p0+(1-p0)*p1
q=(1-p1)*p0/discord
n=1024
count,t=0,n+1
while 40*(count+comb(n,t-1))<=2**n:
    t-=1
    count+=comb(n,t)
pmf=[1.]
for _ in range(n):
    pmf=[(1-q)*a+q*b for a,b in zip(pmf+[0.],[0.]+pmf)]
print('discord %.8f expected pairs %.3f q %.8f t %d size %.8f power %.8f'%(discord,n/discord,q,t,count/2**n,sum(pmf[t:])))
