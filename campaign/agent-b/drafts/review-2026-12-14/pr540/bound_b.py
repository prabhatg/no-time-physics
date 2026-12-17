# Agent B independent recomputation of LAW-0251 bound.md numbers (mpmath, 30 digits)
from mpmath import mp, mpf, sqrt, pi
mp.dps=30
M=mpf('2.435e18'); m=mpf('5e-12'); A=mpf(1500)**4; g=mpf('0.3')
D=pi**2*mpf('106.75')*mpf(170)**4/30
d=D/A; u=sqrt(A/(3*M**2*m**2)); H0=u*m
L=(mpf('1.3')/mpf('0.8'))**mpf('1.5')*sqrt(mpf('1.3'))/3
e0=mpf('1.000001'); dl=mpf('1e-10')
print('d=',d,' u=',u,' L=',L)
Tg=L/(H0*sqrt(d)); print('T bound *m =',Tg*m)
kap=g**2/(2*pi**2); C=mpf('1.4'); P=150*m; Om=30*m
for r in ['0.02','0.01','0.005','0.0025']:
    f=mpf(r)*M; U=sqrt(2*e0*A)/f
    bs=4*(4*m+2*P+U+Om)
    lhs=kap*D**mpf('0.25')*(1-dl)**2
    out=[]
    for T,I in [(1/H0,U**2/H0),(Tg,U**2*L/(H0*sqrt(e0)))]:
        rhs=6*C*I*(1+(bs+6*P)*T)
        out.append(lhs/rhs)
    # extra Gamma needed: lhs = 6 C I [1+(bs+6P+G)T]
    T=Tg; I=U**2*L/(H0*sqrt(e0))
    G=(lhs/(6*C*I)-1)/T-bs-6*P
    print(r,' ratio(1/H0)=%.2f  ratio(geom)=%.3f  Gamma/m>=%.0f'%(float(out[0]),float(out[1]),float(G/m)))
# electric obstruction, strongest drive f/M=.0025, nu=1 GeV
nu=mpf(1); f=mpf('0.0025')*M; U=sqrt(2*e0*A)/f
R0=3*A/(M*f)+D/f**2+(nu+P)*U
T=Tg; Om_max=(7*U/3+R0*min(T,sqrt(8*T/(3*nu))))/(1-dl)
print('Omega max GeV =',Om_max)
mD=g*170/sqrt(3); wp=mD/sqrt(3); print('Debye',mD,' plasma',wp,' ratio',wp/Om_max)
# Ohmic increment at sigma = 1 GeV: DI/(2 sigma) / D, at f/M=.005?
for r in ['0.005','0.0025']:
    f=mpf(r)*M; U=sqrt(2*e0*A)/f; I=U**2*L/(H0*sqrt(e0))
    print('Ohmic increment/D at',r,':',I/2)
# chirality loss scales
for name,y in [('e',mpf('2.94e-6')),('t',mpf(1))]:
    print(name,[float(c*y**2*170/m) for c in (mpf('0.001'),mpf('0.01'))])
