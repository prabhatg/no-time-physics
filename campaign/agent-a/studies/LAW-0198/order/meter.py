"""Separate station, moving-interval and disjoint echo records. Arb 128-bit."""
from flint import arb,ctx
from shared import get
import csv,numpy as np
ctx.prec=128
a=arb
sqrt2=a(2).sqrt()
L=a(6)/25
beta=1/sqrt2
assert (L/(1-beta)+L/(1+beta)-4*L).contains(0)
assert a(74)/100-L>2*L
assert a(74)/100+L<1
D=10**7
def positive(u,v):
    if u>0:return v>=0 or u*u>2*v*v
    return v>0 and 2*v*v>u*u

def member(pt,b,echo):
    # dyadic-independent integer arithmetic in Q[sqrt 2], margins by Arb
    t,x,*tail=map(int,pt)
    t-=D
    length=(24 if echo else 48)*10**5
    offset=(74 if echo else 0)*10**5
    y=x-offset
    s=sum(u*u for u in tail)
    for sign in (-1,1):
        dt=length-sign*t
        phase=sign*b*length//2
        ok=dt>0 and positive(dt**2-s-y*y-2*phase**2,2*phase*y)
        dist=((a(x)/D-a(offset)/D-sign*b*(2*L)*beta)**2+a(s)/D**2).sqrt()
        v=(L if echo else 2*L)-sign*a(t)/D-dist
        assert v>0 if ok else v<0
        if not ok:return 0
    return 1
def geometry(d,n):
    xyz,_=get(d,n,0)
    mask=[set() for j in range(4)]
    for i,pt in enumerate(np.rint(xyz*D).astype('int64')):
        for key,b in enumerate([0,1,-1,0]):
            if member(pt,b,key==3):mask[key].add(i)
    assert not (mask[3]&(mask[0]|mask[1]|mask[2]))
    return list(map(len,mask))
def beat():
    rows={int(s[3]):list(map(int,s[4:])) for s in csv.reader(open('cert.csv'))
          if s[:3]==['768','face','1.0']}
    # Center at midpoint, outward radius.
    def gap(r):
        t,u,_,_,l,h=r
        return a(t+u-l-h,u-t+h-l)/2
    return gap(rows[2])/gap(rows[0])
r=beat()
assert a('0.79')<r<a('0.81')
def ppm(x):
    return int((x*10**6).lower().floor().unique_fmpz())
def window(x,ref):
    if abs(x/ref-1)<a(1)/10:return 1
    assert abs(x/ref-1)>a(1)/10
    return 0
def gate(A,U,B,C):
    t=window(A/U,sqrt2) if U>0 else 0
    c=window(U/C,sqrt2) if C>0 else 0
    k=window(U/B,a(1)) if B>0 else 0
    return np.array([t,c,k,t*c*k],int)

models=['linear','rival','program','kinetic','kin-program','off']
tally={(m,b):np.zeros(4,int) for m in models+['counts'] for b in [1,-1]}
print('beat bracket ppm',ppm(r),-ppm(-r))
for d in [2,4]:
    for n in [128,256,512,1024]:
        A,B,V,C=geometry(d,n)
        print('d n A B+ B- C',d,n,A,B,V,C)
        X,Y,Z,W=[a(k).root(d) for k in (A,B,V,C)]
        q0=a(n-1)/n
        def rate(q):
            return (q.log()/q0.log()*A).root(d)
        for b,v in [(1,Y),(-1,Z)]:
            tally['counts',b]+=gate(X,v,v,W)
        click={}
        for m in models:
            f=beta if m.startswith('kin') else (a(0) if m=='off' else r)
            if m=='rival':f=f*(1-3*(1-f)**2)
            q=q0**(f**d) if 'program' in m else (n-1)/(n-1+f**2)
            U=rate(q) if m!='off' else a(0)
            assert abs(U-X*f)<a(1)/10**4 if 'program' in m else U>=0
            p=1-q**A
            # Independent recursion over every delivered record
            live=a(1)
            hits=a(0)
            for j in range(A):
                hits+=live*(1-q)
                live*=q
            assert (live+hits-1).contains(0) and (hits-p).contains(0)
            click[m]=p
            bits=[]
            for b,v in [(1,Y),(-1,Z)]:
                t=gate(X,U,v,W)
                tally[m,b]+=t
                bits.append(''.join(map(str,t)))
            joint=p*(1-q0**A)*(1-q0**B)*(1-q0**C)
            print(m,'click_ppm',ppm(p),'four_ppm',ppm(joint),*bits)
        contrast=click['linear']-click['rival']
        print('linear minus rival ppm',ppm(contrast))
for (key,b),values in tally.items():
    print('totals',key,b,*values)
