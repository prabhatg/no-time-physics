"""Retrospective screening and separable-potential nullspace. MeV and fm."""
from flint import arb as R,ctx

ctx.prec=256
pi=R.pi()
mn,mp,hc,L=map(R,['939.56542194','938.27208943','197.32698046','140'])
mu=mn*mp/(mn+mp)
def row(name,*args):
    print(name,*[x.str(11,radius=False) for x in args])
def mom(T,rel=False):
    # p in MeV
    return mp*(2*mn*T+T*T).sqrt()/((mn+mp)**2+2*mp*T).sqrt() if rel else mp*(2*mn*T).sqrt()/(mp+mn)
def lengths(s,f):
    x=((100*s/pi-f*f)/12).sqrt()
    return f/2+x,f/2-3*x
def H(k,a,i):
    x=k*hc/L
    if i==0:return -1/a+2*k*x.atanh()/pi
    if i==1:
        u=x*pi.sqrt()/2
        return -(u*u).exp()/a + k*u.erfi()
    v=x*pi/4
    return -(1+v*v)**2/a + k*v*(3+v*v)/2
def total(k,h,b,r,P=R(0)):
    return pi/100*(3/(h*h+k*k)+1/((-1/b+r*k*k/2+P*k**4)**2+k*k))
table=[(R('1.005'),0,0),(R('2.54'),0,0)]
a0,b0=lengths(R('20.436'),R('-3.756'))
# Perturb the form factor² on four bands. Analytic signed minors keep calibration exact.
bins=[(R(a),R(b)) for a,b in [(2,18),(25,32),(40,76),(80,140)]]
def pv(t,a,b):
    assert t<a or t>b
    return abs(((t+b)*(t-a))/((t-b)*(t+a))).log()/(2*t)
def cofs(m):
    out=[]
    for j in range(4):
        a,b,c=[i for i in range(4) if i!=j]
        val=sum(m[0][i]*(m[1][k]*m[2][l]-m[1][l]*m[2][k]) for i,k,l in [(a,b,c),(b,c,a),(c,a,b)])
        out.append((-1)**j*val)
    return out
W=[[b-a for a,b in bins]]+[[pv(mom(T),a,b) for a,b in bins] for T,_,_ in table]
C=cofs(W)
J=max(range(4),key=lambda j:float(abs(C[j])))
assert abs(C[J])>0 and all(abs(C[J])>abs(C[j]) for j in range(4) if j!=J)
C=[c*R('.9')/abs(C[J]) for c in C]
assert all(abs(c)<1 for c in C)
for r in W:assert sum(c*u for c,u in zip(C,r)).contains(0)
row('perturbation coefficients',*C)
def band(T,e,wide=False):
    t=mom(T)
    k=t/hc
    d=0
    run=R(1)
    for c,(a,b) in zip(C,bins):
        d+=c*abs(((t+b)*(t-a))/((t-b)*(t+a))).log()/(2*t)
        if a<t and t<b:run+=e*c
        else:assert t<a or t>b
    ht=(H(k,a0,0)+2*t*t*e*d/(pi*hc))/run
    return ht,total(k,ht,b0,R('2.75','.75') if wide else R(3),R(0,1) if wide else R(0))
for e in [-1,0,1]:
    for T in [R('.625'),R('1.005'),R('2.54'),R('4')]:
        h,v=band(T,e)
        row('e='+str(e)+' T aH sigma',T,a0*h,v)
    for wide in [False,True]:
        vals=[]
        for j in range(200):
            T=R('.600')+R('.00025')*j+R('.000125','.000125')
            vals.append(band(T,e,wide)[1])
        row('e='+str(e)+' wide='+str(wide)+' min max',min(v.lower() for v in vals),max(v.upper() for v in vals))
        if e<0:assert all(v<R("4.021") for v in vals)
        if e>0:assert all(v>R("7.85") for v in vals)
        if e==0 and not wide:assert all(v>R("4.95")*R(".955") and v<R("5.4")*R("1.045") for v in vals)
a,b=lengths(R('20.390'),R('-3.774'))
k=mom(R('.625'))/hc
row('wide Gaussian sigma',total(k,H(k,a,1),b,R('3.5'),R(1)))
