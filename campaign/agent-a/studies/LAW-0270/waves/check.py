from pathlib import Path
import sys,math
def tables(d):return {f.name for f in Path(d).iterdir() if f.suffix in ('.num','.evo','.born','.fit','.dat')}
b=Path(sys.argv[1])
allfiles=tables('.')
assert len(allfiles)==23 and allfiles==tables(b)
same=0
for file in sorted(allfiles):
    p=Path(file)
    if p.read_bytes()==(b/file).read_bytes():
        same+=1
        continue
    for line,raw in zip(p.read_text().splitlines(),(b/file).read_text().splitlines(),strict=True):
        for x,y in zip(line.split(),raw.split(),strict=True):
            if x!=y:
                assert math.isclose(float(x),float(y),rel_tol=1e-6,abs_tol=1e-21),(file,x,y)
print('Field tables validated',len(allfiles),'byte-identical',same)
