"""Cubic average. Independently check the static shear gradient."""
from itertools import combinations_with_replacement
from flint import arb as A,ctx
ctx.prec=145
for line in open('result.log'):
    k,w,l,*pairs=line.split()
    if k!='shear':continue
    w,l=int(w),int(l)
    a=2*A.pi()/w
    M=[((2*(j*A.pi()/l).sin()/a)**2,((2*j*A.pi()/l).sin()/a)**2,
        2 if 0<j<l//2 else 1) for j in range(l//2+1)]
    n=hh=nn=A(0)
    for i,j,k in combinations_with_replacement(range(len(M)),3):
        x,p,b=M[i]
        y,q,c=M[j]
        z,r,d=M[k]
        t=1+x+y+z
        e=t.sqrt()
        weight=(b*c*d*(1 if i==k else 3 if i==j or j==k else 6))/(8*t*e)
        n+=weight*(4*t+2)*(3*t-p-q-r)/t
        nn+=weight*((t-p)*(t-p)+(t-q)*(t-q)+(t-r)*(t-r))/(2*t*t)
        hh+=weight*10*((x-y)*(x-y)*r+(x-z)*(x-z)*q+(y-z)*(y-z)*p)/(t*t)
    n/=3*l**3
    nn/=3*l**3
    hh/=3*l**3
    assert int(pairs[8])<hh*10**9<int(pairs[9])
    assert n>0 and hh>0 and nn>0
    def tick(x):return int((10**9*x).floor().unique_fmpz())
    print(w,*map(tick,[n,hh,nn,n/hh]))
