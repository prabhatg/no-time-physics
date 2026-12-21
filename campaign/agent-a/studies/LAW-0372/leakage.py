"""Conditional shell matching. All inputs read from the parent printed values with rounding brackets."""
from flint import arb as R,ctx
ctx.prec=200
pi=R.pi()
one=R(1)
def box(x):return x.str(10)
# Inherited rounded exposure, allow more than one last digit for the parent tables.
x=R('0.2230730985','2e-10')/10**6
d=R('747.5673064','2e-7')/10**6
m=R('1.673048267e-7','2e-16')
V=2*((1+x)**2-2*m-(1-d))
null=2*x+x*x/2+2*d
print('forward g0 V',box(null),box(V))
print('conditional alpha1',box(-8*d-4*x))
cases=[('GR',R(0),R(0)),('a10',one/10**5,R(0)),
       ('k16',R('1.51237357062e-5','2e-16'),R(0)),
       ('k20',R('9.19128033389e-7','2e-17'),R(0)),('forward',null,V)]
for name,a,v in cases:
    # exponential metric completion on the proper branch. Linear reduced vertices on forward.
    C=(5*a if name!='forward' else -7*a+8*v)/3
    print(name,'inverse quartic gap per G_N and log',box(a/(24*pi)),'inverse kinetic weight',box(C))
    if name!='forward':print('Gcos/GN',box(1-2*a),'Pquad/PGR',box(1-5*a/12))
    for exp in [4,6,8,0]:
        h=one/10**exp if exp else R(0)
        dv=-C*h*h/(16*pi)
        lab=abs(dv)*R('.0012')**2
        # Electron-only surrogate with all other charged species exactly on the photon cone.
        w=one/1837
        hydrogen=-5*(1-w)*dv/3
        print('width exponent (0 means null)',exp,box(dv),box(lab),box(hydrogen),
          int(abs(dv)<R('5e-15')),int(dv<R('2.5e-20')),int(lab<R('1e-21')),int(lab<R('1e-29')))
    if C!=0:
        for target in ['5e-15','1e-21','1e-29']:
            u=R(target)
            if target!='5e-15':u/=R('.0012')**2
            print('absolute width ceiling',target,box((16*pi*u/abs(C)).sqrt()))
# Width and LV can be changed without altering the log or any static tree reading.
print('linear reduced Dirac a10 width 1e-4',box(7*one/10**13/(48*pi)))
print('linear reduced positive speed width ceiling',box((48*pi*R('2.5e-20')*10**5/7).sqrt()))
