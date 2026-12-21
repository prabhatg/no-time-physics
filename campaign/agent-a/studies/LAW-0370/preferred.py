"""Exploratory PPN portability check after the gate calculation."""
from static import A,get,shift,ctx
ctx.prec=310
print('log2 rho  gamma-1 ppm  min gate  max drag  max alpha1 ppm  full drag  full alpha1 ppm  |alpha1|<62ppm')
for e in (32,36,44,48,56,72,76,80):
    n=2**e
    f,b,c,H,v,t=get(n,1)
    ga=b/f-1
    E=(b*b-f*c)/f**2
    m=(f-2*b+c)/(2*f)
    S=4*shift(n,1)
    Hmin=f/(1-(ga-1)**2/(8*m))
    drag=E*f/(H+S)
    best=E*f/Hmin
    required=(Hmin-H)/S
    assert 0<required and required<1 and best>drag
    ppm=lambda z: (8*(z-1)-4*(ga-1))*10**6
    vals=[(ga-1)*10**6,required,best,ppm(best),drag,ppm(drag)]
    assert max(v.rad() for v in vals)<A('1e-7')
    print(e,*('%.12g'%float(v) for v in vals),int(abs(ppm(drag))<62),flush=True)
