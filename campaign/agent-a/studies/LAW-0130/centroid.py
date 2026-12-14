"""Exact tensor integrals, independent cubature, flavor and stress checks."""
import sympy as s
import numpy as np
from csv import writer
from itertools import product
R=s.Rational
x=s.Symbol('x')
# h=product b, support [-1,1]^3. Gram for b,b',b'' with unit scale.
b=(1-x*x)**5
d=[s.diff(b,x,i) for i in range(3)]
G=s.Matrix(3,3,lambda i,j:s.integrate(d[i]*d[j],(x,-1,1)))
I=G[1,1]**2*G[0,0]
L=I+G[2,2]*G[0,0]**2
D0=G[0,0]**2*G[1,1]
print('Gram',G,'I',I,'L',L)
# Independent direct integral of D × (-curl D), without Gauss integration by parts
def grid(n):
    u,w=np.polynomial.legendre.leggauss(n)
    X,Y,Z=np.meshgrid(u,u,u,indexing='ij')
    W=w[:,None,None]*w[None,:,None]*w[None,None,:]
    def v(u,j):
        t=1-u*u
        return (t**5,-10*u*t**4,10*t**3*(9*u*u-1),240*u*t*t*(1-3*u*u))[j]
    def h(i,j,k):return v(X,i)*v(Y,j)*v(Z,k)
    def integ(t):return (W*t).sum()
    for l in [-2,-1,0,1,2]:
        dx=h(0,1,0)+l*h(1,1,0)
        dy=-l*h(2,0,0)
        rho=h(1,1,0)
        cz=-l*h(3,0,0)-h(0,2,0)-l*h(1,2,0)
        F=integ(rho*dx)
        P=-integ(dy*cz)
        N=integ(dx**2+dy**2)
        err=max(abs(F-float(l*I)),abs(P+F),abs(N-float(D0+l*l*L)))
        yield n,l,F,P,N,err
with open('quadrature.csv','w') as out:
    wr=writer(out,lineterminator='\n')
    wr.writerow(['order','lambda','force','Pdot_EM','normD2','max_abs_error'])
    for n in [6,8,10,11,16,24,36]:
        rows=list(grid(n));wr.writerows(rows)
        err=max(k[-1] for k in rows)
        if n>=11:assert err<1e-9
        print('order',n,'error',format(err,'.6g'))
# Compact scalar cutoff f=product of 1 on [-1,1], smoothstep on [1,2]
z=x**5*(126-420*x+540*x**2-315*x**3+70*x**4)
F0=2*(1+s.integrate(z*z,(x,0,1)))
F1=2*s.integrate(z.diff(x)**2,(x,0,1))
with open('force.csv','w') as out:
    wr=writer(out,lineterminator='\n')
    wr.writerow(['speed_squared','lambda','H','Pdot_scalar_x','H_Xddot','Xddot','normalized','optimum_lambda'])
    for c,l in product([R(16,25),1,R(34,25),R(23,25),R(27,25)],[-2,-1,0,1,2]):
        H0=(I+3*c*F1*F0**2+D0)/2
        H=H0+l*l*L/2
        acc=(c-1)*l*I
        if l:assert acc/(l*I)==c-1
        wr.writerow([c,l,H,l*I,acc,float(acc/H),c-1 if l else 'NA',float(s.sqrt(2*H0/L))])
# Full exact K,S example. Normalization matrix U with K=UU^T.
U=s.Matrix([[2,1],[1,1]])
K=U*U.T
for d in [s.eye(2),s.Matrix([[1,R(9,25)],[R(9,25),1]])]:
    S=U.T.inv()*d*U.inv()
    assert (K*S).charpoly().all_coeffs()==d.charpoly().all_coeffs()
    print('K,S',K,S,'spectrum',d.eigenvals())
with open('flavor.csv','w') as out:
    wr=writer(out,lineterminator='\n')
    wr.writerow(['dimension','independent_entries','diagonal_defect','off_diagonal','lowest','other','max_pair_defect','pairs_pass_0.08'])
    for n in [2,4,8,16,32,64,256,1024,4096]:
        g=R(9,25*(n-1))
        # act on all-ones and complementary zero-sum subspace
        low=1-g*(n-1)
        high=1+g
        assert low==R(16,25) and low+(n-1)*high==n
        a=np.arange(n,dtype=np.int64)*2-(n-1)
        for vec,ev in [(a,high),(np.ones(n,dtype=np.int64),low)]:
            q=25*(n-1)
            assert np.all((q+9)*vec-9*vec.sum()==int(ev*q)*vec)
        wr.writerow([n,n*(n+1)//2,0,-g,low,high,g,int(bool(g<=R(2,25)))])
# Maxwell and P^4 test for parallel E=e, B=b and transverse propagation
e,b=s.symbols('e b',real=True)
lag=(e**2-b**2)/2+(e*b)**4/100
D=lag.diff(e);H=-lag.diff(b);eng=e*D-lag
with open('bias.csv','w') as out:
    wr=writer(out,lineterminator='\n')
    wr.writerow(['e','b','D','H','energy','longitudinal_pressure','transverse_pressure','D_e','D_b','H_b','v2_ordinary','v2_extra'])
    for E,B in product([0,R(1,2),1],repeat=2):
        vals=[s.expand(t).subs({e:E,b:B}) for t in (D,H,eng,-eng,b*H+lag,D.diff(e),D.diff(b),H.diff(b))]
        # extraordinary v² = (1-Lpp e²)/(1+Lpp b²)
        k=R(12,100)*(E*B)**2
        v2=(1-k*E**2)/(1+k*B**2)
        assert v2==vals[-1]/vals[-3] and v2>0
        wr.writerow([E,B,*vals,1,v2])
with open('loop.csv','w') as out:
    wr=writer(out,lineterminator='\n');wr.writerow(['n','mix','neutral','charged','shift'])
    for n,g in product(range(-10,11),[0,R(1,4)]):
        energy=lambda a,b,c:a*a+b*b+c*c+2*g*(a*b+b*c)
        N=energy(n,-n,-n);A=energy(n+2,1-n,1-n)
        assert N==3*n*n and A-N==6+6*g*(1-n)
        wr.writerow([n,g,N,A,A-N])
print('exact matrix, mixed invariants, flux checks passed')
