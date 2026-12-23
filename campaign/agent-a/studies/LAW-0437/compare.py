"""Published summaries, explicitly conditional likelihoods, and sensitivity checks."""
from physics import *
from scipy.stats import norm,poisson
from scipy.special import gammaln,logsumexp
# Gran Sasso. One common fixed b, or common gamma-distributed background.
N,b=576,506.
R=(gauss(1)/heat(K))**(1/3)
signal=1.756e-29*f/(8*pi*R**3)
def loglr(s):return N*np.log1p(s/b)-s
def logmix(s,cv):
    if not cv:return loglr(s)
    a=1/cv**2
    p=a/(b+a)
    j=np.arange(N+1)
    bg=gammaln(a+j)-gammaln(a)-gammaln(j+1)+a*log(p)+j*np.log1p(-p)
    return logsumexp(bg+poisson.logpmf(N-j,s))-bg[-1]
show('Ge_S_B_obs_conditional_logLR',signal,b,N,loglr(signal))
show('background_free_logtail_bound',-signal+N+N*log(signal/N))
for cv in (0,.1,.3):
    show('b_CV_logBF',cv,logmix(signal,cv))
    for lower in (-8,-5):
        # One free radiation suppression, log-uniform 10^lower to 1
        Z,err=quad(lambda x:exp(logmix(signal*10**x,cv)),lower,0,
                   points=[-4,-3,-2],epsabs=1e-9,epsrel=1e-9)
        assert err <1e-6*Z
        show('log10_prior_low_BF_suppressed_vs_null',lower,Z/(-lower))
for k in (1e11,2e11,5e11):
    s=signal*(k/K)**3
    show('K_Ge_logLR',k,s,loglr(s))
# Band-only interference envelope, no model for unmeasured high k
# normalized coherence multiplied by exp(-x); Gaussian amplitude observations
def amp(x,y,sd,cap):
    a=exp(-x)
    return (norm.cdf((cap*a-y)/sd)-norm.cdf(-y/sd))/(a*cap)
for mass,t in ((172000*u,2*.983/160),(133*u,70)):
    xmax=4*f*G*mass**2*K*t/(pi*h)
    show('mass_u_exposure_s_band_ceiling',mass/u,t,xmax)
    if t==70:
        x=gamma(mass,1.9e-6)*t
        show('Cs_exponent_gaussian_max_logLR_shift_at_2.9fit_sigma',x,-.5*(2.9*np.expm1(-x))**2)
    else:
        sphere=1.2*f*G*mass**2*t/(4e-9*h)
        show('smooth_sphere_large_d',sphere)
        for y in (.1,.08):
            logs=[log(amp(v,y,.01,.20)/amp(0,y,.01,.20)) for v in (sphere,xmax)]
            show('Na_V_logBF_sphere_and_ceiling',y,*logs)
# Discrete self terms at high k. Sidedness S_1=2 dVar/dt
M=1.928
a=sqrt(4*auto(M,196*u))/M*1e15
show('LPF_band_ASD_fm',a)
def lpf(added,cap):
    return quad(lambda z:norm.pdf(5.2,loc=sqrt(z*z+added**2),scale=.1),0,cap,
                points=[5,5.2,5.4],epsabs=1e-13)[0]/cap
for cap in (8,15):show('bg_ASD_cap_LPF_logBF',cap,log(lpf(a,cap)/lpf(0,cap)))
show('Fuchs_force_ASD_N_Hz_150u_scale_ratio',sqrt(2*auto(.43e-6,150*u)),sqrt(2*auto(.43e-6,150*u))/5e-16)
show('UF_equivalent_force_ASD_N_Hz_197u_bound_ratio',sqrt(2*auto(.00826/.222**2,197*u)),sqrt(2*auto(.00826/.222**2,197*u))/2e-13)
g=np.array([6.674184,6.674484])
sd=g*np.array([11.64,11.61])*1e-6
show('HUST_difference_z_independent',(g[1]-g[0])/np.linalg.norm(sd))
show('mean_G_noise_only_fixed_variance_logBF',0.)
assert signal>60000 and loglr(signal)<-60000 and 0<a<.01
# Organic molecules and free-fall atom scale checks. Pulse and velocity approximations.
for mass,t in ((25000*u,2/261),(87*u,2.3)):
    x=4*f*G*mass**2*K*t/(pi*h)
    show('scale_mass_time_xmax',mass/u,t,x)
    if mass>1000*u:
        show('organic_logBF_at_ceiling',log(amp(x,.25,.03,.5)/amp(0,.25,.03,.5)))
# Nanocantilever: single-atom mass envelope bounded by 150 u in NdFeB / Si
dT=auto(1,150*u)*38000/(2*1.380649e-23*2*pi*3084)*1e3
show('dT_mK_logLR_upper_response',dT,(.28*dT-.5*dT*dT)/1.18**2)
# Explicit pointlike, sharp-band two-body channel. Use smooth common overlap
# for the mean Newton force; hard truncation can give ringing in derivatives.
m=133*u
M=197*u
d=1e-9
x=1e-7
df=G*M*m*(1/x**2-1/(x+d)**2)
g=gamma(m,d)
V=auto(M,M)
# analytic sharp Fourier band force kernel
force=lambda r:G*M*m*2/pi*(sici(K*r)[0]-sin(K*r))/r**2
dfk=force(x)-force(x+d)
show('Newton_dF_sharp_dF_N_total_Gamma_k_meas_Vp',df,dfk,g,g/(2*(1+r*r)),V)
show('product_ratio_to_sharp_min',8*g/(1+r*r)*V*r*r/(1+r*r)/dfk**2)
assert 8*g/(1+r*r)*V*r*r/(1+r*r)>=dfk**2
# log-information rate gain and calorimeter design sensitivity
mu=.999*.9*heat(K)*1e12
show('abs_log_gain_derivative_Fisher_16',mu*(r-1/r)/f,(mu*(r-1/r)/f/10)**2)
# Bound spectral overlap for a positive measurement, unbiased feedback
for t in (.2,.5,1,2,4):
    p=np.array([.2,.5,.3])
    y=np.array([-2.,.2,1.])
    y-=p@y
    y*=t
    score=y/(p@(y*y))
    I=p@(score*score)
    var=p@(y*y)
    assert abs(p@score)<1e-12 and abs(p@(y*score)-1)<1e-12
    assert I/8+var/2>=.5-1e-12
    show('unit_kernel_scale_loss',t,I/8+var/2)
gR=f*G*m*m/h*(1/(sqrt(pi)*R)-erf(d/(2*R))/d)
show('Gaussian_pair_R_m_Gamma_total_k_meas_Vp_fb_one_sided_ASD',R,gR,gR/(2*(1+r*r)),V*r*r/(1+r*r),sqrt(2*V))
show('Gaussian_product_ratio',8*gR*V*r*r/((1+r*r)**2*df**2))
