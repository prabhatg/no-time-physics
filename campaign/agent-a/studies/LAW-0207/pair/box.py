from pair import *
from cuts import loop
@lru_cache(None)
def box(i,j):
    u=A(1)/(i*i);v=A(1)/(j*j)
    def fn(t,an):
        a=t*t+(1-t)*u;b=t*t+(1-t)*v
        x=(1-t)/a if i==j else (a/b).log(analytic=an)/(u-v)
        return t*((2*t*t+4*t-4)*(1-t)/(a*b)-4*x)
    return q*q*integral(fn)/(16*A.pi()**2)
@lru_cache(None)
def correction(M):
    ask(box(M,1),box(1,M))
    return box(M,M)+box(M,1)/8+box(1,1)/256
@lru_cache(None)
def width(M,tag):
    mu=1/A(M)
    m=A(tag)/100
    ans=A(0)
    for a,b,k in ((mu,mu,0),(mu,A(1),1),(A(1),A(1),2)):
        if tag*(M if k!=2 else 1)<=100*([2,1+M,2][k]):continue
        c=q*loop(m,a,b)/(2*A.pi()**2*4**k)
        phase=(m*m-(a+b)**2)*(m*m-(a-b)**2)
        ans+=(2 if k==1 else 1)*c*c*phase.sqrt()**3/(64*A.pi()*m**3)
    return ans/(2-m)
def kernel(D,f,M,n,mode):
    size=D.nrows();k=correction(M)
    y=[]
    for i in range(size):
        r=2*(A(2*(i//(size//n))+1)/(2*n))**2
        y.append(f[i,0]/(1+r*r)**mode)
    y=arb_mat([[z] for z in y])
    return y*y.transpose()*(k/2)
if __name__=='__main__':
    for M in [2,4]:
        print('box',M,*ticks(box(M,M),box(M,1),box(1,1),correction(M)))
        for tag in (150,199):
            print('unit width/gap',M,tag,*ticks(width(M,tag),100*width(M,tag)))
