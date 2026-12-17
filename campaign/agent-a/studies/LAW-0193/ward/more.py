"""Direct signed expansion in spectator moments, not D/A rearrangement."""
from math import comb
def conv(x,y):
    return [sum(comb(n,k)*x[k]*y[n-k] for k in range(n+1)) for n in range(min(len(x),len(y)))]
D=320
x=[comb(2*k,k) for k in range(D+35)]
for m in [0,1]:
    y=conv(conv(x,x),x[m:])
    for h in (0,2,4,8,16,24,32):
        t=[sum(comb(h,k)*(-1)**k*y[n+k]*32**(h-k) for k in range(h+1)) for n in range(D)]
        p=2+2*m+h
        for j in range(3):
            L=conv([comb(2*k+2*m,k+m+j) for k in range(D)],t)
            val=0
            for n,a in enumerate(L):
                val=32*val+a*comb(p-1+n,n)
            # a^2 x1 x2 / A^4 supplies 1/1024 times walk counts
            l=val*10**16//(32**(D-1+h)*1024**m)
            print(m,h,j,l-1,l+3)
