"""Parent calibrations and conditional event likelihoods in GeV and proton years."""
import math as m
import numpy as np
from scipy.special import logsumexp
from flint import arb as A, ctx
ctx.prec=150
def show(k,*r):print(k,*[f'{v:.9g}' for v in r])
def enclosed(k,*r):print(k,*[A(v).str(11) for v in r])
V=2.435e18
f=m.sqrt(V*.938272)
epsilon=m.sqrt(.015**2+.020**2+.025**2)/.159
# SK Table IV. Conventional + additional mass, enlarged volume efficiencies.
exp_eff=sum((a+b)*(c+d) for a,b,c,d in zip([92.1,49.1,31.9,199.5],
 [19.3,10.3,6.7,41.8],[18.3,16.6,18.7,18.2],[20.,19.4,20.3,19.2]))*.01e9*10*6.02214076e23/18.01528
def life(mu,x,h1,h2):
    mp=.938272
    width=mp*(1-(.134977/mp)**2)**2/(32*m.pi)*(4*m.pi/x/mu**2)**2
    width*=(1.247*.159)**2/2*(h1*h1+(1+.974**2)**2*h2*h2)
    return 6.582119569e-25/(365.25*86400*width)
a=life(6.1482222e15,33.58823,2.5270679,2.7019269)
b=life(1.4753086e16,24.649208,2.9176194,3.1517569)
assert abs(a/3.548082e34-1)<1e-6 and abs(b/4.6736835e35-1)<1e-6
S=exp_eff/np.array([a,a,a,b])
show('exposure Wrelative tau0 tau7 s0 s7',exp_eff,epsilon,a,b,S[0],S[3])
print('order bare S2 quadratic seven')
E=np.array([2,8,14,8])/3
show('abs_g_1e-13',*np.abs((E-1.92)*1e13/(2*m.pi*137.036*f)))
show('R_solar',*((E-1.92)/(2/3-1.92))**4)
def moment(s,j):
    # SK zero candidates, plus j simulated candidates at 5x exposure with background .6
    # Analytically integrate w ~ N(1,epsilon²) by an exponential tilt.
    A=1 if j is None else 6
    d=1+2*A*s*epsilon**2
    base=np.exp(-A*s/d)/np.sqrt(d)
    if j is None:return base
    mu=1/d
    var=epsilon**2/d
    M=[1.,mu]
    for i in range(2,2*j+1):M.append(mu*M[i-1]+(i-1)*var*M[i-2])
    return base*m.exp(-.6)*sum(m.comb(j,l)*.6**(j-l)*(5*s)**l*M[2*l]
                                for l in range(j+1))/m.factorial(j)
def evaluate(n,output):
    x,w=np.polynomial.legendre.leggauss(n)
    w=w/2
    z=1.92+.04*x[:,None,None]
    h=1+.2*x[None,:,None]
    lam=3+4*h*((E-z)/(2/3-1.92))**4
    solar={}
    for K in (3,7,95):
        L=K*np.log(lam)-lam-m.lgamma(K+1)+np.log(w[:,None,None]*w[None,:,None])
        solar[K]=logsumexp(L,axis=(0,1))
        assert solar[K][1]==solar[K][3]
    ret=list(solar.values())
    for case,k,c in [('fixed',np.ones(n),1),('logk',np.exp(m.log(.7)+(x+1)*m.log(1.5/.7)/2),1),('noX',np.ones(n),0)]:
        s=S[None,:]*(c/k[:,None]**2)**2
        p=np.log(w@moment(s,None))
        if output:show(case+' lnZ_SK, BF7/S2',*p,m.exp(p[3]-p[1]))
        ret.append(p)
        for K in (3,7,95):
            r=p+solar[K]
            if output:show(case+' SK+solar'+str(K)+' lnBF_vs_bare',*(r-r[0]))
        for j in (0,3,8):
            r=np.log(w@moment(s,j))
            ret.append(r)
            if output:show(case+' SK+future'+str(j)+' lnBF7/S2, future_only_conditional',r[3]-r[1],(r-p)[3]-(r-p)[1])
    return np.array(ret)
