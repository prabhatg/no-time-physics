import csv,json,math
from itertools import product
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parent
X=json.loads((ROOT/'observations.json').read_text())
def save(file,rows):
    with (ROOT/file).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader()
        for row in rows:w.writerow({k:format(v,'.11g') if isinstance(v,float) else v for k,v in row.items()})
def spectroscopy():
    x=X['photo_mass'];s=['silicon','sulfur','deuterium']
    v=np.array([x[k+'_lambda_pm'] for k in s]+[x['silicon_mass_u'],x['sulfur_mass_u'],x['D_minus_2H_u'],x['molar_h_J_s_per_mol']])
    sig=np.array([x[k+'_lambda_sigma_pm'] for k in s]+[x['silicon_mass_sigma_u'],x['sulfur_mass_sigma_u'],x['D_minus_2H_sigma_u'],x['molar_h_sigma']])
    def derived(v):
        si,su,de,ms,mu,md,nh=v
        k=nh/(.001*299792458)*1e12
        a,b=1/si-1/de,1/su-1/de
        dm_si,dm_s=ms+md,mu+md
        pred=dm_si*b/a
        return np.array([1-dm_si/(k*a),1-dm_s/(k*b),pred,dm_s,pred-dm_s,pred/dm_s-1])
    names=('si_one_minus_mass_over_photon','s_one_minus_mass_over_photon','transfer_s_mass_pred_u','transfer_s_mass_observed_u','transfer_residual_u','transfer_fractional_residual')
    val=derived(v)
    # One shared deuterium wavelength and one shared D-2H offset in each derivative.
    jac=np.array([derived(v.astype(complex)+1j*e*1e-25).imag/1e-25 for e in np.eye(len(v))]).T
    terms=jac*sig; sigma=np.linalg.norm(terms,axis=1)
    assert abs(derived(v*np.array([1.01,1.01,1.01,1,1,1,1]))[-1]-val[-1])<2e-14
    assert jac[-1,-1]==0
    save('mass-energy.csv',[dict(quantity=k,value=float(t),sigma_assumed_independent=float(sd),sigma_upper_arbitrary_correlations=float(sum(abs(q)))) for k,t,sd,q in zip(names,val,sigma,terms,strict=True)])
def neutron():
    x=X['beta'];K,sk=x['K_s'],x['K_sigma_s'];lam=x['abs_lambda'];sl=math.hypot(x['lambda_stat'],x['lambda_syst'])
    den=1+3*lam*lam;p=K/den;sp=math.hypot(sk/den,6*K*lam*sl/den**2)
    trap=x['storage_s'];beam=x['beam_s'];stm=math.hypot(x['storage_stat_s'],x['storage_sys_minus_s']);stp=math.hypot(x['storage_stat_s'],x['storage_sys_plus_s']);sb=math.hypot(x['beam_stat_s'],x['beam_sys_s'])
    # z uses the measurement's side directed towards the prediction.
    rows=[]
    for mode,y,em,ep in [('storage',trap,stm,stp),('proton_beam',beam,sb,sb)]:
        dr=p-y
        rows.append(dict(readout=mode,predicted_beta_partial_s=p,model_sigma_s=sp,measured_s=y,err_minus_s=em,err_plus_s=ep,model_minus_observed_s=dr,z=dr/math.hypot(sp,(ep if dr>=0 else em))))
    save('decay.csv',rows)
    rr=[]
    for method,partial,err in [('coupling_and_asymmetry',p,sp),('beam_proton_count',beam,sb)]:
        br=trap/partial
        rr.append(dict(method=method,inferred_proton_branch=br,err_minus=math.hypot(stm/partial,br*err/partial),err_plus=math.hypot(stp/partial,br*err/partial),implied_other_branch=1-br))
    save('selection.csv',rr)
def messengers():
    x=X['messenger'];c=299792458.;mpc=1e6*648000/math.pi*149597870700.
    lag=x['gamma_minus_GW_s'];sl=x['lag_sigma_s'];z=x['optical_host_redshift']
    ds=x['optical_D_L_Mpc'];sd=math.hypot(x['optical_random_Mpc'],x['optical_systematic_Mpc'])
    rows=[]
    def eps(dl,z,arrive,intrinsic):
        t=dl*mpc/((1+z)*c);r=(arrive-(1+z)*intrinsic)/t
        return r/(1-r)
    for mode,d,rz,maxdelay in [('collaboration_low_z_convention',x['paper_lower_Mpc'],0.,10.),('SBF_same_10s_source_window',ds,z,10.),('SBF_1s_source_window',ds,z,1.),('SBF_30s_source_window',ds,z,30.)]:
        bound=[eps(d,rz,lag,tau) for tau in (maxdelay,0.)]
        distances=[d] if mode.startswith('collaboration') else [d-sd,d+sd]
        box=[eps(dd,rz,tt,tau) for dd,tt,tau in product(distances,(lag-sl,lag+sl),(0.,maxdelay))]
        rows.append(dict(model=mode,d_l_Mpc=d,source_max_s=maxdelay,epsilon_lo=min(bound),epsilon_hi=max(bound),sensitivity_lo=min(box),sensitivity_hi=max(box)))
    save('propagation.csv',rows)
    t=ds*mpc/((1+z)*c)
    witnesses=[]
    for e in [0.,-1e-15,3e-16]:
        tau=(lag-t*e/(1+e))/(1+z);assert 0<=tau<=10
        witnesses.append(dict(fractional_speed=e,intrinsic_lag_s=tau,reconstructed_arrival_lag_s=(1+z)*tau+t*e/(1+e)))
    save('lag-witnesses.csv',witnesses)
    v=x['group_Hubble_velocity_km_s'];sv=x['velocity_sigma_km_s'];dg=x['siren_D_L_Mpc']
    save('distance.csv',[dict(instrument='optical_SBF',D_L_Mpc=ds,minus_Mpc=sd,plus_Mpc=sd,low_z_velocity_over_distance=v/ds),
                         dict(instrument='GW_waveform',D_L_Mpc=dg,minus_Mpc=x['siren_minus_Mpc'],plus_Mpc=x['siren_plus_Mpc'],low_z_velocity_over_distance=v/dg)])
    assert abs(v/ds*math.hypot(sv/v,sd/ds)-5.93)<.1
if __name__=='__main__':spectroscopy();neutron();messengers()
