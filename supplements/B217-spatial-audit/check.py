"""Independent exact rational and encoder audit. No imports from experiment code."""
import csv
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path

root=Path(__file__).resolve().parent
def load(name):
    return json.loads((root/'inputs'/name).read_text(),parse_float=str)
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
def vec(seq):
    return [F(t) for t in seq]
def report_fraction(x):
    return {'fraction':str(x),'decimal':float(x)}
rows=load('design.json')['cases']
names=['indistinguishable colors','matched second stack']
specimens=[next(row for row in rows if row['name']==name) for name in names]
rec={row['case']:row['meter']['stage_encoder_count'] for row in load('acquisition.json')}
red=vec(specimens[0]['reader']['bench'][:2]);blue=vec(specimens[0]['reader']['bench'][2:])
assert specimens[0]['reader']['bench']==specimens[1]['reader']['bench']
A=[red,blue]
L=[vec(row['apparatus']['lengths']) for row in specimens]
rep=[[dot(a,l) for a in A] for l in L]
assert rep[0]==rep[1]==[F('2.35'),F('2.82')]
raw=[vec(row['reader']['travel_half']) for row in specimens]
# The serialized blue value differs at binary arithmetic/decimal export resolution.
assert max(abs(rep[i][j]-raw[i][j]) for i in range(2) for j in range(2))<F('1e-14')
dL=[b-a for a,b in zip(*L)]
assert all(dot(a,dL)==0 for a in A)
assert sum(dL)==F('.1')
zero=137; pitch=F('3.10')/(10137-zero)
assert pitch==F('.00031')
marks=[(rec[n]-zero)*pitch for n in names]
true_spans=[sum(v) for v in L]
assert all(abs(a-b)<=pitch/2 for a,b in zip(marks,true_spans))
archived=list(csv.DictReader((root/'inputs'/'scores.csv').open()))
for case,reading in zip(names,marks):
    assert F(next(r['observed'] for r in archived if r['case']==case))==reading
# The two independent stacks' quantization errors may have opposite signs.
g=marks[1]-marks[0]
later=vec(['1.45','1.30']);third=[dot(later,v) for v in L]
audit=dict(source_files={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((root/'inputs').iterdir())},
         half_echoes=[str(v) for v in rep[0]],serialized_half_echoes=[[str(x) for x in r['reader']['travel_half']] for r in specimens],
         serialized_blue_gap=str(raw[0][1]-raw[1][1]),red_indices=[str(x) for x in red],blue_indices=[str(x) for x in blue],
         blue_over_red=str(blue[0]/red[0]),determinant=str(red[0]*blue[1]-red[1]*blue[0]),
         geometry_difference=[str(x) for x in dL],coeff_sum_difference=str(sum(dL)), encoder_counts=[rec[n] for n in names],
         pitch=report_fraction(pitch),stage_lengths=[report_fraction(x) for x in marks],true_lengths=[report_fraction(x) for x in true_spans],
         stage_gap=report_fraction(g),encoder_half_gap=report_fraction(g/2),latent_half_gap=report_fraction(sum(dL)/2),
         conservative_half_gap_from_quantized_ends=report_fraction((g-pitch)/2),prospective_third_indices=[str(x) for x in later],prospective_half_echoes=[report_fraction(x) for x in third])
(root/'result.json').write_text(json.dumps(audit,indent=2)+'\n')
print('Exact echoes 2.35 and 2.82; encoder gap',float(g),'pitch',float(pitch),'physical lower bound from bins',float((g-pitch)/2))
