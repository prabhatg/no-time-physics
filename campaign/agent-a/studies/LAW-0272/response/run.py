from seed import *
import os
root=Path(os.getenv('TMPDIR','/tmp'))/'cascade270'
root.mkdir(exist_ok=True)
cases=dict(base=(32,32,12,268,4800),fine=(48,32,16,268,2400),box=(48,48,12,268,2400),other=(32,32,12,269,2400),larger=(56,40,16,268,1600))
def generate(k):
    n,L,mul,s,end=cases[k]
    fn=root/k
    initial(n,L,s,.9,'both').tofile(fn)
    with open(root/(k+'.raw'),'w') as out:subprocess.run(['./fields',str(n),str(L),str(mul),str(end),str(fn),str(40*mul),str(480*mul)],stdout=out,check=True)
if __name__=='__main__':
    for k in sys.argv[1:]:generate(k)
