"""Compare two normalized power-law forecasts with one published arrival index."""
from pathlib import Path
import csv, json, sys

def write(name, value):
    Path(name).write_text(json.dumps(value, indent=2, allow_nan=False) + '\n')

def ratio(times):
    a, b, c = times
    return None if b == c else (a-b)/(b-c)

inputs=json.loads(Path('inputs.json').read_text())
freq=inputs['frequencies_GHz']
if sys.argv[1]=='freeze':
    rows=[]
    for name, power in [('plasma group delay',-2), ('pure geometric path delay',-4)]:
        times=[nu**power for nu in freq]
        middle=(times[1]-times[2])/(times[0]-times[2])
        rows.append(dict(model=name,index=power,three_frequency_ratio=ratio(times),heldout_normalized_middle=middle))
    write('forecast.json',rows)
    sys.exit()
assert sys.argv[1]=='score'
forecasts=json.loads(Path('forecast.json').read_text())
checks=[]
for model in forecasts:
    power=model['index']
    for epoch in inputs['epoch_offsets']:
        for amplitude in inputs['amplitudes']:
            times=[epoch+amplitude*nu**power for nu in freq]
            R=ratio(times)
            assert abs(R-model['three_frequency_ratio'])<1e-10
            assert abs(R*ratio(times[::-1])-1)<1e-10
            checks.append(dict(model=model['model'],epoch=epoch,amplitude=amplitude,model_channel_times=times,
                               normalized_interval_ratio=R,reversed_interval_ratio=ratio(times[::-1])))
assert ratio([9.,9.,9.]) is None
y=inputs['reported_index']
h=inputs['reported_half_width']
tol=inputs['threshold_multiplier']*h
records=[]
for f in forecasts:
    resid=y-f['index']
    records.append(dict(model=f['model'],predicted=f['index'],observed=y,reported_uncertainty=h,
                        observed_minus_predicted=resid,limit=tol,within_limit=abs(resid)<=tol))
with open('scores.csv','w',newline='') as out:
    w=csv.DictWriter(out,fieldnames=list(records[0])); w.writeheader(); w.writerows(records)
write('instrument.json',dict(primary_record=inputs['comparison'],source=inputs['publication'],number_of_fitted_observations=1,
  receiver_time_resolution_included=True,measurement=y,quoted_width=h,same_datum_residual_correlation=1,
  error_note='Both residuals have exactly the same observational error. The resolution-aware reported width is not a calibrated Gaussian variance.',
  calibration_controls=checks,achromatic_sweep=None))
finding=f"One published time–frequency sweep index was {y:.2f} ± {h:.2f}. Observed minus predicted was {records[0]['observed_minus_predicted']:+.2f} for group delay and {records[1]['observed_minus_predicted']:+.2f} for pure geometric delay; the registered absolute bound was {tol:.2f}."
assumptions='A supplied radio frequency reference, receiver clock and timing resolution, single power-law sweep and common emission epoch; candidate assumes the dilute-plasma limit. The pure path-delay rival assumes deflection ∝ν⁻². No density, distance or underlying clock scale is inferred.'
write('summary.json',dict(id='T564',title='A radio burst tests a dispersive arrival clock against pure geometric delay',kind='published measurement',finding=finding,assumptions=assumptions,issued=1,misses=0,heldouts=1,candidate_passes=1 if records[0]['within_limit'] else 0,rival_passes=1 if records[1]['within_limit'] else 0))
Path('result.md').write_text('# T564 · Timing across frequency in FRB 121102\n\n'+finding+'\n\nBoth laws exactly fit the two calibration anchors. At the illustrative intermediate channel of 1.375 GHz the normalized delays were '+', '.join(format(f['heldout_normalized_middle'],'.6f') for f in forecasts)+', respectively. These values belong to the model controls. One previously published fit is the empirical evidence. Both residuals share that fit. Its finite time resolution contributes to the quoted uncertainty.\n\n'+assumptions+' A mix of geometric and group delay, an intrinsic chromatic lag, or selection by a cold-plasma search template needs a separate waveform analysis.\n\n[Primary observation, Spitler et al., Table 1 and Section 3](https://doi.org/10.1088/0004-637X/790/2/101).\n')
pos=lambda v:120+300*(v+4.25)
x=pos(y); x1,x2=pos(y-h),pos(y+h)
ticks=''.join(f'<path d="M{pos(v)} 150v6" stroke="black"/><text x="{pos(v)}" y="178" text-anchor="middle">{v}</text>' for v in [-4,-3.5,-3,-2.5,-2])
Path('figure.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="220"><rect width="900" height="220" fill="white"/><g font-family="sans-serif" fill="#183041"><text x="24" y="30" font-size="19">T564 · Frequency exponent of the arrival-time sweep</text><text x="24" y="55">Black point and line show the published estimate and quoted uncertainty.</text><path d="M{pos(-4)} 115v35 M{pos(-2)} 115v35" stroke="#537da4"/><text x="{pos(-4)}" y="108" text-anchor="middle">Pure path delay</text><text x="{pos(-2)}" y="108" text-anchor="middle">Group delay</text><path d="M{x1} 80H{x2}" stroke="black" stroke-width="4"/><circle cx="{x}" cy="80" r="5"/><path d="M120 150H850" stroke="black"/>{ticks}<text x="340" y="207">Index β in t(ν) = t₀ + Aνᵝ</text></g></svg>\n')
