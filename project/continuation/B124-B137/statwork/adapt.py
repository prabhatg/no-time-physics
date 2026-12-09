"""Select a held-out physical perturbation from already-public scoring only."""
import csv
import io
import subprocess
from pathlib import Path

def intervention(root,batch,rev):
    study={120:'G386',125:'T337',130:'G412',135:'T362'}[batch]
    table=subprocess.check_output(['git','-C',str(root.parent/'repo'),'show',f'{rev}:experiments/{study}/scores.csv'],text=True)
    rows=list(csv.DictReader(io.StringIO(table)))
    fields=rows[0].keys()
    key=next(k for k in ('alternative_error','rival_error','competitor_error','alternative_abs_error') if k in fields)
    values=[abs(float(x[key])) for x in rows if x[key] and x.get('role','held-out')=='held-out']
    gap=max(values)
    crossed=gap>.03
    changes={
        120:('double the alternating field amplitude in drive-B' if crossed else 'double the heat-bath inverse temperature in drive-B'),
        125:('select the high-information feedback channel with error 0.06 on drive-B' if crossed else 'select the weak-information feedback channel with error 0.40 on drive-B'),
        130:('limit drive-B to one instrument token and examine strong selection of reverse paths' if crossed else 'give drive-B seven tokens to isolate geometric closure from finite recording'),
        135:('move the middle contact to bond 2 in the new material and assay edge-flanked exchange' if crossed else 'move the middle contact to bond 1 in the new material and assay two-sided flanking')
    }
    return crossed,f'The published {study} held-out alternate-law error peaked at {gap:.8g} in its own readout units. The branch threshold is 0.03 {study} readout units. With that observed outcome we {changes[batch]}. This selects a new stress regime; it does not transfer a number with mismatched units to the chain.'

def apply(cases,batch,crossed):
    if batch==120:
        if crossed:cases[2]['fields']=[2*f for f in cases[2]['fields']]
        else:cases[2]['beta']*=2
    elif batch==125:
        cases[2]['error']=.06 if crossed else .40
    elif batch==130:
        cases[2]['budget']=1 if crossed else 7
    elif batch==135:
        cases[3]['bonds'][len(cases[3]['bonds'])//2]=2 if crossed else 1
    return cases
