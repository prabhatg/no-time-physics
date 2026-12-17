from math import pi, sqrt, log, exp, expm1
M,H,m=2.435e27,1.437722663e-33,.02
hbar,hc=6.582119569e-16,1.973269804593025e-7
A=6*pi/log(2)
R=A*M**2*H**2
eps=sqrt(9.7125e-12/(3*M*M*m*m))
def show(name,*vals):print(name,*('%.10g'%v for v in vals))
show('H0: cap cap^.25 C S/ln2',R,R**.25,R/H**4,4*pi*R/(3*H**4))
for n in [100,10000,1.e8,1.e10]:
    T=(24*n/(pi*R))**.25
    show('N full tau[s] equivalent light length[m] flat',n,T*hbar,T*hc)
for C in [1.e8,1.e10]:
    show('C grid, retention, fixed-cap H, tracking H',C,C*H**4/R,(R/C)**.25,sqrt(A/C)*M)
for T,slope in [(1.,.5031374241),(1.5,1.051770675),(2.,1.684524127)]:
    n=2*pi/3*R*(T/m)**4
    p=-expm1(-n)
    show('mT n positive FlogR_presence F_amp_counts SNR',T,n,p,n*n/expm1(n),n*slope**2,sqrt(n)*eps*slope)
    assert 0<n*n/expm1(n)<n and p<.1
print('bounded occupancy and presence controls passed')
