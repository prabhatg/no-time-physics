"""Two common nuisance scales, profile both as in LAW-0348."""
from likelihood import *
def pure(n):
    x,B,F,S=prepare(n,0)
    sn=np.r_[1.,0.,np.zeros(n)]
    sn2=sn@S@sn
    model=np.where(kind=='DM_over_rs',z,np.where(kind=='DH_over_rs',1,z))
    den=model@Q[1:,1:]@model
    scale=-(model@Q[0,1:])/den
    bao2=Q[0,0]-scale**2*den
    return np.array([sn2+bao2,sn2,bao2,scale])
for n in [64,128]:
    ref=score(None,0,0,n)[0];ds=pure(n)
    print(n,'reference and passive',*['%.6f'%a for a in ref])
    print(n,'pure de Sitter',*['%.6f'%a for a in ds])
    print(n,'delta',*['%.6f'%a for a in (ds-ref)[:3]])
    assert ds[0]-ref[0]>25
assert abs(pure(64)[0]-pure(128)[0])<.1
t=np.loadtxt('importance.log',skiprows=1)
for a,m,l,p,ess,se,h,err in t:
    assert ess>30 and se<.5
    print('GP',a,m,'mean-profile relative',p,'penalty 4 total delta %.3f'%(-2*l+4))
# Ti-Pt published central value, independent statistical and systematic errors
std=np.hypot(2.3,1.5)
print('MICROSCOPE null z %.5f positive95 %.5f e-15'%(1.5/std,-1.5+1.96*std))
print('Cassini null z %.5f'%(2.1/2.3))
print('Planck base LCDM dark/baryon %.5f'%(.120/.0224))
H=67.4*1000/3.085677581491367e22
print('T_H at H0 (K) %.6g'%(1.054571817e-34*H/(2*np.pi*1.380649e-23)))
for M in [2.435e18,1.2209e19]:
    rho=3*(H*6.582119569e-25)**2*(2.435e18)**2*.685
    print('Planck density convention',M,'log10 gap %.5f'%np.log10(M**4/rho))
