"""Assess a frozen common redshift transfer against two published held-out instruments."""
import csv
import json
import math
from pathlib import Path

D = Path(__file__).resolve().parent
data = json.loads((D/"observations.json").read_text())
with (D/"forecasts.csv").open() as stream:
    forecasts = list(csv.DictReader(stream))
tower = data["tower"]
ratio = tower["shift_attounits"] / tower["geodesy_attounits"]
ratio_sd = math.hypot(tower["shift_sd_attounits"], ratio*tower["geodesy_sd_attounits"]) / tower["geodesy_attounits"]
# For scoring use the published end result; the rounded input reconstruction is a cross-check.
k = tower["paper_k"]
sk = tower["paper_k_sd"]
al = data["elevated_aluminum"]
sr = data["millimetre_strontium"]
expect = [al["g_m_s2"]*al["height_change_m"]/al["c_m_s"]**2*1e17,-sr["paper_expected"]]
measured = [al["observed"],-sr["paper_observed"]]
sigma = [al["sd"],sr["sd"]]
sg = [0.0,sr["reference_sd_upper"]]
slope = [m/e for m,e in zip(measured,expect)]
sd = [math.hypot(u,y*v)/e for u,y,v,e in zip(sigma,slope,sg,expect)]
results = {}
for name in ("candidate_k_over_tower","rival_k_over_tower","zero_response_control"):
    f = [float(row[name]) for row in forecasts]
    r = [y-a*k for y,a in zip(slope,f)]
    v = [u*u+(a*sk)**2 for u,a in zip(sd,f)]
    cov = f[0]*f[1]*sk**2
    det = v[0]*v[1]-cov**2
    chi = (v[1]*r[0]**2+v[0]*r[1]**2-2*cov*r[0]*r[1])/det
    # Independently minimize in the instruments' native units with one shared tower coefficient.
    err = [math.hypot(s,y*s_geo) for s,y,s_geo in zip(sigma,slope,sg)]
    design = [q*g for q,g in zip(f,expect)]
    norm = 1/sk**2+sum((a/b)**2 for a,b in zip(design,err))
    fitted = (k/sk**2+sum(a*m/b**2 for a,m,b in zip(design,measured,err)))/norm
    profile = ((fitted-k)/sk)**2 + sum(((m-fitted*a)/b)**2 for a,m,b in zip(design,measured,err))
    assert abs(profile-chi)<1e-10
    sensitivity={}
    for rho in (-.9,-.5,0,.5,.9):
        c=cov+rho*sd[0]*sd[1]
        x=(v[1]*r[0]**2+v[0]*r[1]**2-2*c*r[0]*r[1])/(v[0]*v[1]-c*c)
        sensitivity[str(rho)]=math.exp(-x/2)
    results[name]=dict(factors=f,residual_measured_minus_forecast=r,normalized_residual=[x/math.sqrt(y) for x,y in zip(r,v)],
       covariance=[[v[0],cov],[cov,v[1]]],chi2=chi,profile_chi2=profile,df=2,p=math.exp(-chi/2),
       p_at_target_error_correlation=sensitivity,
       marginal_sd_bounds_if_tower_correlated=[[abs(u-a*sk),u+a*sk] for a,u in zip(f,sd)])
report = dict(k_tower=k,sd_tower=sk,tower_reconstructed=ratio,tower_sd_reconstructed=ratio_sd,
   holdout_order=[r["target"] for r in forecasts], native_gr_expectations=expect,oriented_measurements=measured,
   k_observed=slope,k_sd=sd,one_Al_standard_error_equivalent_m=al["height_change_m"]*sigma[0]/expect[0],results=results)
(D/"scores.json").write_text(json.dumps(report,indent=2)+"\n")
