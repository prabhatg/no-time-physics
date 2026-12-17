from matching import *
from vertex import integral
from functools import lru_cache
import matching
old=matching.build
@lru_cache(None)
def partial(n,M,i):
    r=2*((A(2*i+1)/(2*n))**2)
    a=2*(A(i)/n)**2
    b=2*(A(i+1)/n)**2
    E=(1+r*r).sqrt()
    def fun(t,anal):
        y=a+(b-a)*t
        h=(1+y*y).sqrt(analytic=anal)
        v=2*(E*h-1)+A(1)/(M*M)
        z=2*r*y
        return y*((v+z)/(A(1)/(M*M)+2*(r-y)*(r-y)/(E*h+1+r*y))).log(analytic=anal)/(4*r)
    return -(2-1/(E*E))*(b-a)*integral(fun)/(16*A.pi()**2)
def cell(n,N,M,P,omit):
    D,V,f=old(n,N,M,P,omit)
    size=f.nrows()//n
    for i in range(n):
        row=range(i*size,(i+1)*size)
        d=sum(f[j,0]**2 for j in row)
        scale=partial(n,M,i)*(1+4*(A(2*i+1)/(2*n))**4).sqrt()*2/D[i*size,i*size]
        for j in row:
            for k in row:
                V[j,k]=f[j,0]*f[k,0]*scale/d
    return D,V,f
for method in [0,1]:
    matching.build=[old,cell][method]
    for M in ([16,32] if method==0 else [2,16,32]):
        print('cell',method,M,flush=True)
        try:test(10,26,M,0,[4])
        except (np.linalg.LinAlgError,ValueError) as exc:
            print("failed",type(exc).__name__,str(exc))
