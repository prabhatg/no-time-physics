"""Compute design expectations and exposure only. No observed event counts are read or drawn."""
import json
import math
from pathlib import Path
from statistics import NormalDist

cfg=json.loads(Path('settings.json').read_text())
tube=cfg['k_detector']
omega=tube['heads']*(1-tube['distance_cm']/math.hypot(tube['distance_cm'],tube['radius_cm']))/2
eff_k=omega*tube['fluorescence_yield']*tube['transmission']*tube['absorption_and_selection']
eff_b=cfg['positron_tag_efficiency']
rows={}
for name,b in cfg['branches'].items():
    k=b['k']
    beta=1-k-b['l']-b['m_plus']
    p=k/(k+beta)
    m=cfg['parents_issued_example']*b['branch_share']*(k+beta)
    ek=b['classification_acceptance']*eff_k
    eb=b['classification_acceptance']*eff_b
    # Delta-method tagged K/(K+β+) binomial equivalent, with two separate tag efficiencies.
    # Sensitivity to migrations and higher feeding is costed separately.
    neff=m/((1-p)/ek+p/eb)/cfg['response_variance_inflation']
    rows[name]=dict(k=k,beta=beta,p=p,odds=k/beta,ek=ek,eb=eb,
        expected_raw_K=m*p*ek,expected_raw_beta=m*(1-p)*eb,
        nominal_lost_K=1-ek,nominal_lost_beta=1-eb,
        effective_issues=neff,required_issued_for_target=cfg['parents_issued_example']*b['required_neff']/neff)
g,e=rows['ground'],rows['excited']
ratio=e['odds']/g['odds']
margin=cfg['branch_specific_relative_atomic_range']
rate=cfg['assumed_initial_total_decay_rate_per_second']
tau=cfg['half_life_s']/math.log(2)
parents_per_cycle=rate*tau*(-math.expm1(-cfg['open_s_per_cycle']/tau))
ncycle=math.ceil(cfg['parents_issued_example']/parents_per_cycle)
def variance(row):
    return row['p']*(1-row['p'])/row['effective_issues']
def logvariance(row):
    return 1/(row['p']*(1-row['p'])*row['effective_issues'])
out=dict(artifact='prospective design only',branches=rows,solid_angle_fraction=omega,
    common_K_tag=eff_k,common_beta_tag=eff_b,ratio_of_odds=ratio,log_ratio=math.log(ratio),
    delta_p=e['p']-g['p'],rival_ratio=1.,rival_delta_p=0,
    allowed_model_ratio_audit=[ratio*(1-margin)/(1+margin),ratio*(1+margin)/(1-margin)],
    combined_sigma_log_odds_example=math.sqrt(logvariance(e)+logvariance(g)+cfg['uncertainty_log_odds_calibration_budget']**2),
    combined_sigma_delta_example=math.sqrt(variance(e)+variance(g)+cfg['uncertainty_difference_calibration_budget']**2),
    target_max_sigma_log_odds=cfg['max_combined_sigma_log_odds'],target_max_sigma_delta=cfg['max_combined_sigma_difference'],
    two_sided_critical_z=NormalDist().inv_cdf((1+cfg['confidence'])/2),
    expected_parent_decays_per_live_gate=parents_per_cycle,cycles_for_example=ncycle,
    wall_hours_at_example_rate=ncycle*cfg['cycle_s']/3600,
    fraction_of_selected_run_at_rate=(cfg['open_s_per_cycle']/cfg['cycle_s']))
Path('planning.json').write_text(json.dumps(out,indent=2)+'\n')
