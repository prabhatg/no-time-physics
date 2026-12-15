from fractions import Fraction as F
from collections import Counter
from math import factorial

def dim(p,q):return (p+1)*(q+1)*(p+q+2)//2

def chars(N):
    v=Counter({(0,0):1})
    terms=[]
    for n in range(N+1):
        assert sum(dim(*key)*k for key,k in v.items())==6**n
        assert v[1,0]==v[0,1]
        terms.append((v[0,0],v[1,0],v[1,1]))
        nxt=Counter()
        for (p,q),k in v.items():
            for i,j in ((1,0),(-1,1),(0,-1),(0,1),(1,-1),(-1,0)):
                if p+i>=0 and q+j>=0:nxt[p+i,q+j]+=k
        v=nxt
    return terms

def enclose(beta,N,channel):
    powers=chars(N)
    den=sum((beta/6)**n*a[0]/factorial(n) for n,a in enumerate(powers))
    num=sum((beta/6)**n*a[channel]/(factorial(n)*[1,3,8][channel]) for n,a in enumerate(powers))
    tail=beta**(N+1)/factorial(N+1)/(1-beta/(N+2))
    return num/(den+tail),(num+tail)/den

def bounds(a,b):
    assert a>0 and b>=a and (b-a)*10**16<a
    k=19
    while a*10**k<10**18:k+=1
    u,v=int(a*10**k),int(b*10**k)+1
    assert (v-u)*10**16<u
    return f'[{u},{v}]*10^-{k}'

if __name__=='__main__':
    for beta in (F(1,2),F(1)):
        for c in (1,2):
            x,y=enclose(beta,24,c)
            i,j=enclose(beta,32,c)
            assert x<=i<=j<=y
            print('beta',beta,'rep dimension',[1,3,8][c])
            for m,n in [(1,1),(1,2),(2,2),(4,4)]:
                print(m,n,bounds(i**(m*n),j**(m*n)))
            if c==1:
                print('rival',bounds(i*i+F(1,1800),j*j+F(1,1800)))
