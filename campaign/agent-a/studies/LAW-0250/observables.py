import csv
from math import pi,log,exp,sqrt,gamma
M=2.435e18
m=5e-12
A=1500.**4
H=1500**2/(sqrt(3)*M)
C=3*M*M*m*m
k=.05*1.973269804e-16/3.0856775814913673e22
target=.4374643e-9
lam=(sqrt(21)-3)/2
print('conditional equivalent entropy and free-gravity diagnostics only')
print('case Nstar As ns bareC subtract_trace_C field_over_X q_star')
for row in csv.DictReader(open('sections.csv')):
 if row['event']!='end' or row['case'] not in ('f10_1','f10_2','late','f5_2','f25_2'):continue
 N,T,Y,V,h,U,b,F=[float(row[x]) for x in 'N Teq Y V h field_A vector_A trace_A'.split()]
 s=4*A*b/(3*T)
 N0=N+log(s/(3.91*(2*pi*pi/45)*(2.348e-13)**3))/3
 Ns=N0-log(H/k)
 q=1e-16*exp(lam*Ns)
 As=(2**lam*gamma(1.5+lam)/gamma(1.5)*H/(4*pi*M*lam*q))**2
 def proj(p):return (p*p+V*V+3*h*p*V)*C/(4*s*target)
 print(row['case'],*['%.10g'%x for x in (Ns,As,1-2*lam,proj(Y),proj(Y-F*A/C),U/b,q)])
# Conversion of the finite section response, conditional on treating it as the final transfer
Nq=2.0786434802
F=H*Nq/(2*pi*sqrt(2.1e-9))
ratio=1.4495761624/.803/Nq
print('F_sigma GeV, dln(radiation share)/dN',F,ratio)
print('minimum force ratio over q=.975 to 1.075',.1*M/F)
print('mass required for tilted spectator m2/H2 (free de Sitter)',2.25-((4-.9649)/2)**2)
print('r assuming scalar normalization',2*(H/(pi*M))**2/2.1e-9)
