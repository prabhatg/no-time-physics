import json
from pathlib import Path
here=Path(__file__).resolve().parent
def forecasts(c):
    f=c['pilot']
    a=c['bench_A']
    # Forward sky defines one fitted number. Two incompatible models fit it exactly.
    return dict(case=c['name'],monopole=[f,0.],local_drive=[-f,-f],
                combined_antipode=None if a is None else f+2*a)
cases=json.loads((here/'inputs.json').read_text())['cases']
(here/'forecast.json').write_text(json.dumps([forecasts(c) for c in cases],indent=2)+'\n')
