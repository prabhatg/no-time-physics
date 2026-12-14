from collections import Counter
import re,sys
from pathlib import Path
txt=Path('ideals.log').read_text()
assert txt.endswith('done\n') and '?' not in txt and 'ERROR' not in txt
labels=re.findall(r'chart (\d+-\d+)',txt)
print('chart,dimension,L,Q,Qc,geometry_quadratic,contained_in')
stats=Counter()
for block in txt.split('INDEX\n')[1:]:
    vs=block.splitlines()
    idx=int(vs[0]); dim=int(vs[1])+10
    contained=[labels[int(t)-1] for t in re.findall('inside\n(\\d+)\n',block)]
    zeros={int(t) for t in re.findall('^a(\\d+)$',block,re.M)}
    L=2+int(not {13,17}&zeros)+int(not {19,22}&zeros)+int(not {24,25}<=zeros)
    C=int(not {23,24}<=zeros)+int(not {16,25}<=zeros)
    if not contained:stats[dim,L,C]+=1
    print(labels[idx-1],dim,L,C,C,('zero' if 'Fzero' in block else 'nonzero'),' '.join(contained),sep=',')
print('maximal closures',stats,file=sys.stderr)
