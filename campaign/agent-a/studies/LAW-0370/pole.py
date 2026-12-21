"""Exact arithmetic for the exploratory radiation challenge. Python standard library."""
from fractions import Fraction as F

# First-order jets. Operations on pairs represent products modulo a^2.
def add(*terms):
    return tuple(map(sum,zip(*terms)))
def scale(x,k):
    return (k*x[0],k*x[1])
def mul(x,y):
    return x[0]*y[0], x[0]*y[1]+x[1]*y[0]
def reciprocal(x):
    return 1/x[0], -x[1]/x[0]**2

def check(p):
    q=2*p**2+2*p+15
    f=(F(1),F(1))
    b=(F(2),8-4*p)
    c=(F(3),-6*(8*p**3-15*p**2+37*p-60)/q)
    H=(F(1),-5*(2*p**2-16*p+15)/q)
    d=add(mul(b,b),scale(mul(f,c),-1))
    E=mul(d,reciprocal(mul(f,f)))
    D=scale(mul(d,reciprocal(mul(f,H))),-2)
    B=scale(mul(add(b,scale(f,-1)),reciprocal(f)),F(1,2))
    m=scale(mul(add(f,scale(b,-2),c),reciprocal(f)),F(1,2))
    g=add((F(1,2),F(0)),scale(B,2),m,D,scale(E,F(1,2)))
    h=add(B,scale(E,-F(1,2)),m)
    V=add(D,scale(E,2))
    z=-(2*p-3)/q
    assert all(i[0]==0 for i in (m,g,h,V))
    M,G,L,J=(i[1]/z for i in (m,g,h,V))
    assert M==(16*p*p-14*p+45)/2
    assert G==6*(4*p*p-4*p-5)
    assert L==2*(7*p*p-8*p+15)
    assert J==12*(p-5)
    gap=L*L-G*M
    assert gap==4*p*p*(p-11)**2+(12*p-F(105,4))**2+F(14175,16)
    assert gap==q*q-J*M and gap>0 and J+4*L>0
    return M,G,L,J,gap

def speed_escape(p,a):
    q=2*p**2+2*p+15
    f=1+a
    b=2+(8-4*p)*a
    c=3-6*(8*p**3-15*p**2+37*p-60)/q*a
    H=1-5*(2*p**2-16*p+15)/q*a
    d=b*b-f*c
    E=d/f**2
    D=-2*d/(f*H)
    B=(b-f)/(2*f)
    m=(f-2*b+c)/(2*f)
    h=B-E/2+m
    V=D+2*E
    g=F(1,2)+2*B+m+D+E/2
    assert E==(2*B)**2-2*m
    assert h*h-g*m==E*(2*B-1)**2/4-V*m>0
    assert h>0 and m>0 and g>0 and E>0
    w=1+2*h/E
    Y=F(1,2)+w*D+F(3,2)*w*w*E
    r=B-w*E/2
    assert w>1 and D+2*w*E>0 and r+m==0
    assert Y+2*r+m==g+(w-1)*V+F(3,2)*E*(w-1)**2
    assert Y*m>r*r
    return w
if __name__=='__main__':
    print('p m/z g/z h/z V/z gap/z^2 and illustrative escape w at a=-1e-6')
    for n in range(4,129):
        p=F(n,2)
        values=check(p)
        w=speed_escape(p,F(-1,10**6))
        if n in (4,5,10,12,22,128):
            print(p,*values,w)
    print('125 exact jet and superluminal competitor checks passed')
    # Strictly two speeds needed for this generic static exchange.
    # Entries are (w,A,B,C,D,E), radiation is checked on each pole.
    terms=[tuple(map(F,row)) for row in [('1/2',1,2,-4,-8,8),(1,'-1/2',0,0,'1/2',0)]]
    for w,A,B,C,D,E in terms:
        V=D+2*w*E
        assert E>=0 and V>=0 and A-w*w*E/2+w*V==B-w*E/2==C+E/2==0
    A,B,C,D,E=map(sum,zip(*(t[1:] for t in terms)))
    assert C+E/2==0
    w=2*B/E
    assert w==F(1,2) and A+w*D+F(3,2)*w*w*E==F(-1,4)
    print('Generic two-speed witness and one-speed failure checked')
