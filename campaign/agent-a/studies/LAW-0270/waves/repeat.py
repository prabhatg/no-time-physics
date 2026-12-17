from run import *
import concurrent.futures,shutil
def repeat(tag):
    if tag.startswith('g_'):
        k=tag[2:]
        n,L,mul,s,end=cases[k]
        f=root/k
        dest=root/('emit_'+k)
        dest.mkdir(exist_ok=True)
        f=dest/k
        initial(n,L,s,.9,'both').tofile(f)
        subprocess.run(['./fields',str(n),str(L),str(mul),'640',str(f),str(mul//2),str(480*mul)],stdout=subprocess.DEVNULL,check=True)
        with open(k+'.born','w') as out:subprocess.run([sys.executable,'source.py',k,str(dest)],stdout=out,check=True)
        f.unlink()
    else:
        generate(tag)
        with open(tag+'.fit','w') as out:subprocess.run([sys.executable,'cascade.py',tag],stdout=out,check=True)
    print('completed',tag,flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=int(os.getenv('LAW_JOBS',3))) as pool:
    list(pool.map(repeat,['larger','fine','box','base','other','g_base','g_fine']))
