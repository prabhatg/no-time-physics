"""Matter contribution to three gauge-current discontinuities."""
from flint import arb as A,ctx
ctx.prec=180
def cuts(m,h,E):
    m,h,E=map(A,(m,h,E))
    s=E*E
    r=m*m/s
    t=r+h*h/s
    def root(x):
        if x<0:return A(0)
        return x.sqrt()
    b=root(1-4*r)
    c=root(1-4*t)
    d=root(1-2*r-2*t+(r-t)*(r-t))
    v=(2*(1+2*r)*b+c*c*c)/3
    g=(1+r-t)*d
    print(' '.join(x.str(10) for x in (m,h,E,v,g,c,v-c,g-c,3*v-4*g+c)))
    if h==0:assert abs(v-c)<A('1e-40') and abs(g-c)<A('1e-40')
    elif b>0:assert v>c
    return v,g,c
print('m soft source A lambda D A-D lambda-D 3A-4lambda+D')
for h in (0,100,1000):
    for E in (2100,2201,3000,30000):
        cuts(1100,h,E)