assert np.max(abs(evaluate(48,False)-evaluate(96,True)))<1e-10
# Validate exact Gaussian tilt against independent Hermite integration for fixed k.
x,w=np.polynomial.hermite.hermgauss(160)
s=S[None,:]*(1+m.sqrt(2)*epsilon*x[:,None])**2
for j in (None,0,3,8):
    value=np.exp(-s)
    if j is not None:value*=np.exp(-.6-5*s)*(.6+5*s)**j/m.factorial(j)
    assert np.max(abs((w@value)/m.sqrt(m.pi)-moment(S,j)))<1e-11
# Quadratic cutoff response from the isolated determinants. No finite matching assumed.
B=16*A.pi()**2
F2=A('2.435e18')*A('.938272')
H2=A(1555850)**4/(3*A('2.435e18')**2)
t=A('.052662')
enclosed('B proxy m_crit and eta1100', (B*F2*H2*t).root(4),A(1100)**4/(B*F2*H2))
D=3*A('2.0071e-12')**2
seven=A(15*45000**2+6*300000**2+2*1100**2)/F2
for label,N in [('three',D),('seven',seven)]:
    R=4*N*45000**2/(B*H2)
    enclosed(label+' sum_dy2 eta45TeV eta/tree allowed_cutGeV',N,R,R/t,(B*H2*t/(4*N)).sqrt())
    if label=='three':assert R<t
    else:assert R>10**13
# One massless channel per chirality, diagonal flavor couplings.
for M in (45000,300000):
    width=A('1e-16')*M/(32*A.pi())
    enclosed('M Gamma tau_s c_tau_m',M,width,A('6.582119569e-25')/width,A('1.973269804e-16')/width)
# Color response with broken electroweak background. No weak multiplicity in T of a single component.
r=A('.01')
contrast=((1+r)*(1+r).log()+(1-r)*(1-r).log())/4
for g in ['.8','1','1.16']:
    for tag,N in [('three',D/3),('seven',A(5*45000**2+2*300000**2)/F2)]:
        K=192*2*A(g)**4*N/B**3
        crit=(t*H2/(K*contrast)).sqrt()
        V=K*173**2*contrast/H2
        enclosed('top '+tag+' g Ks/H² V V17.3 crit_GeV r2ratio',A(g),K*173**2/H2,V,V/100,crit,contrast/(r*r/4))
        if tag=='seven':assert V>7
        else:assert V<t
# Exploratory independent EW response using the conditional parent FFV expression.
g=A('.65')
gp=A('.36')
gZ2=g*g+gp*gp
sW=gp*gp/gZ2
z=A(246)**2*gZ2/4
cw=1-sW
Dweight=3*gZ2*(sW/3)**2
Uweight=3*gZ2*(2*sW/3)**2
Qweight=3*(cw*g**2+gZ2*((A('.5')-2*sW/3)**2+(-A('.5')+sW/3)**2))
Lweight=cw*g**2+gZ2*(A('.25')+(-A('.5')+sW)**2)
for tag,T in [('three',Dweight*D/3),('seven',((Dweight+2*Qweight)*45000**2+2*Uweight*300000**2+Lweight*1100**2)/F2)]:
    R=24*T*z*contrast/(B**2*H2)
    enclosed('EW '+tag+' z T V critical_v_GeV',z,T,R,246*(t/R).sqrt())
Rtop=192*2*A('1.16')**4*(A(5*45000**2+2*300000**2)/F2)*173**2*contrast/(B**3*H2)
enclosed('joint seven residual critical_v_GeV g3_cancel',Rtop-R,246*(t/(Rtop-R)).sqrt(),A('1.16')*(R/Rtop).root(4))
assert Rtop-R>29
