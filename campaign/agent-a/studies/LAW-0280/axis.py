"""Independent temporal residues and complex-strip certificate. python-flint."""
from flint import arb as R,ctx
from itertools import combinations_with_replacement
ctx.prec=112
def show(*l):print(*(v.str(10) if isinstance(v,R) else v for v in l))
def table(n,scales):
 p=R.pi()
 w=[1]+[2]*(n//2-1)+[1]
 cos=[(p*(2*i)/n).cos() for i in range(n//2+1)]
 sin2=[1-x*x for x in cos]
 z=[4*(q/2).sin()**2 for q in scales]
 mass=[R(0),R(0)]
 total=[[R(0) for i in range(3)]for j in z]
 for i,j,k in combinations_with_replacement(range(n//2+1),3):
    mult=(1 if i==k else 3 if i==j or j==k else 6)*w[i]*w[j]*w[k]
    x,y,t=cos[i],cos[j],cos[k]
    u,v,h=sin2[i],sin2[j],sin2[k]
    b=R(17)/4-x-y-t
    s=u+v+h
    c=(b*b+1+s)/(2*b)
    d=c*c-1
    a=b-c
    # Average over 3 axes and unordered transverse pairs.
    sumdot=u*(a+x)*(a+x)+v*(a+y)*(a+y)+h*(a+t)*(a+t)
    J=3*d-sumdot
    X=2*d*s-4*(u*v+v*h+h*u)
    P=2*d*s-((u-v)*(u-v)+(v-h)*(v-h)+(h-u)*(h-u))
    f=mult*c/(6*n**3*b*b*d*d*d.sqrt())
    if n==192:
        e=d.sqrt()
        for l,term in enumerate([X,P]):
            mass[l]+=mult*(-2*term*c/e-(2*a*e)*2*s)/(3*n**3*b*b*d)
    for out,zz in zip(total,z):
        g=f/(1+zz/(4*d))
        for r,vv in enumerate([J,X,P]):out[r]+=g*vv
 return total,mass
def tail(n):
    delta=R(19)/100
    gap=R(5)/4-delta.exp()
    # |S'| <= gap^-2 along real axis 4. |V|<=2 exp(delta)
    return 6*2*(2*delta.exp())**2/gap**4/((delta*n).exp()-1)
for n in [16,32,64,192]:
    scales=[R(0),R('.01'),R('.1'),R('.5'),R(1),R.pi()] if n==64 else [R(0)]
    if n==192:scales.append(R.pi()/2)
    vals,mass=table(n,scales)
    for q,row in zip(scales,vals):show('N',n,'q',q,'A X P',*row)
err=tail(n)
show('tail',err)
a,x,y=[v+R(0,err.upper()) for v in vals[0]]
show('BZ',a,x,y,'P/X',y/x,'split',x-y,'inverse alpha formal',4*R.pi()*a)
assert min(a,x,y)>0 and abs(x-y)>x/1000

for k0,C in zip(mass,[x,y]):
    fixed=k0+R(0,err.upper())
    show('uniform K',fixed,'K+4C',fixed+4*C)
    assert fixed+4*C<0
assert R('0.02349988')<a<R('0.02349991')
assert R('0.01163726')<x<R('0.01163729')
assert R('0.0138554')<y<R('0.01385543')
for guess,q in zip([R('-0.2165214870'),R('-0.2448732129')],mass):
    assert abs(guess-q)<R('1e-8')
diff=vals[1][2]-vals[1][1]+R(0,2*err.upper())
forward=2*(diff+x-y)
central=2*diff+x-y
show('holdout plus minus cross, link and centered',forward,central,'difference',forward-central)
assert abs(forward-central)>R('.002')
