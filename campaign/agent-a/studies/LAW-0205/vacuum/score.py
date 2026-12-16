from flint import arb as A, acb as B, ctx
from guards import X,S,D,C,G
ctx.prec=230
XX=list(map(lambda x:A(str(x)),X))
B0=8*A(2).log()/3
def tick(z):
    i=(10**12*z).floor().unique_fmpz()
    assert i is not None,z
    return int(i)
def F(t):
    return sum(c*(x+t)**2*(x+t).log() for c,x in zip(C,XX))/2
def N(t):
    return sum(int(d)*(x+t)*(x+t).log() for d,x in zip(G,XX))
def integrate(fn):
    a=B.integral(fn,0,1,abs_tol=1e-25,rel_tol=1e-24)
    assert a.imag.contains(0)
    return a.real
def p(Q,x,s,d):
    if x==0:
        return 4*Q*A(4).log()*(s+3*d)/(30*B0)
    def kernel(u,analytic):
        g=1-u*u
        a=4*x+Q*g
        b=4*x+4*Q*g
        if not (a.real>0 and b.real>0):return B('nan')
        return (s*u**5+d*u**3*(5-2*u*u))/30*8*x*u/(a*b)
    return 12*Q*Q*integrate(kernel)/B0
def cut(t,x,s,d):
    if t<=4*x:return A(0),A(0)
    u=(1-4*x/t).sqrt()
    return (s*u**3+2*d*u*(3-u*u))/3,(s*u**5+d*u**3*(5-2*u*u))/30

def weights(L):
    Y=A(L*L)
    T=[A(0),Y,Y/2,Y/4]
    _,f,g,h=map(F,T)
    _,u,v,w=map(N,T)
    det=(g-f)*(u-w)-(f-h)*(v-u)
    assert abs(det)>0
    b=(f*(u-w)-u*(f-h))/det
    c=(u*(g-f)-f*(v-u))/det
    a=1+b-c
    W=[A(1),-a,b,-c]
    for rem in (sum(W),sum(w*F(t) for t,w in zip(T,W)),sum(w*N(t) for t,w in zip(T,W))-3*B0):
        assert rem.contains(0) and abs(rem)<A('1e-33')
    return Y,T,W,det,f,u

def run(L):
    Y,T,W,det,f,u=weights(L)
    _,a,b,c=W
    a,c=-a,-c
    print('fit',L,*map(tick,[a,b,c,det*Y**3,-f,-u]),sep=',')
    Z=A(0)
    Z1=A(0)
    J,H=A(0),A(0)
    for t,l in zip(T,W):
        for x0,s,d in zip(XX,S,D):
            x=x0+t
            Z-=l*(s+4*d)*x.log()/3
            def field(r,analytic):
                arg=x+r*(1-r)/4
                if not arg.real>0:return B('nan')
                return (s*(1-2*r)**2+8*d*r*(1-r))*arg.log()
            Z1-=l*integrate(field)
            j0,h0=cut(4*Y,x,s,d)
            if t!=0:
                J+=l*j0
                H+=l*h0
    print('field',L,*map(tick,[Z,Z1,Z-150*Y.log(),J,H]),sep=',')
    for k in [4,2]:
        Q=A(1)/(k*k)
        base=massless=A(0)
        for t,l in zip(T,W):
            base+=l*sum(p(Q,t+x,s,d) for x,s,d in zip(XX,S,D))
            massless+=l*p(Q,t,2,1)
        print('pair',L,k,*map(tick,[base,massless,base+massless]),sep=',',flush=True)
if __name__=='__main__':
    print('# after integer labels: lower ticks 1e-12')
    print('# fit,L,a,b,c,det*Y^3,one_shift_flat,one_shift_Newton_error')
    print('# field,L,z(0),z(1/4),z(0)-150logY,cutJ_excess,cutT_excess')
    print('# pair,L,1/k,p,delta_p_massless,p_total')
    print('# match,BD_length')
    assert F(0).contains(0) and (N(0)-3*B0).contains(0)
    bd=3*(4/A(6).sqrt())/(4*A.pi())
    print('match',tick((1/(6*B0*bd)).sqrt()),sep=',')
    for cutoff in [4,8,16,64,128]:run(cutoff)
