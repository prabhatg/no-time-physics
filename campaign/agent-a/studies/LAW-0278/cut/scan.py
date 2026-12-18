from coeff import *
from flint import arb_poly
def integ(r,j):
    p=(R(r)+1)/4
    return (p+j).gamma()*c**(-p)/4
t=s.Symbol('t')
# radial Δ r^d P(t) exp(-t) in four dimensions
def deriv(P,d):return s.expand(d*P+4*t*(P.diff(t)-P))
def lap(P,d):return deriv(deriv(P,d),d+2)
def tail(h):
    P=3-4*t
    for j in range(h):
        P=lap(P,-2*j)
    print('lap',P)
    return b*pi*sum(abs(int(a))*integ(3-2*h,j[0]) for j,a in s.Poly(P,t).terms())
T=tail(2)
M=b*pi*(3*integ(5,0)+4*integ(5,1))/4
print('tail32',T/32**4,'second derivative',M)
J=245
A=[coeff(j,True)[0]*(-1)**j for j in range(J+1)]
print('tail',abs(A[-1])*1024**J)
p=arb_poly(A[:-1])
print('q and A')
for i in range(12):print(i,p(i*i).str(11))
Y=[p((R(i)/200)**2) for i in range(6401)]
i=max(range(len(Y)),key=lambda j:float(Y[j]))
print(i,Y[i])
# Uniform ratio of successive terms for j>=245 below 0.01.
assert R(1024)/(4*c.sqrt())*2/(R(246)**(R(3)/2))<R('.4')
assert 2*abs(A[J])*1024**J<R('1e-57')
err=R('1e-57')
assert M<2.15 and T<8760
interp=M/(8*200**2)+err
assert all(v+interp<0 for v in Y[:201])
assert all(v+interp<R('.222815') for v in Y)
assert Y[i]-err>R('.222807')
# Additional guaranteed negative lobe on 1.9...2.5
assert all(v-interp>R('.18') for v in Y[380:501])
def I(p):
    u=(p+R(1))/4
    return u.gamma()*c**-u*(3+4*u)/4
K=4*pi*b*(I(1)+(pi/2).sqrt()*I(R(3)/2))
print('K bound q>=1',K.str(10))
assert K<15
# D=.75+G−1/(4+8G), Im D/Im G=1+1/(2|1+2G|²).
for d in [R('.01'),R('.005')]:
    h=15*d**2
    lo=1+1/(2*(1+2*h)**2)
    hi=1+1/(2*(1-2*h)**2)
    assert hi<R('1.51')
    norm=R('.75')+h+1/(4*(1-2*h))
    for x in [R(0),R('.01')]:
        low=R('.222807')*lo*d**2/(1+x*norm)**2
        high=R('.222815')*hi*d**2/(1-x*norm)**2
        assert high/low<R('1.05')
        print('δ,x,abs(global min) lower upper',*(e.str(11) for e in [d,x,low,high]))
print('negative area lower bound', (R('.18')*R('1.49')*(R('2.5')**2-R('1.9')**2)).str(8))
N=R('1.51')*(R('.223')*256+T/256)
assert N<140
print('upper bound negative area',N.str(8))
# s<=.25, real G dominated by -1/s, use absolute log-series coefficients
a0,d0=coeff(0,True)
assert abs(d0)<2 and abs(a0)<R('.4')
f=R('.01')
H=sum(f**j*(abs(a)*(4/f).log()+abs(u)) for j,(a,u) in enumerate([coeff(j,True) for j in range(1,80)],1))
assert H+err<R('.027')
assert f*(2+R('.4')*(4/f).log()+R('.027'))<R('.05')
# for s<=.25 |1+2G|>=6, |A|<=.4 by bound above or grid
assert all(abs(v)+interp<R('.4') for v in Y[:201])
# unit point potential and force conditional, physical r/L
for r in [R('52.325e-6')*10000/R('1.973269804e-16'),R(100)]:
    e=R(1)/100
    pot=e**2/r**2+280*(-r/2).exp()
    force=3*e**2/r**2+280*(1+r/2)*(-r/2).exp()
    print('r/L potential force abs upper',*(v.str(10) for v in [r,pot,force]))
