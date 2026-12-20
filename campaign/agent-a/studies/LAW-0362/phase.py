"""Elastic QCD only. Arb boxes around published fit inputs (sources in transfer.md)."""
from flint import arb as R,ctx
from scipy.integrate import quad
from math import log,pi
ctx.prec=150
m,w=R('.13957'),R('.78266')
sp,sm=(w+m)**2,(w-m)**2
def loop(s):
    d=m*m-w*w
    nu=((s-sp)*(s-sm)).sqrt()
    return (1+(d/s-(m*m+w*w)/d)*(w/m).log()+nu/(2*s)*sum(
        ((nu-s+e)/(nu+s+e)).log() for e in [d,-d]))/R.pi()
def phase(i,E,errs):
    s=E*E
    k=(s/4-m*m).sqrt()
    sig=2*k/E
    def box(x,y):return R(str(x))+R(0,str(y))*errs
    def conf(b,a=1):
        t=(R(str(b))**2-s).sqrt()*R(str(a))
        return (E-t)/(E+t)
    def poly(z,c,e):return sum(box(u,v)*z**j for j,(u,v) in enumerate(zip(c,e,strict=True)))
    f=box([1.2746,1.2756,1.2754,1.2754][i],0 if i==3 else .0008)
    D=box([12.34,12.42,12.48,12.40][i],.12 if i==3 else .13)+conf(1.05)*box(
        [10.12,10,10.02,10.06][i],.16 if i==3 else .15)
    delta2=(sig*k**4/((f*f-s)*m*m*D)).atan()
    rho=box([.7707,.7697,.7696,.7736][i],.0009 if i==3 else .0012)
    if i==3:
        P=poly(conf(1.05),[1.043,.19],[.011,.05])
        shift=0
    else:
        P=poly(conf(1.43,.3),*[
        ([1.11,-.833,.8,2.74,-1.82],[.05,.013,.04,.08,.1]),
        ([1.20,-1.193,1.47,3.17,-2.71],[.06,.016,.05,.09,.11]),
        ([1.18,-1.144,1.30,3.26,-2.72],[.06,.017,.05,.1,.14])][i])
        K=poly(s/sp-1,*[
        ([.396,-.5825,.2616,-.0120],[.003,.0008,.0005,.0003]),
        ([.4475,-.6936,.3529,-.0459],[.0015,.0008,.0005,.0003]),
        ([.4638,-.685,.3151,-.0223],[.0019,.0011,.0007,.0005])][i])
        shift=loop(s)*k**3/(E*m*m)*(s-sp)*(s-sm)/(4*s*sp)*K
    delta1=(sig*k*k/((rho*rho-s)*(P+2*m**3/(rho*rho*E)))).atan()+shift
    return delta1,delta2
for e in [.485,.5,.515]:
    val=quad(lambda x:-log(1-e*e*x*(1-x)/(x*float(m)**2+(1-x)*float(w)**2))/pi,0,1)[0]
    assert abs(float(loop(R(str(e))**2))-val)<1e-11
print('fit P_deg D_deg sin2 at .500 GeV')
for i in range(4):
    p,d=phase(i,R('.5'),0)
    print(i+1,'%.8f %.8f %.9f'%(float(p*180/R.pi()),float(d*180/R.pi()),float((p-d).sin()**2)))
print('fit error_multiplier band_gap_deg_outward band_sin2_outward')
for i in range(4):
    for errs in (0,1,2):
        hull=None
        for j in range(600):
            e=R(9700+j)/20000
            p,d=phase(i,e.union(e+R(1)/20000),errs)
            h=p-d
            assert h>0 and h<R.pi()/2
            hull=h if hull is None else hull.union(h)
        def interval(v):
            l,u=int(float(v.lower())*1e6)-1,int(float(v.upper())*1e6)+2
            assert R(l)/10**6<v and v<R(u)/10**6
            return '%.6f %.6f'%(l/1e6,u/1e6)
        bounds=hull.lower().sin()**2
        print(i+1,errs,interval(hull*180/R.pi()),interval(bounds.union(hull.upper().sin()**2)))
