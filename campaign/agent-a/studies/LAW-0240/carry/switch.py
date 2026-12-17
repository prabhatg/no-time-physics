"""Plateaus and sensitivity tests. No interpolation of the constant-coefficient solution."""
import mpmath as mp
import math
mp.mp.dps=65
D=mp.mpf
M=D('2.435e21') # MeV
mt=D('2e-8')
p=D('.1')
theta=D('431013053.2')
beta=mp.sqrt(D(1)/6)
ms=mt
def row(label,*numbers): print(label,*[mp.nstr(v,9) for v in numbers])
row('switch span unit MeV and feedback ratio at |e3 h_z|=1',beta*theta/(ms**2*M),p*M**4*mt**2*ms**2/(beta**2*theta**2))
for rho in [D(4310130532),D(7014160397),D('2.62144e20')]:
    row('trace z |beta s/M|',rho,rho/theta,beta**2*rho/(ms*M)**2)
# Two identical active leaves at fixed Einstein-source density. Frozen h and homogeneous scalar at rest.
def gain(rho,h):
    r=1-2*p
    c=p/r
    f=lambda y:(1-3*h)*(y**3-1)+6*h*(y*y-1)-3*h*(y-1)
    g=lambda y:3*(1-3*h)*(1-1/y)+6*h*(1-1/y**2)-h*(1-1/y**3)
    y=mp.findroot(lambda y:2*c*f(y)/y**2+g(y)-rho,1,tol=D('1e-55'))
    assert y>1 and (1-3*h)*y**2+4*h*y-h>0
    return mp.log(2*c*f(y)/(y**2*2*p*rho))
def derivative(rho):
    exact=mp.diff(lambda h:gain(rho,h),D(1))
    step=D('.00001')
    assert abs(exact-(gain(rho,1+step)-gain(rho,1-step))/(2*step))<max(D('1e-45'),abs(exact)*D('1e-8'))
    return exact
vals=[]
for t,g in [(204,50),(160000,106.75)]:
    rho=mp.pi**2*g*t**4/30/(p*M**2*mt**2)
    slope=derivative(rho)
    vals.append(slope)
    row('T rho logGain slope',t,rho,gain(rho,1),slope)
row('synthetic I fixed common free',sum(v*v for v in vals)*10000,(vals[0]-vals[1])**2*5000,0)
row('high load example rho slope',D('.1'),derivative(D('.1')))
# Energy transfer illustrative transverse pair cross section, pairs per entropy
for p in [D('.1'),D('.00001')]:
    L=(mt**2*M*mp.sqrt(p))**(D(1)/3)
    T=L/100
    gs=D('10.75')
    coeff=2*(D(3)/(2*mp.pi**5))/(2*mp.pi**2*gs/45*mp.sqrt(mp.pi**2*gs/90)*3)
    Y=coeff*(T/M)**3
    row('p Lambda T yield at C=1, needed C for Y=.02',p,L,T,Y,mp.sqrt(D('.02')/Y))
# Neutron equation of state, vacuum low-transfer pole terms
G=1/(8*mp.pi*M**2)
hc=D('197.32698046')
mn=D('939.56542194')
for name,p in [('leaf',D('.1')),('hub',D('.00001')),('repair',D(1))]:
    r=1-2*p
    tensor=[] if name=='repair' else ([(2/(3*p),mt),(2*r/(3*p),mt/mp.sqrt(r))] if name=='leaf' else [(8*p/(3*r),mt/mp.sqrt(r))])
    scalar=[] if name=='hub' else [(D(1)/3,ms)]
    Q=1
    row(name+' |dBd| ceiling at Q=1 MeV',2*G*mn*D('938.27208943')*Q*sum(a for a,m in tensor+scalar)/mp.pi)
    for i in (1,2):
        n=D('.16')*i*hc**3
        for A,H,B,J in [('12.7','.49','1.78','2.26'),('13.4','.514','5.62','2.436')]:
            A,H,B,J=map(D,[A,H,B,J])
            U=A*i**H
            V=B*i**J
            E=n*(mn+U+V)
            P=n*(H*U+J*V)
            cs=n*(H*(1+H)*U+J*(1+J)*V)/(E+P)
            dt=-2*mp.pi*G*sum(a/m**2 for a,m in tensor)*(E**2+2*E*P+3*P**2+3*cs*E*(E+P))
            ds=-2*mp.pi*G*sum(a/m**2 for a,m in scalar)*(E-3*P)*(2*(E+P)*(1-3*cs)-(E-3*P))
            row(name+' n/n0 P tensor/P scalar/P',i,P/hc**3,dt/P,ds/P)
# Infinite plates, fixed gaps. Contrast layer geometry inherited from LAW-0238.
for name,p in [('leaf',.1),('hub',1.e-5),('repair',1)]:
    r=1-2*p
    L=197.3269804593/20
    modes=[(1/3,L)] if name=='repair' else ([(2/(3*p)+1/3,L),(2*r/(3*p),L*math.sqrt(r))] if name=='leaf' else [(8*p/(3*r),L*math.sqrt(r))])
    def pressure(gap):
        return 2*math.pi*6.67430e-11*19000*15000*sum(a*(l*1e-6)**2*math.expm1(-20/l)**2*(-math.expm1(-50/l))*math.exp(-gap/l) for a,l in modes)
    A,B,C=map(pressure,[20,40,60])
    print(name,'P and curvature ppm',*(format(v,'.9g') for v in [A,B,C,(A*C/B**2-1)*1e6]))
