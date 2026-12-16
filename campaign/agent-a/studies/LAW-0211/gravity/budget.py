from rates import *
def cap(m,k,w):
    # charge z(0) and stress dual
    s=A(0)
    cuts=[]
    def pay(a,c,d,j,h,n):
        v=1+w/a
        # β⁻¹ [J(1+w/t)−kT]
        u=v*c
        b=v*d-c*w/a-k*j
        e=-w*d/a-k*h
        assert u+b+e<0
        y=2*u/((b*b-4*u*e).sqrt()-b) if u>0 else -b/e
        assert 0<y<1 and (u+b*y+e*y*y).contains(0)
        x=a/(1-y)
        cuts.append(x)
        q=y.sqrt()
        f=q.atanh()
        l=x*q**3-3*a*(f-q)
        r=x*q**5-5*a*(f-q-q**3/3)
        return n*(weights(a,x,c,d)[0]+w*at0(a,x,c,d)-k*(l*j+r*h))
    for u,p,r in [(2,64,0),(4,0,64),(8,84,0),(16,0,11),(32,2,0)]:
        a=A(u);l=p-(62 if u==8 else 0)
        s+=pay(a,2*A(r),A(l-2*r)/3,A(5*r)/30,A(p-2*r)/30,1)
    for M,r,n in visible:
        a=4*M**2
        s+=pay(a,2*r,-2*r/3,A(1)/6,A(0),n)
    kh=k; k=k*(m.lower()/m.upper())**2
    s+=pay(4*m.upper()**2,A(2),A(0),A(1)/6,A(0),5)
    return s+kh*(B-P)-w*Z
if __name__=='__main__':
    M,*_=inputs()
    for w in [1,4,16,64,128,256,512,1024,4096,16384]:
        vals=[cap(M,A('16.052')*w+d,A(w)) for d in [16,32,48,64,80,96,112]]
        pr('w='+str(w),*vals)
