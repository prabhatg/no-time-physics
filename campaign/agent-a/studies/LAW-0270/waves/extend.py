"""Post-design restart to test a possible crossing of the radial threshold."""
from run import *
# Preserve the primary trajectory and its executable verbatim. The printed
# 15-digit log(a) is restored. Measuring at restart also restores H.
src=Path('fields.cpp').read_text()
mark='g.io(f,false);'
assert src.count(mark)==1
last=np.loadtxt(root/'fine.raw')[-1]
assert last[0]==2400
Path('restart.cpp').write_text(src.replace(mark,mark+'g.loga='+str(float(last[-1]))+';'))
subprocess.run(['bash','-c',"sed 's/fields/restart/g' build.sh | bash -e"],check=True)
n,L,mul,s,end=cases['fine']
f=root/'late'
q=np.memmap(root/'fine',mode='r',dtype='float64').reshape(-1,4,n,n,n)
q[-1].tofile(f)
with open(root/'late.raw','w') as out:
    subprocess.run(['./restart',str(n),str(L),str(mul),str(end),str(f),str(40*mul),'0'],stdout=out,check=True)
assert np.allclose(np.loadtxt(root/'late.raw')[0,1:],last[1:],rtol=1e-12,atol=1e-14)
