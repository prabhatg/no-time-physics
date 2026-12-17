from pathlib import Path
import sys,os,subprocess as sp
sys.path.insert(0,'../response')
from projection import initial,np,measure
from concurrent.futures import ThreadPoolExecutor
def run(tag):
    n=56
    L=36 if tag=='wide' else 32
    x=initial(n,L,269 if tag=='second' else 268,.9,'both')
    with sp.Popen(['./drift','56','8','0','4800',str(L)],stdin=sp.PIPE,stdout=sp.PIPE) as proc:
        proc.stdin.write(x.tobytes());proc.stdin.close()
        for t in range(31):
            y=np.frombuffer(proc.stdout.read(x.nbytes),dtype='float64').reshape(x.shape)
        assert proc.wait()==0
    E,frac,uv,*_=measure(y,n,L,0)[0]
    y.tofile(tag+'.init')
    with open(tag+'.kick','w') as out:
        print('# E UV L',E,uv,L,file=out)
        sp.run(['./tangent','56',str(L),'16','1','64',tag+'.init','-','0','0'],stdout=out,check=True)
    Path(tag+'.init').unlink()
with ThreadPoolExecutor(max_workers=3) as pool:list(pool.map(run,['finer','second','wide']))
