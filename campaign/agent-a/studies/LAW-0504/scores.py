"""Conditional comparison of each response with published summaries."""
from math import pi,sqrt
EP=1.22089e19
alpha=1/137.035999177
Z=1/(4*pi*alpha)
for d in [1/1024,.01700660619]:
    b=d/(2*Z)
    deficit=b-b*b/(1+sqrt(1+b*b))
    print("D >= %.10g Z %.8g speed deficit >= %.9g LEP ratio %.8g"%(d,Z,deficit,deficit/1.2e-11))
    assert deficit>4e-5
print('LEP 3.4 GeV per 26.7 km mean eV/m %.9g factor at 500-1000 eV %.9g'%(3.4e9/26700,1.3373463e8/(3.4e9/26700)))
print("additional conditional energy over 30 m GeV %.7f"%(1.3373463e8*30/1e9))
for year,w,scale in [(2020,[2.9,2.9,2.1,4.,3.3],1e-34),(2021,[2.9,1.8,1.4,3.,1.4],1e-35)]:
    cap=scale*sqrt(w[0]**2+2*sum(x*x for x in w[1:]))
    print("optical %d norm box %.9g threshold GeV %.8g"%(year,cap,EP*sqrt(cap/sqrt(2*pi/15))))
    for m in [.000510999,.939565,100,173]:
        A=sqrt(2*pi/15)*(m/EP)**2
        print("mass %.8g norm %.9g ratio %.7g"%(m,A,A/cap))
        assert (A>cap)==(year==2021 and m==173)
print("Wei Table 1 eta x 1e15, compatibility including rounded endpoints")
for name,v,lo,hi in [('160325A',4,7,10),('160623A',2,2,4),('160703A',3,8,7),('160802A',-19,30,31),('160821A',2,7,10)]:
    print(name,(v-lo)/10,(v+hi)/10)
    assert v-lo<=0<=v+hi
print('M2 implied E_QG2 GeV %.8g ratio to limit %.8g'%(3*EP,3*EP/6.9e11))
for E in [1e3,1e4]:
    t=E/EP
    print('at %.0f GeV M2 dv %.8g M12 dv %.8g'%(E,-t*t/6,13*t**4/54))
# Exploratory explicit existence witnesses, both possible overall E-sign conventions.
from cmath import exp
for sign,u,t in [(1,.87833,2.479),(-1,.21167,4.929)]:
    A=sqrt(2*pi/15)*(100/EP)**2*1e35
    a=sqrt(1-u*u)*exp(1j*t)
    b=-sqrt(1.5)*u*a
    d=sqrt(3/8)*a*a
    k=[sign*A*v for v in [(3*u*u-1)/2,b.real,b.imag,d.real,d.imag]]
    print('100 GeV k20 Re21 Im21 Re22 Im22 times 1e35',sign,*['%.5f'%i for i in k])
    assert abs(k[0]**2+2*sum(i*i for i in k[1:])-A*A)<1e-11
    assert all(l<x<h for l,x,h in zip([-1.2,-1.5,-1.4,-1.7,-1.4],k,[2.9,1.8,.2,3,1.4]))
