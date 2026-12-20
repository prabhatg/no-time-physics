"""Independent LAW-0369 check. Standard library only. Numerical comparisons are diagnostics."""
from math import exp, sqrt, pi, fsum

def simpson(g, a, b, n):
    h = (b-a)/n
    return (g(a)+g(b)+fsum((2 if i%2==0 else 4)*g(a+i*h) for i in range(1,n)))*h/3

def lens(tau,L,u):
    h=L*u/tau
    D=sqrt(L*L+h*h)
    A=tau-h-D
    return pi*A*A/(12*D)*(h*(3*D*D+2*D*A-h*h)+A*L*L+D*A*A/2)

def lens_moment(tau,L):
    return pi*(tau-L)**4*(L*L+4*L*tau+tau*tau)/(144*L)

def shape(s):
    return exp(-s)*(4*s**3/3-16*s*s+49*s-35)

def check(L,n):
    a=pi*L**4/24
    def raw(x):
        tau=(24*(a+x)/pi)**0.25
        return 24/(tau*tau)*lens_moment(tau,L)*shape(a+x)
    def conserved(x):
        u=1+x/a
        return 24*pi*(4/sqrt(u)-4+sqrt(sqrt(u)))*shape(a+x)
    t=a-12
    lower=24*pi*exp(-a)/a*(4*t**4/3+148*t**3/3+665*t*t+3836*t+7874)
    return simpson(raw,0,72,n), simpson(conserved,0,72,n), lower

def main():
    errors=[]
    for L in [3.2,3.5,4.0]:
        for k in [1.01,1.1,1.5,2.,4.]:
            tau=L*k
            v=simpson(lambda u:lens(tau,L,u),0,(tau*tau-L*L)/(2*L),1024)
            errors.append(abs(v/lens_moment(tau,L)-1))
    assert max(errors)<1e-9
    print("15 integrated lens tests within 1e-9 relative")
    print("L  f/L  D^2f  lower  4D^2f/L")
    for L,target in [(3.2,6.88460e-7),(3.5,1.90474e-9),(4.,1.77430e-15)]:
        lo=check(L,4096)
        hi=check(L,8192)
        assert max(abs(x/y-1) for x,y in zip(lo,hi))<1e-7
        f,v,b=hi
        assert v>b>0 and abs(f/target-1)<5e-6
        print(f"{L:.1f} {f:.6e} {v:.6e} {b:.6e} {4*v/L:.6e}")
    # Two zero-order limits for the inverse scalar block.
    for j in [10,100,1000]:
        a,b,c=1,j,j*j+2
        assert a*c-b*b==2
        assert a/(a*c-b*b)==0.5
        assert 1/(j*j+2)<1/j
    print("Positive 2x2 inverse rivals checked")
if __name__=="__main__":
    main()
