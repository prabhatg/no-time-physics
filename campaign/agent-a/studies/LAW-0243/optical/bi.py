from math import sqrt,pi,atan
from itertools import product
from scipy.optimize import brentq
import z3 as z
evcm=.0001239841984332
hbar=6.582119569e-16
def log(tag,*xs):print(tag,*('%.8g'%float(x) for x in xs))
def strength(nu,lever):return (nu*evcm/hbar*1e-10*lever)**2
for species,nu,width in [('Se',173,19.65),('Te',134,13.96),('alloy',161,28.19)]:
    line=evcm*nu
    m=.02
    W=m*.5e-6
    h=width*evcm/2
    def area(d):return (atan((d+2*W)/h)-atan((d+W)/h))/pi
    f=area(m-line)
    rate=strength(nu,1)/5000**2*.0050760736731
    log(species+' meV width_meV b/kg band area count/yr/1Å²',1000*line,2000*h,strength(nu,1),f,rate*f)
    assert abs(f/(W*h/(pi*((m-line+1.5*W)**2+h**2)))-1)<1e-8
def geose(r,d,h,g,plane=False):
    def layers(a):
        return sqrt(h*h-a*a/3),sqrt(d*d-a*a/3),g if plane else sqrt(g*g-a*a/3)
    a=brentq(lambda a:sum(w*y for w,y in zip([2,2,1],layers(a)))*3-r*a,3.,5.)
    c=r*a
    l,t,_=layers(a)
    return (a,c,l/c,(l+t)/c)
def compare(tag,first,last,report=True):
    a,c,b,x=first
    A,C,B,X=last
    ma=(A-a)/a
    mc=(C-c)/c
    f=(2*ma+mc)/3
    p=c*(B-b)/f
    q=c*(X-x)/f
    M=208.98
    N,nu1,nu2=(78.97,73,173) if tag.startswith('Se') else (127.6,62,134)
    ell=sqrt(2*(M*p*p+N*q*q)/(2*M+3*N))
    if report:log(tag+' ea ec norm slBi slX lever blo bhi',ma,mc,f,p,q,ell,strength(nu1,ell),strength(nu2,ell))
    return ell
te=[(4.3674,30.0228,.4000,.2070),(4.3227,29.8708,.3999,.2077),(4.3054,29.7343,.4002,.2069),(4.2807,29.5325,.3995,.2038)]
for i in range(1,4):compare('Te1-'+str(i+1),te[0],te[i])
first=(6.969,3.006,3.124,3.261)
last=(6.935,2.981,3.087,3.112)
for alt in [False,True]:
    F=geose(*first,alt);L=geose(*last,alt)
    log('Se geometry a c b x',*F,*L)
    compare('Se plane' if alt else 'Se bond',F,L)
    sets=[[geose(*(t+y for t,y in zip(row,ds)),alt) for ds in product([-.005,.005],repeat=4)] for row in [first,last]]
    ell=[compare('Se',a,b,False) for a,b in product(*sets)]
    log('corner minimum and maximum',min(ell),max(ell))
r,t,u,v=z.Reals('r t u v')
for label,conds,goal in [
 ('known two directions',[r+t==u+v,2*r+t==2*u+v,r!=u],z.unsat),
 ('hydrostatic null and bright',[2*r+t==1,2*u+v==1,r+t==0,u+v==1],z.sat)]:
    s=z.Solver();s.add(*conds);result=s.check();print(label,result);assert result==goal
