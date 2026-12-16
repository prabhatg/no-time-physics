"""Numerical control in sqrt(q π/24) S. Use acosh and a log1p."""
import mpmath as m
from finite import calc
m.mp.dps=48
def evaluate(q,t):
    r=m.sqrt(q*m.pi/24)
    d=m.expm1(t)
    end=min(d*d/(1+d)*r,16) if t else 16
    def moment(j):
        def h(x):
            s=x/r
            w=s/(4+s)
            a=4*m.pi*q/3*(-m.log1p(-w)-w)
            if j==2:
                b=(d*d+s)/(d*d+2*d)
            else:
                b=1-m.exp(-t) if t else m.mpf(1)
            z=b+s/2
            y=s*(1+s/4)
            ell=m.acosh(max(1,z/m.sqrt(y)))
            f=y*(m.sinh(2*ell)/2-ell)
            return f*m.exp(-a)*(1-9*a+8*a*a-4*a**3/3 if j==1 else 1)
        v=q*m.pi/r*m.quad(h,[0,end/8,end/2,end])
        return 4*m.sqrt(m.mpf(q)/6)*(v-1) if j==1 else v
    for j in range(3 if t else 2):
        v=moment(j)
        a=calc(q,t,diamond=j==2,layer=j==1)
        assert abs(float(v)-float(a)) < 1e-9*max(1,abs(float(v)))
        print(q,t,['row links','B','diamond links'][j],m.nstr(v,12))
for case in [(100,1),(10000,6),(10**6,3),(10**10,0),(10**16,3)]:evaluate(*case)
