"""Laboratory challenge at the frozen acoustic root. Independent clock check included."""
import math as m
import subprocess,sys
from scipy.stats import binom
from geometry import Curve,out
hbar,c,e,G=6.62607015e-34/(2*m.pi),299792458.,1.602176634e-19,6.67430e-11
H100=1.e5/3.085677581491367e22
X=Curve()
rho=X.v*3*H100**2*c**2/(8*m.pi*G)
energy=(rho*(hbar*c)**3)**.25
tau=hbar/energy
w=2*m.pi*12642821000
gamma=(1-m.cos(w*tau))/tau
out('rho_energy_meV_tau_length_m_phase',rho,energy/e*1000,tau,c*tau,w*tau)
out('mass_limit_meV',X.x*energy/e*1000)
out('pair_equal_rate_time_logV',2*gamma,.5/gamma,-1.6*gamma)
out('pair_calibrated_min_logloss',.8*w*w*tau)
out('shared_logloss',.8*(2*m.sin(m.pi*2430*tau)**2)/tau)
out('one_ion_logloss_960s_fitted_ratio',960*gamma,m.exp(-960/5500))
out('max_tau_private_for_V01',m.log(10)/(.8*w*w))
out('relative_gamma_variation_over_wm',*[(X.v/Curve(wm=a).v)**.25 for a in (.142,.144)])
def reject(p):return binom.cdf(455,1000,p)+binom.sf(544,1000,p)
alpha=1-(1-reject(.5))**2
power=reject(.5+.1/m.sqrt(2))
out('size_worst_axis_power_lower',alpha,power)
assert alpha<.01 and power>.95
r=subprocess.check_output([sys.executable,'-B','poisson_clock.py',str(rho)],text=True)
assert abs(float(r.split('single_Gamma_Hz = ')[1].split()[0])/gamma-1)<1e-10
print(r,end='')
