"""Apply the two preregistered joint predictive regions to issued records."""
import csv
import json
from pathlib import Path

import numpy as np
from scipy.stats import chi2

cfg = json.loads(Path('settings.json').read_text())
forecasts = json.loads(Path('forecasts.json').read_text())
cases = cfg['settings']
counts = {k:{} for k in cases}
with open('raw-counts.csv') as f:
    for r in csv.DictReader(f):
        c = counts[r['case']]
        c[r['outcome']] = c.get(r['outcome'],0) + int(r['issued_count'])
n = cfg['issues_per_setting']
obs = []
for case in cases:
    c = counts[case]
    assert sum(c.values()) == n
    obs.extend([(c['forward']-c['backward'])/n,(c['forward']+c['backward'])/n])
obs = np.array(obs)
threshold = float(chi2.ppf(cfg['joint_confidence'],len(obs)))
out = dict(measured=obs.tolist(), raw_categories=counts, joint_threshold=threshold, df=len(obs))
rows = []
for label in ('paired-record','fresh-record'):
    m = forecasts[label]
    means = np.array([m['means'][k][channel] for k,channel in forecasts['ordering']])
    delta = obs - means
    cov = np.asarray(m['covariance'])
    q = float(delta @ np.linalg.solve(cov, delta))
    se = np.sqrt(np.diag(cov))
    target_met = bool(np.max(se) <= cfg['max_standard_error'])
    out[label] = dict(joint_Q=q, precision_met=target_met, max_se=float(max(se)),
                      verdict='inconclusive' if not target_met else ('inside' if q<=threshold else 'outside'),
                      local_diagnostics={})
    for i,case in enumerate(cases):
        each = slice(2*i,2*i+2)
        d = delta[each]
        local_q = float(d @ np.linalg.solve(cov[each,each],d))
        out[label]['local_diagnostics'][case] = dict(Q=local_q, inside99=bool(local_q<=chi2.ppf(.99,2)))
        for j in [2*i,2*i+1]:
            rows.append([case,forecasts['ordering'][j][1],label,obs[j],means[j],se[j]])
with open('scores.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['case','channel','law','measured','forecast','predictive_se'])
    w.writerows(rows)
Path('score.json').write_text(json.dumps(out,indent=2)+'\n')
