from seed import *
def evolve(tag,n,L,mul,seed,kind,end,start,spacing):
    root=Path(os.environ['TMPDIR'])/'wt269'
    root.mkdir(exist_ok=True)
    f=root/tag
    initial(n,L,seed,.9,kind).tofile(f)
    with open(root/(tag+'.raw'),'w') as dest:
        subprocess.run(['./fields',*map(str,(n,L,mul,end,f,int(spacing*mul),mul*start))],stdout=dest,check=True)
import os
cases={'base':(32,32,12,268,'both',640,480,.5),'fine':(48,32,16,268,'both',640,480,.5),
       'seed':(32,32,12,269,'both',640,480,.5),'fall':(32,40,12,268,'fall3',2240,2080,.5)}
if __name__=='__main__':
    for tag in sys.argv[1:]:evolve(tag,*cases[tag])
