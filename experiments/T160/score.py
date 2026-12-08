from pathlib import Path
from collections import defaultdict
import math
from common import metric,read,table
def run():
 o=read('observations.csv');p=read('predictions.csv');scores=[];buckets=defaultdict(list);emp=Path('id.txt').read_text().strip()=='G225'
 for a in o:
  for b in p:
   if (a['case'],a['observable'])!=(b['case'],b['observable']):continue
   k=a['observable'];sig=math.hypot(float(a['sigma_device']),float(b['sigma_cal']));diff=float(b['forecast'])-float(a['value'])
   threshold=2*sig if emp else metric[k][1];error=abs(diff)/threshold
   row=dict(case=a['case'],world=a['world'],model=b['model'],observable=k,unit=metric[k][0],predicted=float(b['forecast']),observed=float(a['value']),signed_residual=diff,source_or_calibration_sigma=float(b['sigma_cal']),comparison_sigma=sig,tolerance=threshold,error_in_tolerances=error,passed=int(error<1))
   buckets[a['world'],b['model']].append(row);scores.append(row)
 table('scores.csv',scores);summary=[]
 for (world,model),ss in buckets.items():
  peak=max(ss,key=lambda a:a['error_in_tolerances'])
  summary.append(dict(world=world,model=model,passed=sum(r['passed'] for r in ss),total=len(ss),peak_fraction=peak['error_in_tolerances'],peak_case=peak['case'],peak_observable=peak['observable']))
 table('summary.csv',summary)
 h=110+len(summary)*38;fig=[f'<svg xmlns="http://www.w3.org/2000/svg" width="665" height="{h}"><title>Held comparisons</title><rect width="100%" height="100%" fill="#f7f7ee"/><g font-family="sans-serif" fill="#133137"><text x="16" y="32" font-size="20">{Path("id.txt").read_text().strip()} · Held comparisons within tolerance</text><text x="16" y="61" font-size="12">Observed world / forecast model</text>']
 for j,r in enumerate(summary):
  y=77+38*j;fig.append(f'<text x="16" y="{y+13}" font-size="13">{r["world"]} / {r["model"]}</text><rect x="221" y="{y}" width="324" height="18" fill="#dce3dc"/><rect x="221" y="{y}" width="{324*r["passed"]/r["total"]:.3f}" height="18" fill="#28796e"/><text x="564" y="{y+13}" font-size="13">{r["passed"]} / {r["total"]}</text>')
 Path('figure.svg').write_text(''.join(fig)+'</g></svg>\n')
if __name__=='__main__':run()
