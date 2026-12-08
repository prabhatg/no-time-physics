import csv,sys
from pathlib import Path
from common import write_rows
with Path(__file__).with_name('observations.csv').open() as stream:obs=list(csv.DictReader(stream))
sets={}
for row in obs:
    if float(row['v'])==0:continue
    sets.setdefault((row['v'],row['J'],row.get('mode','finite')),[]).append(row)
out=[]
for (speed,J,mode),rs in sets.items():
    rs.sort(key=lambda x:int(x['f']))
    assert [int(r['f']) for r in rs]==[1,2,4,8]
    flags={}
    row=dict(v=speed,J=J,mode=mode)
    for name in ['reunion_error','error_A','error_B']:
        a=[float(x[name]) for x in rs]
        ok=all(float(x['conditional_valid']) for x in rs) and a[-1]<.01 and all(l>r for l,r in zip(a,a[1:]))
        for f,x in zip([1,2,4,8],a):row[name+'_f'+str(f)]=x
        row[name+'_pass']=int(ok);flags[name]=ok
    row.update(all_three_pass=int(all(flags.values())),return_yield=rs[-1]['return_yield'],miss=rs[-1]['miss'],external_work=rs[-1]['external_work'])
    out.append(row)
write_rows(sys.argv[1],out)
