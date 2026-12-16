from screen import *
from vertex import vertex
ctx.prec=150

def analytic(Q,an):
    if not Q.real>0:return C('nan')
    T=0
    for w,u in items[0]:
        T+=w*(1+u/Q).log(analytic=an)
    for t,b,p,l,z in items[1]:
        fact=1+t/Q
        h=fact.sqrt(analytic=an)
        if abs(h)>8:
            x=b*b/fact
            # atan series tails beginning with y=b x^11/23
            R=A(0)
            for j in range(10,0,-1):R=(R+A(1)/(2*j+1))*x
            R=b*R+C(0,0).union(C(A(0,1),A(0,1))*(abs(x)**11))
            T+=p*(z-b-fact*R)+l*(z-b-R)
        else:
            y=h/2*((h+b)/(h-b)).log(analytic=an)
            T+=p*(z-fact*y+t*b/Q)+l*(z-y)
    return 1/(1/tree(Q)-delta*Q+delta*Q*T/Z)
def form(r,U,rule):
    # Real part, spectral upper limit U
    b=r/(1+r*r).sqrt()
    B=(1-4/A(U)).sqrt()
    a=(1+b*b)/(2*b)
    eps=A('1e-22')
    out=0
    for left,right,sign in [(eps,b-eps,-1),(b+eps,B,1)]:
        def fn(u,an):
            q2=4*u*u/(1-u*u)
            D=tree(q2) if rule==0 else analytic(q2,an)
            K=B-u+a*(((B-b)/(B+b))*((u+b)/(sign*(u-b)))).log(analytic=an)
            return D*K*8*u/(1-u*u)**2
        w=C.integral(fn,left,right,rel_tol=1e-17,abs_tol=1e-17,eval_limit=300000)
        assert w.imag.contains(0) and w.real.rad()<A('1e-12'),(r,U,w)
        out+=w.real
    return q*out/(8*A.pi()**2)+A(0,A('1e-14'))
if __name__=='__main__':
    for r in [A('.005'),A('.5'),A('1.805')]:
        print(r,form(r,20,1),flush=True)
