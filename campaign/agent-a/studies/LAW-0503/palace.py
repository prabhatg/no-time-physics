"""Exact Taylor check of the period threshold, in the two-axis plane and in space."""
from fractions import Fraction as F
from math import factorial
from itertools import product
from words import total
from collections import Counter
# Exact coefficients up to t^6 of scalar spin lift, k=t*d.
def scalar(w,d):
    v=[[0]*7 for i in range(4)]
    v[0][0]=F(1)
    for a in w:
        j='xyz'.index(a.lower())+1
        h=F((1 if a.islower() else -1)*d[j-1],2)
        new=[[0]*7 for i in range(4)]
        for b in range(7):
            f=(-1)**(b//2)*h**b/factorial(b)
            if not f:continue
            for i in range(4):
                target=i if b%2==0 else j^i
                sign=1 if b%2==0 or i==0 or (i-j)%3==1 else -1
                for p in range(7-b):
                    new[target][p+b]+=f*sign*v[i][p]
        v=new
    return v[0]
def deficit(w,d):
    M=total(w)[0]
    assert total(w)[:3]==(M,)*3
    r=sum(x*x for x in d)
    out=scalar(w,d)
    for i in range(0,7,2):
        out[i]-=F(-M*M*r,4)**(i//2)/factorial(i)
    return out
def triples(half):
    m=total(half)[0]
    x=y=s=0
    for a in half:
        h=1 if a.islower() else -1
        if a.lower()=='x':s+=h*y*(m-y);x+=h
        if a.lower()=='y':s+=h*x*(m-x);y+=h
    assert x==y and s%2==0
    return s
def count(m,steps):
    # Signed half-words on x,y with net (m,m). A z leg can be inserted without affecting xy.
    C=Counter({(0,0,0):1})
    for i in range(steps):
        new=Counter()
        for (x,y,s),n in C.items():
            for a,b in [(1,0),(-1,0),(0,1),(0,-1)]:
                if abs(x+a-m)+abs(y+b-m)<=steps-i-1:
                    new[x+a,y+b,s+a*y*(m-y)+b*x*(m-x)]+=n
        C=new
    assert all(s%2==0 and (m**3==3*s)<= (m%6==0) for x,y,s in C)
    return sum(C.values()),sum(n for (x,y,s),n in C.items() if 3*s==m**3)
def main():
    print('M, half xy length, count, zero plane cubic')
    for m in range(1,7):
        print(2*m,2*m+8,*count(m,2*m+8))
    for m in range(1,6):
        for a in set(''.join(l) for l in product('xy',repeat=2*m) if l.count('x')==m):
            half=a+'z'*m
            d=deficit(half+half[::-1],(1,1,0))
            assert d[4]==F(m*(m**3-3*triples(half)),6)
    P='xyzzyx'
    word=P*4+''.join(a.upper()*2 for a in P)+P*4
    print('balanced order4',len(word),total(word),'half xy triples',triples(word[:30]))
    for u in [(1,0,0),(1,1,0),(1,1,1),(2,-1,3),(1,3,-2)]:
        d=deficit(word,u)
        assert not any(d[:6])
        # scalar difference A*t^6 gives relative phase speed shift -4A/(M^2 |u|^6)*r^4
        print(u,'sixth scalar residual',d[6],'relative phase speed coefficient',-4*d[6]/(144*sum(x*x for x in u)**3))
if __name__=='__main__':main()
