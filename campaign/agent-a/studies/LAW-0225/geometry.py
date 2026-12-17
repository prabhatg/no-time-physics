import sympy as s
import numpy as np
from flint import arb as A,ctx
ctx.prec=200
# Sign check from Levi-Civita connection.
u,v,x,y=s.symbols("u v x y", real=True)
X=[u,v,x,y]
f=s.Function("f")(u,x,y)
g=s.Matrix([[f,1,0,0],[1,0,0,0],[0,0,-1,0],[0,0,0,-1]])
inv=g.inv()
r=range(4)
def G(a,b,c):
    return sum(inv[a,i]*(g[i,b].diff(X[c])+g[i,c].diff(X[b])-g[b,c].diff(X[i]))/2 for i in r)
def ric(i,j):
    return sum(G(k,i,j).diff(X[k])-G(k,i,k).diff(X[j])+
        sum(G(k,k,l)*G(l,i,j)-G(k,j,l)*G(l,i,k) for l in r) for k in r)
assert g.det()==-1
assert all(s.simplify(ric(i,j)-(f.diff(x,2)+f.diff(y,2))/2*int(i==j==0))==0
           for i in r for j in r)
assert all(G(i,1,j)==0 for i in r for j in r)
p,m=s.symbols('p m',positive=True)
psi=s.Function('psi')(u,x,y)
phi=s.exp(-s.I*p*v)*psi
kg=sum((inv[i,j]*phi.diff(X[j])).diff(X[i]) for i in r for j in r)+m*m*phi
assert s.simplify(kg*s.exp(s.I*p*v)-(-2*s.I*p*psi.diff(u)+p*p*f*psi-psi.diff(x,2)-psi.diff(y,2)+m*m*psi))==0
print('Ricci, null conservation and KG sign passed')
def fmt(z):return f'{float(z):.10g}'
# Unit a. A finite polygon is aligned with the point mass or rotated by half a step.
print('offset N, ideal, aligned, rotated, relative-to-full-span errors')
L=A(2).log()
for t in ['0','.25','.9','.99','1','1.01','1.5','2','4']:
    z=A(t)
    d=max(A(2),z).log()-max(A(1),z).log()
    for n in [4,8,16,32,64]:
        def poly(sign):
            return (abs(2**n-sign*z**n).log()-abs(1-sign*z**n).log())/n
        q=poly(-1)
        if t not in ['1','2']:
            b=poly(1)
            print(t,n,*map(fmt,[d,b,q,(b-d)/L,(q-d)/L]))
        else:print(t,n,fmt(d),'singular',fmt(q),'singular',fmt((q-d)/L))
# Distinguish exponent of mean from mean of exponents. Diagnostic midpoint sums.
for z in [.25,.9,.99,1.01,1.5,4]:
    for n in [4096,8192]:
        a=np.exp((np.arange(n)+.5)*2j*np.pi/n)
        P=np.log(abs((2*a-z)/(a-z)))*np.pi/(3*np.log(2.))
        avg=np.mean(np.exp(1j*P))
        analytic=np.log(max(2,z)/max(1,z))*np.pi/(3*np.log(2.))
        assert abs(np.mean(P)-analytic)<1e-11
        print('ray',z,n,*map(fmt,[analytic,abs(avg),np.angle(avg),abs(avg-np.exp(1j*analytic))]))
E=(A.pi()/3/(4*L*A('.001'))).sqrt()
p=A('.001')*E
a=A(10)**6
R=a/4
chi=4*E*p*L
assert (chi-A.pi()/3).contains(0)
print('Planck screen E,p,chi,4E/(a−R),wavelength scale 1/(pa)',*map(fmt,[E,p,chi,4*E/(a-R),1/(p*a)]))
for eps in ['.0001','.001','.002','.005','.01','.02']:
    d=A(eps)
    # equal duration, narrow annular meter area 4πa² eps, source area πa²/16
    ratio=p/E/(64*d)
    phase=((1+d)/(1-d)).log()/L
    print('relative half-width, peak stress ratio, worst unpaired radial phase fraction',eps,fmt(ratio),fmt(phase),ratio<A('.01') and phase<A('.01'))
# Gauss check for an off-axis point against a narrow regularized annulus pair.
for t in ['0','.25','.9','.99','1','1.01','1.5','2','4']:
    z=A(t)
    vals=[]
    for j in range(-10,11):
        radius=1+A(j)/5000
        h=(max(2*radius,z)/max(radius,z)).log()
        assert h>A('-1e-45') and h<L+A('1e-45')
        vals.append(h)
    print('matched annuli sample',t,fmt(sum(vals)/21/L))
