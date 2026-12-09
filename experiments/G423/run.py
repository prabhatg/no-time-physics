import csv
import importlib
import json
import math
import numpy as np
import sys
from html import escape
from pathlib import Path
from impulse import calibration

def csv_out(fname,rows):
    fields=list(dict.fromkeys(k for row in rows for k in row))
    with open(fname,'w',newline='') as f:
        w=csv.DictWriter(f,fields,lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow({k:(f"{v:.12g}" if isinstance(v,float) else v) for k,v in row.items()})

def score(mode):
    # SciPy may sample the 1-norm for matrix-exponential scaling. This seed fixes
    # its numerical work estimate without introducing stochastic physical outcomes.
    np.random.seed(0)
    spec=json.loads(Path('input.json').read_text())
    model=importlib.import_module(spec['model'])
    port=spec['port']
    contrast_transfer=[]
    predrows=[]
    traces=[]
    rows=[]
    for c in spec['cases']:
        pred,alt,path=model.policies(c,port)
        pre=dict(case=c['name'],role=c['role'],forecast=pred,alternative=alt)
        secondary=spec['id'] in ('T348','T362')
        if secondary:
            _,h_eff=calibration()
            pre['projected_energy_E0']=path[-1]['work']
            pre['contrast_from_forecast_energy']=math.exp(-pre['projected_energy_E0']/(2*h_eff*c['omega']))
            pre['contrast_from_measured_energy_exponent_per_E0']=-1/(2*h_eff*c['omega'])
        predrows.append(pre)
        if mode=='forecast':
            continue
        coarse=model.evaluate(c,spec['cuts'][0])
        fine=model.evaluate(c,spec['cuts'][1])
        y,chk=fine[-1][port],coarse[-1][port]
        # Prospectively test the B124 cross-instrument law on new B134 materials.
        # The port for this secondary prediction is the independently read arm-tagged energy.
        if secondary:
            energy=fine[-1]['work']
            actual=math.hypot(fine[-1]['spin_x'],fine[-1]['spin_y'])
            energy_pred=math.exp(-energy/(2*h_eff*c['omega']))
            returned_one=.985**len(c['word'])
            bank_one=c['bank']>=len(c['word'])+1
            spin_detect=returned_one*bank_one*.94
            energy_detect=spin_detect*.5
            triple=energy_detect*spin_detect**2
            contrast_error=abs(actual-energy_pred)
            contrast_transfer.append(dict(case=c['name'],role=c['role'],kerr=c.get('kerr',0),
                preforecast_energy=pre['projected_energy_E0'],preforecast_contrast=pre['contrast_from_forecast_energy'],
                calibrated_action=h_eff,angular_frequency=c['omega'],spin_x_reads_per_launch=spin_detect,
                spin_y_reads_per_launch=spin_detect,energy_reads_per_launch=energy_detect,
                triple_detection_per_issued_triplet=triple,
                within_0_01_per_triplet=triple*int(contrast_error<=.01),
                evaluator_energy=energy,measured_energy=energy if bank_one else '',
                predicted_contrast=energy_pred if bank_one else '',measured_Ramsey_x=fine[-1]['spin_x'] if bank_one else '',
                measured_Ramsey_y=fine[-1]['spin_y'] if bank_one else '',observed_contrast=actual if bank_one else '',
                latent_contrast=actual,error=abs(actual-energy_pred),
                latent_transfer_pass=(contrast_error<=.01),funded=bank_one))
        returned=.985**len(c['word'])
        funded=c['bank']>=len(c['word'])+1
        select=.5 if port in ('position','recoil','work','central_E','memory_E') else 1.
        if port=='herald_y':
            select=fine[-1]['herald_p']
        detected=returned*funded*select*.94
        rejected_port=returned*funded*(1-select)
        lost_at_detector=returned*funded*select*.06
        issued_success=detected*int(abs(pred-y)<=.01)
        rows.append(dict(case=c['name'],role=c['role'],prediction=pred,alternative=alt,latent=y,
                         funded_conditional=y if detected else '',issued_signal=detected*y,
                         missed=1-returned,exhausted=returned*(1-funded),tag_or_detector_loss=returned*funded-detected,
                         selection_rejected=rejected_port,detector_lost_after_selection=lost_at_detector,
                         detected_per_launch=detected,within_target_given_detection=int(abs(pred-y)<=.01) if detected else "",
                         candidate_success_per_issued=issued_success,alternative_success_per_issued=detected*int(abs(alt-y)<=.01),error=abs(pred-y),rival_error=abs(alt-y),refinement=abs(y-chk)))
        for j,(pr,ev) in enumerate(zip(path,fine)):
            traces.append(dict(case=c['name'],step=j+1,drive=json.dumps(c['word'][j],separators=(',',':')),
                               **{'forecast_'+k:v for k,v in pr.items()},**{'evaluator_'+k:v for k,v in ev.items()}))
    if mode=='forecast':
        csv_out('forecast.csv',predrows)
        return
    csv_out('paths.csv',traces)
    csv_out('scores.csv',rows)
    held=[r for r in rows if r['role']=='held-out' and r['detected_per_launch']]
    wa=max(held,key=lambda r:r['rival_error'])
    err=max(r['error'] for r in held)
    ref=max(r['refinement'] for r in rows)
    low=min(r['latent'] for r in held)
    high=max(r['latent'] for r in held)
    text=(f"Funded held-out readings ranged from {low:.6g} to {high:.6g} {spec['unit']}. "
          f"Maximum candidate error {err:.3g}; {wa['case']} gave an alternative error of {wa['rival_error']:.6g} {spec['unit']}.")
    passed=err<=.01 and ref<=1e-8
    rej=wa['rival_error']>.03
    stat=dict(id=spec['id'],title=spec['title'],finding=text,level=spec['level'],primary_pass=bool(passed),alternative_rejected=bool(rej))
    Path('summary.json').write_text(json.dumps(stat,indent=2)+'\n')
    optional=''
    if spec['model']=='squeezed':
        linear=[r for r in held if r['case'] not in ('nonlinear-material','opposite-splitting')]
        nonlinear=[r for r in held if r['case'] in ('nonlinear-material','opposite-splitting')]
        err_linear=max(r['error'] for r in linear)
        witness=max(nonlinear,key=lambda r:r['error'])
        diff=(f"The linear controls had maximum error {err_linear:.3g}. The {witness['case']} "
              f"gave {witness['latent']:.7g} versus {witness['prediction']:.7g} under the harmonic law "
              f"(absolute error {witness['error']:.5g} {spec['unit']}).")
        optional="\n\n**Material transfer.** "+diff+" Its Kerr exposure changes phases of occupations n≥2 while preserving both vacuum and the one-quantum transition."
        stat['finding']+=' '+diff
        Path('summary.json').write_text(json.dumps(stat,indent=2)+'\n')
    if spec['id'] in ('T348','T362'):
        csv_out('cross_instrument.csv',contrast_transfer)
        linear=max(r['error'] for r in contrast_transfer if r['role']=='held-out' and r['funded'] and r['kerr']==0)
        if spec['id']=='T362':
            pool=[r for r in contrast_transfer if r['role']=='held-out' and r['funded'] and r['kerr']!=0]
        else:
            pool=[r for r in contrast_transfer if r['case']=='full-turn']
        witness=max(pool,key=lambda r:r['error'])
        msg=(f"The B124 energy-to-contrast law reached maximum error {linear:.3g} on funded harmonic hold-outs. "
             f"For {witness['case']}, measured energy predicted contrast {witness['predicted_contrast']:.7g}; two independently read spin components "
             f"gave {witness['observed_contrast']:.7g} (error {witness['error']:.6g}).")
        optional+=("\n\n**Secondary cross-instrument transfer.** "+msg+
            f" The measured energy is an allowed input, in addition to the action calibration and known trap frequency. A full matched triplet has "
            f"detection probability {witness['triple_detection_per_issued_triplet']:.6g} and 0.01-target success probability "
            f"{witness['within_0_01_per_triplet']:.6g} per three independently issued launches for this preparation. The criterion applies to "
            f"the underlying ensemble expectation. A single triplet supplies three samples only. [Prospective energy forecasts](forecast.csv) · [Joint readings](cross_instrument.csv)")
        stat['finding']+=' '+msg
        Path('summary.json').write_text(json.dumps(stat,indent=2)+'\n')
    if spec['id']=='T362':
        lab=json.loads(Path('laboratory_source.json').read_text())
        resid=lab['fitted_r']-lab['voltage_duration_r']
        joint=math.hypot(lab['sigma_fit'],lab['sigma_drive'])
        csv_out('laboratory.csv',[dict(fitted_r=lab['fitted_r'],drive_calibrated_r=lab['voltage_duration_r'],
               fit_minus_calibration=resid,sigma_fit=lab['sigma_fit'],sigma_drive=lab['sigma_drive'],
               standardized_if_uncorrelated=resid/joint)])
        optional+=(f"\n\n**Retrospective laboratory comparison.** Affolter et al. report a stroboscopic voltage-duration prediction of r=1.3±0.2 "
           f"and a separate spin-motion Ramsey fit r=1.25±0.2. Their difference is {resid:.3g}; assuming uncorrelated quoted uncertainties gives "
           f"{resid/joint:.3g} combined standard deviations. Correlation and systematic covariance are unreported. This compares two published estimates of r within their apparatus. The drive uses r=g t_s, with g calculated from electrode voltage and trap geometry. A separate fluorescence measurement averages 50 trials per phase setting on 86±10 ions; fit uncertainty includes scatter and thermal occupation. It does not measure the simulated κ or ℏ, and we have not refit or digitized their ion data. [Published data and calibration](https://doi.org/10.1103/PhysRevA.107.032425) · [Transcription](laboratory_source.json)")
    report=(f"# {spec['id']} · {spec['title']}\n\n{text}\n\n"
            f"The registered candidate {'passed' if passed else 'failed'} the per-history and refinement tests; the alternative "
            f"{'was rejected' if rej else 'remained within the discrimination margin'}. Maximum cutoff change {ref:.3g}. "
            f"In {wa['case']} the primary reading was {wa['latent']:.7g}; a read occurred with probability {wa['detected_per_launch']:.6g} per launch, "
            f"giving a signed contribution {wa['issued_signal']:.7g} per launch. Every missed return, exhausted recorder, arm or herald loss and missing detector is counted in scores.csv. These are exact ensemble means in simulated preparations.\n\n"
            f"{spec['meaning']} {spec['level']} {spec['supplied']}{optional}\n\n"
            "See [frozen forecasts](forecast.csv), [raw pulse and evaluator histories](paths.csv), [individual cases and funding](scores.csv) and [protocol](protocol.md).\n")
    Path('result.md').write_text(report)
    width=650;height=80+24*len(rows)
    vals=[r[f] for r in rows for f in ('prediction','alternative','latent')]
    mn,mx=min(vals),max(vals)
    def xp(v):return 195+395*(v-mn)/(mx-mn or 1)
    pic=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}"><rect width="100%" height="100%" fill="white"/>',
        f'<text x="8" y="18">{escape(spec["id"]+" · "+spec["unit"])}</text><text x="8" y="38" font-size="12">Blue ring: prediction. Dark dot: evaluator. Red cross: competitor.</text>']
    for j,r in enumerate(rows):
        y=55+24*j
        x=xp(r['alternative'])
        pic.extend([f'<text x="8" y="{y+4}" font-size="12">{escape(r["case"])}</text><path d="M195 {y}h395" stroke="#ccc"/>',
            f'<circle cx="{xp(r["prediction"]):.2f}" cy="{y}" r="4" fill="none" stroke="#246887"/><circle cx="{xp(r["latent"]):.2f}" cy="{y}" r="1.8"/>',
            f'<path d="M{x-3:.2f} {y-3}l6 6m-6 0l6 -6" stroke="#b33" fill="none"/>'])
    pic.append(f'<text x="195" y="{height-8}">{mn:.3g}</text><text x="575" y="{height-8}">{mx:.3g}</text></svg>')
    Path('figure.svg').write_text('\n'.join(pic)+'\n')
if __name__=='__main__':
    assert sys.argv[1] in ('forecast','score')
    score(sys.argv[1])
