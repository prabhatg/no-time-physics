import json
import math
import csv
from pathlib import Path
from predict import write
read=lambda f:json.loads(Path(f).read_text())
i=read('inputs.json'); o=read('measurement.json')['advance_s']; sigma=i['sigma_observed_s']; P=i['P_day']*86400
rows=[]
def classify(error,small,large):
    if abs(error)>1.96*large:return 'fails throughout'
    if abs(error)<=1.96*small:return 'compatible throughout'
    return 'covariance-dependent'
for f in read('forecasts.json'):
    err=f['candidate_s']-o
    rows.append(dict(**f,measured_s=o,candidate_error_s=err,
        candidate_status=classify(err,f['residual_se_min_s'],f['residual_se_max_s']),
        rival_status=classify(-o,sigma,sigma),eccentricity_projection=(o-f['candidate_s'])*math.pi/(2*P)))
p=next(r for r in rows if r['radius_factor']==i['primary_radius_factor'])
write('readings.json',dict(measurements=1,shape_variants=4,rows=rows,
    no_flight_mimic_ecosomega=o*math.pi/(2*P),no_flight_mimic_sigma_upper=math.pi/(2*P)*(sigma+o*i['sigma_P_day']/i['P_day']),
    checks_s=dict(equal_mass=2*(1-1)/i['c_km_s'],swap_sum=(2*(4-1)+2*(1-4))/i['c_km_s'])))
with open('scores.csv','w',newline='') as stream:
    cols=['radius_factor','candidate_s','rival_s','measured_s','candidate_error_s','residual_se_min_s','residual_se_max_s','candidate_status','rival_status','eccentricity_projection']
    writer=csv.DictWriter(stream,cols,extrasaction='ignore');writer.writeheader();writer.writerows(rows)
finding=(f"The secondary eclipse arrived {o:.1f} ± {sigma:.1f} s early. The circular finite-propagation forecast was {p['candidate_s']:.4f} s at radius factor 1.02; zero advance was {o/sigma:.1f} observed standard errors away. An eccentricity projection of {o*math.pi/(2*P):.5g} can mimic the full advance if differential light travel is omitted.")
assume="Barycentric clock, Doppler velocity, white-dwarf radius model, orbital kinematics and externally supplied c. The fit shares photometry for timing and shape; calibration sensitivities are correlated."
write('summary.json',dict(id='G627',kind='published measurement',title='Spectroscopic orbital velocities and the advance of a secondary eclipse',finding=finding,assumptions=assume,candidate_misses=0 if p['candidate_status']=='compatible throughout' else 1,rival_misses=1 if p['rival_status']=='fails throughout' else 0))
lines=['# G627 · Arrival time of secondary eclipse in NLTT 11748','',finding,'',f"The candidate minus measured residual is {p['candidate_error_s']:+.4f} s. Its linearized standard uncertainty lies between {p['residual_se_min_s']:.4f} and {p['residual_se_max_s']:.4f} s for any joint correlation matrix compatible with the tabulated marginal errors. The forecast is {p['candidate_status']} the registered 95% test. The separately reported simple-ephemeris fit on overlapping data, 4.1 ± 0.5 s, is excluded from the score.",'','| Secondary radius factor | Predicted advance, s | Inferred e cos(ω) |','|---:|---:|---:|']
lines.extend(f"| {r['radius_factor']:.2f} | {r['candidate_s']:.5f} | {r['eccentricity_projection']:.5g} |" for r in rows)
lines+=['',assume,'','The registered null rival assumes a circular orbit. Without an independent eccentricity constraint the one observed offset cannot determine light propagation speed. The velocity calibration itself already uses c. The projected orbit compares a geometric prediction to an optical event timestamp; no independent spatial standard was obtained here.','','[Protocol](protocol.md) · [Measurements](measurement.json) · [Full covariance bounds and sensitivities](readings.json) · [Primary paper, equations 4–5 and Table 2](https://arxiv.org/pdf/1311.6831).']
Path('result.md').write_text('\n'.join(lines)+'\n')
scale=lambda x:75+75*x
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 235"><title>NLTT 11748 secondary eclipse advance in seconds</title><rect width="560" height="235" fill="white"/><g font-family="sans-serif" fill="#253747" font-size="13"><text x="16" y="24">Secondary eclipse advance (s)</text>']
for y,l,x,color in [(64,'Eclipse fit',o,'#07618c'),(105,'Finite light speed',p['candidate_s'],'#20804c'),(148,'Circular zero-delay rival',0,'#b15919')]:
    svg.append(f'<text x="16" y="{y-8}">{l}</text><circle cx="{scale(x):.3f}" cy="{y}" r="4" fill="{color}"/>')
    if y==64:svg.append(f'<path d="M{scale(o-sigma):.3f} {y} H{scale(o+sigma):.3f}" stroke="{color}" stroke-width="3"/>')
for x in range(7):svg.append(f'<text x="{scale(x)-4}" y="197">{x}</text>')
svg.append('<path d="M75 178H525" stroke="#263746"/><text x="16" y="222">Timing error bar shows one standard error.</text></g></svg>')
Path('figure.svg').write_text(''.join(svg)+'\n')
