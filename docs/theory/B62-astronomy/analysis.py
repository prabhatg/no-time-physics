import csv
import json
import math
from pathlib import Path

def write(name,rows):
    with open(name,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        for r in rows:w.writerow({k:format(v,'.12g') if isinstance(v,float) else v for k,v in r.items()})
x=json.loads(Path('inputs.json').read_text())
mev=x['mev_per_cm2s_to_W_per_m2']
q=x['helium_net_MeV']/2.
power=[]
for r in x['neutrinos']:
    n=r['flux']*r['scale']*mev
    mean=r['mean_MeV']
    power.append(dict(channel=r['id'],number_flux=r['flux']*r['scale'],neutrino_W_m2=n*mean,deposit_W_m2=n*(q-mean),gross_W_m2=n*q,alternate_deposit=n*r['bahcall_alpha']))
write('channels.csv',power)
heat=sum(r['deposit_W_m2'] for r in power)
escape=sum(r['neutrino_W_m2'] for r in power)
assert math.isclose(heat+escape,sum(r['gross_W_m2'] for r in power))
tsi=x['photon_flux_W_m2']

# Bounds for unknown correlations across four marginal errors of an affine sum.
# Within each published marginal combine systematic and statistical terms in quadrature.
unc=[]
for name,energy in [('deposit',lambda r:q-r['mean_MeV']),('neutrino',lambda r:r['mean_MeV'])]:
    for side in ['minus','plus']:
        terms=[mev*r['scale']*energy(r)*math.hypot(r['stat_'+side],r['sys_'+side]) for r in x['neutrinos']]
        total=sum(terms)
        unc.append(dict(channel=name,direction=side,independent_sigma=math.hypot(*terms),corr_lower_sigma=max(0,2*max(terms)-total),corr_upper_sigma=total))
write('uncertainties.csv',unc)
err={r['direction']:r['independent_sigma'] for r in unc if r['channel']=='deposit'}
variants={'four_pp_channels':heat,'alternate_coefficients':sum(r['alternate_deposit'] for r in power),
          'pep_low_metallicity':heat+(1.39-1.27)*1e8*mev*(q-1.445),
          'B8_from_SNO':heat+(x['sno_B8']['flux']-5.68)*1e6*mev*(q-6.735),
          'omitted_terms_1pct_TSI':heat+.01*tsi,
          'omitted_terms_2pct_TSI':heat+.02*tsi}
rows=[]
for label,d in variants.items():
    # Only the original sum uses its own propagated standard deviation.
    residual=d-tsi
    z=residual/math.hypot(err['minus' if residual>0 else 'plus'],x['photon_sigma']) if label=='four_pp_channels' else ''
    rows.append(dict(case=label,inferred_W_m2=d,observed_TSI=tsi,residual_W_m2=residual,pull_if_independent=z))
write('solar-balance.csv',rows)

sno=x['sno_B8']
p,n=x['neutrinos'][3],sno['flux']
z=(p['flux']-n)/math.hypot(p['stat_minus'],p['sys_minus'],sno['stat'],sno['sys_plus'])
f=[r['number_flux'] for r in power]
rbranch=2*f[1]/(f[0]+f[2]-f[1]-f[3])
write('detector-check.csv',[dict(Borexino_B8=p['flux'],SNO_B8=n,conditional_pull=z,ppII_to_ppI_ratio=rbranch,escaping_share=escape/(escape+heat))])

j=x['jpl_EM_bary']
e=j['e_J2000']+j['e_per_century']*(j['reference_year']-2000)/100
period=36525*360/(j['mean_longitude_deg_century']-j['perihelion_longitude_deg_century'])
fit=x['borexino_orbit']
rows=[]
for name,ee,per in [('JPL_approx',e,period),('steady_circular',0,period)]:
    for k,v,target,sd in [('eccentricity',ee,fit['ecc'],fit['ecc_sigma']),('period_days',per,fit['period_days'],fit['period_sigma_days'])]:
        if name=='steady_circular' and k=='period_days': continue  # Zero amplitude has undefined fitted period.
        rows.append(dict(model=name,parameter=k,predicted=v,observed=target,sigma=sd,pull=(v-target)/sd,inside_two_sigma=int(abs(v-target)<2*sd)))
write('annual-clock.csv',rows)
def eccentric_anomaly(m):
    u=m
    for _ in range(7): u -= (u-e*math.sin(u)-m)/(1-e*math.cos(u))
    assert abs(u-e*math.sin(u)-m)<1e-13
    return u
rows=[]
for day in range(0,366,5):
    u=eccentric_anomaly(2*math.pi*day/period)
    r=1-e*math.cos(u)
    ellip=1/r**2
    rows.append(dict(day_from_perihelion=day,r_over_a=r,steady_elliptic_flux=ellip,circular_source_brightness=ellip,circular_flux=ellip,steady_circular_flux=1))
write('orbital-witness.csv',rows)

# A linear lossless-in-the-ledger thermal reservoir. Time is in its supplied escape timescale.
# Analytic interval updates for piecewise constant primary power.
hist=[]
for name,a in [('steady',0.),('earlier_variable',.30)]:
    u=1.
    for t,pow_in in [(-3,1+a),(-2,1-a/math.e),(-1,1.)]:
        # F_gamma = U in unit-tau convention
        old=u
        u=pow_in+(u-pow_in)*math.exp(-1)
        outgoing=pow_in-(u-old)
        hist.append(dict(history=name,start_t_over_tau=t,end_t_over_tau=t+1,fusion_input=pow_in,initial_stored=old,final_stored=u,emitted_energy=outgoing))
    assert abs(u-1)<1e-14
write('storage-witness.csv',hist)
