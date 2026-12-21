"""Agent B checks for LAW-0388 (#821). Independent code; mpmath + numpy."""
import mpmath as mp, numpy as np
mp.mp.dps=30
a=mp.mpf(1)/2
# 1. clockwork chain: truncated Jacobi resolvent vs closed form
def G_closed(z):
    return (mp.sqrt((z+1+a**2)**2-4*a**2)-z+1-a**2)/(2*z*(1-a**2))
def G_trunc(z,N=400):
    M=np.zeros((N,N))
    for j in range(N):
        M[j,j]=1+a**2 if j>0 else a**2   # (Q*Q)_00 = a^2, others 1+a^2
        if j+1<N: M[j,j+1]=M[j+1,j]=-float(a)
    M[N-1,N-1]=1.0                         # free far end: only the j=N-2 bond reaches it
    e=np.zeros(N); e[0]=1
    return np.linalg.solve(float(z)*np.eye(N)+M,e)[0]/(1-float(a)**2)
for z in (1,2):
    print('1 z=%d closed %s truncated(N=400) %.12f equal-weight pole %s'%(z,mp.nstr(G_closed(mp.mpf(z)),14),G_trunc(z),mp.nstr(1/mp.mpf(z)+mp.mpf(1)/3/(z+1),14)))
sm,sp=(1-a)**2,(1+a)**2
nu=lambda s: mp.sqrt((sp-s)*(s-sm))/(2*mp.pi*s*(1-a**2))
mom=[mp.quad(lambda s: nu(s)*s**k,[sm,sp]) for k in range(3)]
print('1 continuum mass %s, mean s %s, mean s^2 %s, support [%s,%s]'%(mp.nstr(mom[0],12),mp.nstr(mom[1]/mom[0],12),mp.nstr(mom[2]/mom[0],12),sm,sp))
print('1 zero-mode weight from residue: %s'%mp.nstr(mp.limit(lambda z: z*G_closed(z),0),12))
P=lambda R: 1+mp.quad(lambda s: nu(s)*mp.e**(-R*mp.sqrt(s)),[sm,1,sp])
print('1 potential multiplier R=1: spring %s, pole %s'%(mp.nstr(P(1),8),mp.nstr(1+mp.e**-1/3,8)))
# 2. A's two-pole rival and a range discriminator
R1=3*(G_closed(mp.mpf(1))-1); A=R1/(4*(2*R1-1)); B=A-mp.mpf(5)/4
u,v=sorted(mp.polyroots([1,-A,B])); w=(v-1)/(v-u)
rival=lambda z: 1/z+(w/(z+u)+(1-w)/(z+v))/3
print('2 rival u %s v %s w %s; z=2 rival %s spring %s diff %s'%(mp.nstr(u,9),mp.nstr(v,9),mp.nstr(w,9),mp.nstr(rival(2),11),mp.nstr(G_closed(mp.mpf(2)),11),mp.nstr(rival(2)-G_closed(mp.mpf(2)),7)))
Pr=lambda R: 1+(w*mp.e**(-R*mp.sqrt(u))+(1-w)*mp.e**(-R*mp.sqrt(v)))/3
for R in (1,3,6,10,20):
    print('2 R=%2d correction P-1: spring %s rival %s ratio %s'%(R,mp.nstr(P(R)-1,6),mp.nstr(Pr(R)-1,6),mp.nstr((P(R)-1)/(Pr(R)-1),5)))
# band-edge asymptotics: int (s-s_-)^(1/2) e^{-R sqrt s} ~ R^{-3/2} e^{-R sqrt(s_-)}
R=mp.mpf(40); asym=nu_c=mp.sqrt(sp-sm)/(2*mp.pi*sm*(1-a**2))*mp.gamma(mp.mpf(3)/2)*(2*mp.sqrt(sm))**mp.mpf(1.5)*R**mp.mpf(-1.5)*mp.e**(-R*mp.sqrt(sm))
print('2 R=40 exact %s, band-edge asymptote %s'%(mp.nstr(P(R)-1,6),mp.nstr(asym,6)))
# impulse response at zero momentum: band part int nu sin(sqrt s t)/sqrt s ds decays like t^{-3/2}
resp=lambda t: mp.quad(lambda s: nu(s)*mp.sin(mp.sqrt(s)*t)/mp.sqrt(s),mp.linspace(sm,sp,40))
env=lambda t: max(abs(resp(t+k*mp.mpf(0.25))) for k in range(16))
print('2 band impulse-response envelope t=20,40,80: %s %s %s (t^-3/2 ratios would be 0.354)'%tuple(mp.nstr(env(t),5) for t in (20,40,80)))
# 3. hyperbolic Laplace identity p^2 F = 4 pi int tau g (p tau) K1(p tau) dtau, test g = exp(-tau^2)
g=lambda tau: mp.e**(-tau**2); p=mp.mpf('1.3')
lhs=p**2*4*mp.pi*mp.quad(lambda t: mp.e**(-p*t)*mp.quad(lambda r: r**2*g(mp.sqrt(t*t-r*r)),[0,t]),[0,2,mp.inf])
rhs=4*mp.pi*mp.quad(lambda tau: tau*g(tau)*p*tau*mp.besselk(1,p*tau),[0,mp.inf])
print('3 p=1.3: direct %s, K1 form %s'%(mp.nstr(lhs,12),mp.nstr(rhs,12)))
# 4. Lee signed contour crossing and ratio of conditional ceilings to it
l25,l28=mp.mpf(-1.27),mp.mpf(-.886)
x=mp.e**(mp.log(25)+(mp.log(1)-mp.log(1.27))*(mp.log(28)-mp.log(25))/(mp.log(.886)-mp.log(1.27)))
lin=25+(-1-l25)*(3)/(l28-l25)
print('4 alpha=-1 crossing log-log %s um, linear %s um; 18.15 mm / crossing = %s, 1.858 mm / crossing = %s'%(mp.nstr(x,6),mp.nstr(lin,6),mp.nstr(18150/x,4),mp.nstr(1858/x,4)))
# 5. positive band is sandwiched between two single Yukawas of strength 1/3
Es=mp.quad(lambda s: nu(s)*mp.sqrt(s),[sm,1,sp])/mom[0]
print('5 E[sqrt s] = %s: Jensen gives (1/3)exp(-%s R) <= P-1 <= (1/3)exp(-0.5 R); ranges L/%s and 2L'%(mp.nstr(Es,8),mp.nstr(Es,6),mp.nstr(Es,6)))
for R in (1,3,10):
    print('5 R=%d lower %s spring %s upper %s'%(R,mp.nstr(mp.e**(-Es*R)/3,6),mp.nstr(P(R)-1,6),mp.nstr(mp.e**(-R/mp.mpf(2))/3,6)))
