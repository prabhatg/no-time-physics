from flint import arb as A,ctx
ctx.prec=160
def q(z,a):
    u=A(a);r=u.root(3)
    f=A(z)/u; b=1-2*f; c=f*(z-1)/r
    return (A('.093')-A('.036')/r-A('.020')*b*b-A('.00014')*c,
            A('.0017')*b,A('.00055')*f,A('.0001')*(-A('1.4')+A('8.2')*f+A('7.7')*c))
def charge(z,a,g):
    h,i,j,e=q(z,a)
    return g+(1-g)*(h+i+j)+4*e
def show(name,*args):
    print(name,*[x.str(14) if isinstance(x,A) else x for x in args])
# Same effective charges as 0334. Present roll positive.
from scipy.optimize import brentq, minimize_scalar
from math import sqrt
a,b,h=[charge(z,n,A(8)) for z,n in [(22,48),(78,195),(26,56)]]
K=(a-b)*h
M=(a+b)*h/2
se=(A('2.3')**2+A('1.5')**2).sqrt()*A('1e-15')
show('Ti Pt Fe K M',a,b,h,K,M)
pg=A('1.96')*A('2.3e-5')-A('2.1e-5')
pe=A('1.96')*se-A('1.5e-15')
pa=A('1.96')*A('1.1e-18')+A('1e-18')
bd=(pg/(2-pg)).sqrt()
de=(pe/(K-pe*M)).sqrt()
da=pa/A('4e-12')
assert de < da and de < bd/8
show('max BD, d delay, d eta, d drift',bd,bd/8,de,da)
show('max pilot strength, source per H',64*de**2,8*de/70)
print('Individual acceptance ceiling enclosures')
for label,val in [('BD',bd),('d',de)]:
    print(label,val.str(30))
def chi(x,g,k,m,r):
    return ((-2*(g*x)**2/(1+(g*x)**2)-2.1e-5)/2.3e-5)**2+((k*x*x/(1+m*x*x)+1.5e-15)/float(se))**2+((4*r*x-1e-18)/1.1e-18)**2
base=chi(0,0,0,0,0)
print('GR, contact, contact charged one',base,base,base+2)
for name,par in [('BD',(1,0,0,0)),('exchange',(8,float(K),float(M),1e-12)),('noroll',(8,float(K),float(M),0))]:
    loss=lambda x:chi(x,*par)
    d=minimize_scalar(loss,bounds=(0,.01),method='bounded',options={'xatol':1e-19}).x
    if loss(d)>=base:d=0.
    limit=brentq(lambda x:loss(x)-loss(d)-3.841459,d,.01,xtol=1e-19)
    print(name,'fit chi penalty upper','%.8g'%d,'%.9g'%loss(d),'%.9g'%(loss(d)+2),'%.9g'%limit)
    if name=='exchange':
        print('fit gamma eta alphadot',-128*d*d/(1+64*d*d),float(K)*d*d/(1+float(M)*d*d),4*d*1e-12)
        print('fit pilot-to-pilot fifth fraction',64*d*d)
