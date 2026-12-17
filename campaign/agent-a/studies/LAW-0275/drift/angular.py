"""DESI DR2 AP and common-scale concavity tests, conditional on printed data."""
from math import comb
from flint import arb as A, ctx
ctx.prec=250
root2=A(2).sqrt()
def show(label,*args):
    print(label,*[x.str(10) if isinstance(x,A) else x for x in args])
def tail(z):
    return (z/root2).erfc()/2
def sigma(p):
    assert 0<p<1
    # p strictly interior. Inverse erfc by monotone bisection.
    a,b=A(-15),A(15)
    for _ in range(80):
        m=(a+b)/2
        if tail(m)>p:a=m
        elif tail(m)<p:b=m
        else:raise ArithmeticError('insufficient precision')
    return a.union(b)
def survival(x,n):
    if x==0:return A(1)
    assert x>0
    t=x/2
    q=[A(0),t.sqrt().erfc()]
    for i in range(2,n+1):
        r=A(i)/2
        q.append(q[i-2]+(-t).exp()*t**(r-1)/r.gamma())
    return sum(comb(n,j)*q[j] for j in range(1,n+1))/(2**n)
def joint(name,r):
    D=sum((a*a for a in r if a>0),A(0))
    assert all(a>0 or a<0 for a in r)
    p=survival(D,len(r))
    show(name+' D p',D,p)
    if p<1:show(name+' Z',sigma(p))
rows=[[A(x) for x in l.split()] for l in open('../sky/pairs.dat') if l[0]!='#']
r=[];inputs=[]
for z,m,dm,h,dh,c in rows:
    u=(1+z).log()
    k=(1+z)*u
    ratio=m/h
    e=(dm**2+(ratio*dh)**2-2*c*ratio*dm*dh).sqrt()/h
    b=(dm**2+(k*dh)**2-2*c*k*dm*dh).sqrt()
    r.append((k*h-m)/b)
    show('z ratio err bound Zdelta Zlinear',z,ratio,e,k,(k-ratio)/e,r[-1])
    inputs.append((m/u,(dm/u)**2,h*(1+z),(dh*(1+z))**2,c*dm*dh*(1+z)/u))
joint('all',r)
joint('train',r[:-1])
joint('reserve',r[-1:])
def pair(i,j):
    m,d,h,e,c=inputs[i]
    M,D,H,E,C=inputs[j]
    return (M-m)/(d+D).sqrt(),(H-h)/(e+E).sqrt(),(M+H-m-h)/(d+D+e+E+2*c+2*C).sqrt()
a,b,s=pair(0,2)
show('first to third Z transverse,radial,equal',a,b,s)
show('equal raw p, Bonferroni p',tail(s),min(A(1),15*tail(s)))
for i in range(len(rows)):
    for j in range(i+1,len(rows)):
        show('equal Z',i+1,j+1,pair(i,j)[-1])
