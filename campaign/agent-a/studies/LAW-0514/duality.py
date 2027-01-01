"""Published-summary audit. No joint score across rows. No siren data."""
from math import log,exp,sqrt
from statistics import NormalDist
N=NormalDist()
zcrit=N.inv_cdf(1-.025/128)
def fmt(*x):
    print(' '.join('%.8g'%v if isinstance(v,float) else str(v) for v in x))
def score(label,value,err,pred,null):
    r=(value-pred)/err
    r0=(value-null)/err
    d=abs(pred-null)/err
    power=N.cdf(d-zcrit)+N.cdf(-d-zcrit)
    fmt(label,value,err,pred,null,r,-.5*r*r,.5*(r0**2-r**2),power,abs(pred-null)/(zcrit+N.inv_cdf(.9)))
def X(z,wave):
    # rest wavelength [nm]. Local wavelength is wave*(1+z)/(1+z').
    obs=wave*(1+z)
    return max(0., log(min(1+z,7.,obs/91.2)/max(1.,obs/820.8)))
def tau(z,c=0.):
    # c=0: raw rest B. c=3: toy magnitude m_B - 3(B-V).
    x,y=X(z,440.),X(z,550.)
    return -x+c*(x-y)
for wave in [440.,550.,1250.,1650.]:
    fmt('rest_nm z_cut',wave,820.8/wave-1)
for z in [.023,.06,.35,.45,.51,.706,.934,1.,2.33,6.]:
    fmt('z eta_B eta_V eta_J',z,*[exp(-X(z,w)/2) for w in [440.,550.,1250.]])
    assert X(z,1250.)==0
    if z<=.45:
        assert abs(X(z,440.)-log(1+z))<1.e-12 and abs(tau(z,3)+log(1+z))<1.e-12
for obs in [100.,300.,600.,3000.]: # GHz
    wave=299792458./obs
    fmt('GHz min_local_nm exposure',obs,wave/7,X(1100.,wave/1101))
    assert X(1100.,wave/1101)==0.
fmt('critical',zcrit)
print('row measurement SE prediction null residual_z logLvsSat logLvsNull power SE90')
# Tiwari et al v2, Figure 2 and Eqs. 15-18.
score('geometry',.990,.008,1.,1.)
score('geom-only-control',.990,.008,.92,1.)
score('thermal-epsilon',-.0106,.0124,0.,0.)
score('thermal-control',-.0106,.0124,1./3,0.)
# These two points are transformations of the same epsilon measurement.
for z,val,sd in [(1,1.011,.013),(2,1.017,.020)]:
    score('beta'+str(z),val,sd,1.,1.)
# Direct FIRAS color: 14.97 / 4.99 = 3. Intensities MJy/sr. See LAW-0512.
def grey(I,J):
    w=(sqrt(108*I/J-3)-1)/2
    nu=4.99*100*299792458.
    return I*1.e-20*(w-1)*299792458.**2/(2*6.62607015e-34*nu**3)
amp=grey(381.493,49.223)
score('FIRAS-grey-stress',amp,.01,1.,1.)
score('FIRAS-ungated-spectrum',amp,.01,7.,1.)
# 2506.17926 Table 4. Natural-log opacity differences. Adjacent rows correlated.
pairs=[(.295,.510,-.034,.057,.024,.068),(.510,.706,.036,.050,.029,.077),
       (.706,.934,-.050,.064,-.105,.130),(.934,1.321,.026,.066,.149,.129),
       (1.321,1.484,-.001,.066,-.152,.097),(1.484,2.330,.240,.231,.159,.314)]
for x,y,g,d,f,e in pairs:
    for c in (0.,3.):
        pred=tau(y,c)-tau(x,c)
        if abs(pred)<1e-14: pred=0.
        for name,o,s in [('GPR',g,d),('FKM',f,e)]:
            score('%s-%.3f-%.3f-c%d'%(name,x,y,c),o,s,pred,0.)
# Diagnostic only if the wavelength cutoff is removed from SN propagation.
# 2506.17926 Table 3 power law epsilon, use larger posterior error.
score('unbroken-power-law',.0473,.0530,-.5,0.)
