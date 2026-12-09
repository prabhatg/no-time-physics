"""Closed-form conditional predictions from source geometry and midpoint-only pilot."""
import json
from pathlib import Path
def models(d):
    b,k,D,l=d['deflection'],d['sheet'],d['delay_constant'],d['lambda']
    for case in d['cases']:
        w,m=case['w'],case['mid']
        def read(b,k,D):
            return [2*D*b*m,2*w*b/(1-w*k)]
        yield dict(case=case['case'],candidate=read(b,k,D),rival=read(l*b,l*k+1-l,D/l))
if __name__=='__main__':
    d=json.loads(Path('inputs.json').read_text())
    Path('forecasts.json').write_text(json.dumps(list(models(d)),indent=2)+'\n')
