"""Independent finite program frontier, deterministic tests."""
from math import sqrt, sin, cos, pi, hypot, acos
from cmath import exp
from itertools import product
def fidelity(p,q):
    return sum(sqrt(a*b) for a,b in zip(p,q))
def mean(p,v):
    return sum(a*b for a,b in zip(p,v))
def chord(z,w):
    d=z-w
    if abs(d)<1e-14:return 1
    fac=d.conjugate()/abs(d)
    x1,x2=(z*fac).real,(w*fac).real
    h=(z*fac).imag
    a=sqrt(1-h*h)
    l,r=(1+x1/a)/2,(1+x2/a)/2
    return fidelity([l,1-l],[r,1-r])
# Mix nonidentical classical distributions and phase readouts.
probs=[(a/9,b/9,(9-a-b)/9) for a in range(10) for b in range(10-a)]
count=0
for p,q,k in product(probs,probs,range(1,9)):
    labels=(1,exp(.3j*k),exp(-.75j*k))
    z,w=mean(p,labels),mean(q,labels)
    f=fidelity(p,q)
    # At pure endpoints the reported B can round below 1 by an ulp.
    if abs(z-w)>1e-12 and max(abs(z),abs(w))<1-1e-12:
        assert f<=chord(z,w)+1e-10
        count+=1
    assert abs(z-w)**2 <= (1-f*f)*(4-abs(z+w)**2)+1e-12
print('triangles checked',count)
# Tight deterministic bound. Two-point reconstruction.
count=0
for a,b,j in product(range(1,10),range(1,10),range(1,15)):
    pa,pb=a/10,b/10
    p,q=[pa,1-pa],[pb,1-pb]
    phases=[exp(1j*j/5),1]
    z,w=mean(p,phases),mean(q,phases)
    assert abs(chord(z,w)-fidelity(p,q))<1e-11
    count+=1
print('attainable chord checks',count)
z=.75+0j
w=.25+0j
print('unequal example exact fmax %.9g ellipse-only %.9g'%(chord(z,w),sqrt(1-abs(z-w)**2/(4-abs(z+w)**2))))
for a in (.1,.4,1.):
    # f=cos(2a) in magnitude. Local alpha -> |psi>=(cos alpha,sin alpha)
    # W=diag(exp(i t),exp(-i t)). F_Q=4
    for t in (.3,1.,1.4):
        v=cos(t)+1j*sin(t)*cos(2*a)
        slope=-2j*sin(t)*sin(2*a)
        assert abs(abs(slope)**2-4*(1-abs(v)**2))<1e-13
print('9 local QFI equalities')
def herald(f,d):
    c,s=cos(d/2),sin(d/2)
    if d==0:return 1.
    return 1-f*s if 1-f*s>=f*c else (1-f*f)/(2*(1-f*c))
def gap(f,d,p):
    # Optimal pg. Complex residual overlaps in the two arm blocks.
    b=min(p,f*cos(d/2))
    return min(1-p-abs(f-b*exp(sign*1j*d/2)) for sign in (-1,1))
n=0
for i,j in product(range(51),range(41)):
    f,d=i/50,j*pi/40
    p=herald(f,d)
    assert abs(gap(f,d,p))<1e-12
    assert 1-f-1e-12<=p<=1+1e-12
    if p<1-1.e-6:assert gap(f,d,p+1e-6)<-1e-12
    n+=1
print('optimal herald checks',n)
for f,d in ((.8,pi/2),(.6,pi/2),(.8,pi)):
    p=herald(f,d)
    print('f %.4g delta/pi %.6g success %.10g success program overlap %.10g unambiguous %.8g'%(f,d/pi,p,min(p,f*cos(d/2))/p,1-f))
