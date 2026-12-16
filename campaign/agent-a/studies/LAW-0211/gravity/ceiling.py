from rates import *
# Dual upper M0 at fixed total matter stress.
def cost(m,k):
    s=A(0)
    def pay(a,x,c,d,j,h,n):
        y=(1-a/x).sqrt()
        v=y.atanh()
        b=x*y**3-3*a*(v-y)
        e=x*y**5-5*a*(v-y-y**3/3)
        return n*(weights(a,x,c,d)[0]-k*(b*j+e*h))
    for u,p,r in [(2,64,0),(4,0,64),(8,84,0),(16,0,11),(32,2,0)]:
        a=A(u);l=p-(62 if u==8 else 0)
        if p:y=10*A(l)/(p*k)
        else:y=(5*k+20-((5*k+20)**2-480*k).sqrt())/(4*k)
        assert 0<y<1
        s+=pay(a,a/(1-y),2*A(r),A(l-2*r)/3,A(5*r)/30,A(p-2*r)/30,1)
    for M,r,n in visible:
        y=12*r/(k+4*r)
        a=4*M**2
        s+=pay(a,a/(1-y),2*r,-2*r/3,A(1)/6,A(0),n)
    a=4*m*m
    s+=pay(a,a/(1-12/k),A(2),A(0),A(1)/6,A(0),5)
    return s+k*(B-P)
if __name__=='__main__':
    M,*_=inputs()
    for k in [14,15,16,17,18,19,20,24,30,40,60]:
        pr('k='+str(k),cost(M,A(k)))
