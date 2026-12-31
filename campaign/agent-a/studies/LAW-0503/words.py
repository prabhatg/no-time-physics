"""Integer-word census and independent spin lift. Word string in chronological order."""
from collections import Counter
from math import sqrt,sin,cos,atan2
from itertools import product
def update(state,i,h):
    x,y,z,a=state
    v=[x,y,z]
    a+=h*(v[(i-1)%3]-v[(i+1)%3])
    v[i]+=h
    return (*v,a)
def total(w):
    s=(0,0,0,0)
    for a in w:s=update(s,'xyz'.index(a.lower()),1 if a.islower() else -1)
    return s
def census(n):
    C=Counter({(0,0,0,0):1})
    for j in range(n):
        D=Counter()
        for state,m in C.items():
            for i,h in product(range(3),[-1,1]):
                t=update(state,i,h)
                if sum(abs(k-1) for k in t[:3])<=n-j-1:D[t]+=m
        C=D
    A=Counter({s[3]:m for s,m in C.items()})
    assert min(map(abs,A))==1 and all(a%2 and A[a]==A[-a] for a in A)
    print(n,sum(A.values()),'abs area range',1,max(A),'abs one',A[1]+A[-1])
def mul(q,r):
    a,b,c,d=q
    e,f,g,h=r
    return (a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,a*g+c*e+d*f-b*h,a*h+d*e+b*g-c*f)
def angle(k,w,h=1):
    q=(1,0,0,0)
    for a in w:
        i='xyz'.index(a.lower())
        r=h*k[i]/2*(1 if a.islower() else -1)
        v=[cos(r),0,0,0]
        v[1+i]=sin(r)
        q=mul(v,q)
    return 2*atan2(sqrt(sum(x*x for x in q[1:])),abs(q[0]))
if __name__=='__main__':
    for n in range(3,16,2):census(n)
    for w in ['xyz','zyx','xyXYxyz','xyXYxyXYxyz','xyzzyx']:
        r=.0001
        k=[r/sqrt(3)]*3
        a=total(w)[3]
        split=(angle(k,w)-angle(k,w,-1))/r**2
        assert abs(split+a/sqrt(27))<1e-7
        print(w,a,'phase split / r^2 %.7f'%(0 if abs(split)<1e-10 else split))
    for b in [(1,0,0),(1,1,0),(1,1,1),(2,-1,3)]:
        w='xyzzyx'
        n=[x/sqrt(sum(y*y for y in b)) for x in b]
        r=.001
        k=[r*u for u in n]
        assert abs(angle(k,w)-angle(k,w,-1))<1e-14
        e=sum(n[j]**2*n[(j+1)%3]**2 for j in range(3))/6
        measured=(r-angle(k,w)/2)/r**3
        assert abs(e-measured)<1e-7
        print(b,'symmetric angle deficit / r^3 %.7f'%(0 if abs(measured)<1e-8 else measured))
