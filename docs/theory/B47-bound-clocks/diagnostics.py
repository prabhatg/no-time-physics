"""Post-score diagnostic, interchanging the forecast and oracle inputs."""
import sys
from collections import defaultdict
from common import read, save, integrate
from forecast import predictor
from observe import apparatus
root_weights,held_weights=sys.argv[1:]
def key(r):return r['route'],int(r['receipt']),r['world'],r['reading']
obs={key(r):r for r in read('observations.csv')}
def value(r):return complex(float(r['re']),float(r['im']))
summary=[]
for case,weights,engine in [('short_both',root_weights,predictor()),('true_angles',root_weights,apparatus()),('true_weights',held_weights,predictor()),('true_both',held_weights,apparatus())]:
    out=integrate(weights,engine)
    for r in out:
        if r['receipt']==0 or r['reading'] not in ('single','bound'):continue
        other=obs[key(r)]
        if float(other['mass'])<1e-6:continue
        summary.append(dict(inputs=case,route=r['route'],receipt=r['receipt'],world=r['world'],reading=r['reading'],error=abs(value(other)-value(r))))
save('input-sensitivity.csv',summary)
