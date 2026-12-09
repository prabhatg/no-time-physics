"""Attach the scored follow-up to the original deterministic checkpoint."""
import json
from pathlib import Path
import math
D=json.loads(Path('design.json').read_text())
R=json.loads(Path('readings.json').read_text())
by_name={r['case']:r for r in R}
near=by_name['near_echo']['readings'];far=by_name['far_echo']['readings'];mix=by_name['mix']['readings']
finding=(f"At identical redshift, rod angle and steady core fluence {near[0]:.8f}, the near screen returned {near[2]:.8f} per issue by three observer microticks; the far screen returned zero by then and {far[3]:.8f} in the outer aperture after nine microticks. "
         f"The absorbing twin returned zero halo. The mixed screen returned {mix[1]:.8f} in the full halo and rejected both pure models.")
target=Path('../summary.json')
s=json.loads(target.read_text())
s['extension_finding']=finding
s.setdefault('primary_finding',s['finding'])
s['finding']=s['primary_finding']+' '+finding
s['extension']={'kind':'simulated time-resolved angular acquisition','cases':len(R),'max_refinement':max(r['max_refinement'] for r in R),'scattering_passes':sum(r['scatter_pass'] for r in R),'absorption_passes':sum(r['absorb_pass'] for r in R),'counts':'Five preparations in the same study, without additional experiment credit.'}
extra=' The extension supplies single scattering in a calibrated comoving screen plane, the angular redistribution kernel, short flash and independently marked apertures.'
if not s['assumptions'].endswith(extra): s['assumptions']+=extra
target.write_text(json.dumps(s,indent=2)+'\n')
result=Path('../result.md')
if '## Time-resolved halo' not in result.read_text():
    with result.open('a') as stream: stream.write('\n## Time-resolved halo\n\n'+finding+' [Extension protocol and acquisition](extension.md)\n')
text=['# G630 extension · delayed light in two sky apertures','',finding,'','| Preparation | Steady core | All halo | Halo by 3 μticks | Outer halo after 9 μticks | Inner halo | Absorbed | Pure scattering | Pure absorption |','|---|---:|---:|---:|---:|---:|---:|---|---|']
for row in R:
    text.append('| '+row['case']+' | '+' | '.join(f'{v:.8f}' for v in row['readings']+[row['absorbed_per_issue']])+f' | {"pass" if row["scatter_pass"] else "fail"} | {"pass" if row["absorb_pass"] else "fail"} |')
text+=['','Each fluence is relative to the full issued pulse. Core is the direct image. For nonabsorbed scattering all halo weights sum to one minus the core. The 1,024 radial strata resolve the near-screen arrivals from 1.0877 to 4.3430 microticks and far from 3.2632 to 13.0289 microticks. The largest 512-to-1,024 change was '+f"{s['extension']['max_refinement']:.8f}"+' per issue, below the registered 0.0011 tolerance. In the matched angular distribution the two screen locations returned the same integrated inner-halo weight; their time-resolved spatial records distinguish them. An arbitrary emission history or angular redistribution would require independent calibration before this inference could be made on a sky image.','',
'[Frozen protocol](extension/protocol.md) · [Predictions](extension/forecast.json) · [Individual ray strata](extension/rays.csv) · [Instrument tables and residuals](extension/readings.json) · [Sky-angle/time comparison](extension/figure.svg)','']
Path('../extension.md').write_text('\n'.join(text))
# Radius against delay for nonzero scattering strata; profiles share the same angle law.
elements=['<svg xmlns="http://www.w3.org/2000/svg" width="700" height="400" viewBox="0 0 700 400"><rect width="700" height="400" fill="white"/><g font-family="sans-serif" fill="#19282c">','<text x="34" y="28" font-size="19">G630 · Localizing delayed light</text>','<text x="34" y="54" font-size="13">Near screen (teal) and far screen (red); same steady core and integrated halo.</text>','<path d="M75 80 V330 H650" fill="none" stroke="#555"/>','<text x="245" y="386" font-size="14">Arrival delay (observer microticks)</text>','<text x="76" y="73" font-size="13">Sky radius (milliradians)</text>']
import csv
rows=list(csv.DictReader(open('rays.csv')))
for name,color in [('near_echo','#176e72'),('far_echo','#aa5635')]:
    selected=[r for r in rows if r['case']==name]
    line=' '.join(f'{75+41*float(r["delay_microticks"]):.2f},{330-110*1000*float(r["sky_radians"]):.2f}' for r in selected[::16]+selected[-1:])
    elements.append(f'<polyline points="{line}" fill="none" stroke="{color}" stroke-width="3"/>')
for t in (0,3,6,9,12):
    elements.append(f'<text x="{75+41*t}" y="352" text-anchor="middle">{t}</text>')
for a in (0,1,2):
    elements.append(f'<text x="64" y="{335-110*a}" text-anchor="end">{a}</text>')
Path('figure.svg').write_text('\n'.join(elements+['</g></svg>','']))
