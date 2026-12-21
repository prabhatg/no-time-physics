"""Synthetic elastic spin-zero model. No real free decay assumed."""
from math import exp, sqrt, pi, erf
from numpy.polynomial.legendre import leggauss

points,weights=leggauss(64)
def quad(f,a,b):
    return sum(w*f((b+a+(b-a)*s)/2) for s,w in zip(points,weights))*(b-a)/2

def near(a,b):
    assert abs(a-b)<1e-10,(a,b)

def form(w,h,d):
    M=2+1.5*w-.05
    Q=h*sqrt(w)
    E=sqrt(M*M+Q**2/4)
    F=exp(-h*h/8)
    I0=sqrt(2*pi)/h*erf(h/sqrt(8)) if h else 1.
    I2=(I0-F)/(h*h) if h else 1/12
    near(I0,quad(lambda s:exp(-h*h*s*s/2),-.5,.5))
    near(I2,quad(lambda s:s*s*exp(-h*h*s*s/2),-.5,.5))
    particle=w*F/2
    bond=-w*(I0-h*h*I2)/2
    near(particle+bond,0)
    if not h: assert particle>.004
    rho=(2+.75*w)*F+(.75*w-.05)*I0-w*h*h*I2/4+d*Q**2*F/2
    D=2*E*(I2+d*F)
    A=(E*rho-Q**2*D/4)/(E*E)
    xx=particle-w*I0/2-d*Q**2*F/2
    near(xx,-Q**2*D/(4*E))
    near(2*E*rho,2*E*E*A+Q**2*D/2)
    if h==0:
        near(A,1)
        near(D,2*M*(1/12+d))
    for fac in (1,3,128):
        u=(fac+1/fac)/2
        z=(fac-1/fac)/2
        # Boost of (rho, xx, xx, 0) along the transfer axis
        B=2*E*((u*u+z*z)*rho+2*xx)
        t=-Q*Q
        scalar=(4*(u*E)**2-2*M*M+t/2)*A+((z*Q)**2+t/2)*D
        near(B/(fac*fac),scalar/(fac*fac))
        near((u*u-z*z)*rho-2*xx,rho-2*xx)
    return A,D

for w in (.01,.02):
    M=2+1.5*w-.05
    print('omega M residual_mass_error_if_binding_omitted integrated_unbalanced_trace',w,round(M,5),round(2-M,5),1.5*w)
    print('QL A Dpoint_minus1 Dpoint_minus_half Dpoint_zero')
    for h in (0,.125,.5,1,2,4):
        R=[form(w,h,d) for d in (-1,-.5,0)]
        near(R[0][0],R[1][0])
        near(R[0][0],R[2][0])
        if not h: near(R[2][1]-R[0][1],2*M)
        print(h,'%.9f'%R[0][0],*['%.9f'%r[1] for r in R])
    print('x QL A Dpoint_minus1 B_over_E2_infinite_boost')
    for x in (.5,.8,.95,.99,1):
        Q=M*(1-x)/sqrt(x)
        h=Q/sqrt(w)
        E=sqrt(M*M+Q**2/4)
        near((E-Q/2)/(E+Q/2),x)
        near(-Q*Q,-M*M*(1-x)**2/x)
        if x==.5: assert h>1
        if x==.99:assert h<1
        A,D=form(w,h,-1)
        print(x,*['%.9f'%i for i in (h,A,D,(1+x)**2*A+(1-x)**2*D)])

print('formal massless D full_weight half0_minus_Dirac half1_minus_Dirac')
fermion=lambda x:4*x*(1+x)**2
for y in (0,.5,(-5+2*sqrt(10))/3,(-5-2*sqrt(10))/3):
    scalar=lambda x:(4*x+y*(1-x)**2)**2
    total=quad(scalar,0,1)
    left,right=[quad(lambda x:scalar(x)-fermion(x),a,a+.5) for a in (0,.5)]
    near(total,16/3+2*y/3+y*y/5)
    near(total-left-right,17/3)
    if y==.5:
        for x in (0,.125,.25,.5,.875,1):
            near(fermion(x)-scalar(x),-(1-x)**4/4)
    elif y:
        near(total,17/3)
        assert abs(left)>.001 and abs(right)>.001
    print(*['%.9f'%v for v in (y-1,total,left,right)])
print('elastic, improvement, boost and collinear controls passed')
