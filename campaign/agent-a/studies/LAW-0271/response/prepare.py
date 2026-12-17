from run import *
from concurrent.futures import ThreadPoolExecutor
def starts(key):
    n,L,mul,s,end=cases[key]
    cases[key]=(n,L,mul,s,2400 if key=='fine' else 640)
    generate(key)
    if key=='fine':subprocess.run([sys.executable,'extend.py'],check=True)
    print('prepared',key,flush=True)
with ThreadPoolExecutor(max_workers=int(os.getenv('LAW_JOBS',4))) as pool:
    list(pool.map(starts,['fine','base','other','larger']))
