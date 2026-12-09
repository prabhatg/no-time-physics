"""Fixed-grid quadrature and an explicit vector initial value integrator."""
import math
def simpson(f,a,b,n):
    h=(b-a)/n
    return h*(f(a)+f(b)+sum((4 if i%2 else 2)*f(a+i*h) for i in range(1,n)))/3
def rk(f,a,b,state,n):
    h=(b-a)/n;s=list(state)
    def step(v,k,q):return [x+q*y for x,y in zip(v,k)]
    for i in range(n):
        t=a+i*h; k=f(t,s);q=f(t+h/2,step(s,k,h/2));r=f(t+h/2,step(s,q,h/2));z=f(t+h,step(s,r,h))
        s=[u+h*(v+2*w+2*x+y)/6 for u,v,w,x,y in zip(s,k,q,r,z)]
    return s
def bisect(f,lo,hi,n=47):
    flo=f(lo);fhi=f(hi)
    if flo==0:return lo
    if fhi==0:return hi
    if flo*fhi>0:raise ValueError((lo,hi,flo,fhi))
    for i in range(n):
        mid=(lo+hi)/2;fm=f(mid)
        if flo*fm<=0:hi=mid
        else:lo=mid;flo=fm
    return (lo+hi)/2
