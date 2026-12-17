from launch import *
import concurrent.futures
def one(job):
    def run(*args):
        subprocess.run([sys.executable,*args],check=True)
    if job=='match':run('match.py')
    elif job in cases:
        run('launch.py',job)
        run('probe.py',job)
        (Path(os.environ['TMPDIR'])/'wt269'/job).unlink()
    else:run('wave.py',*job.split())
    print('reproduced',job,flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=int(os.getenv('LAW_JOBS',3))) as ex:
    list(ex.map(one,['match','40 16 sync','40 16','32 24','fall','32 12','fine','base','seed']))
