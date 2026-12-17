from pathlib import Path
# Exploratory resolution and failure audit. Retain the original six-case denominator.
exec(Path('spread.py').read_text().split('with ThreadPoolExecutor')[0].replace("print('unresolved',key,n)", "print('unresolved',key,n,'prior',len(cuts),'time',h,'index',*anchor)"))
with ThreadPoolExecutor(3) as pool:
 keys=[(s,24,.02,1.) for s in (267,264,266)]
 cache=dict(zip(keys,pool.map(launch,keys)))
 wider=False
 js=[(keys[0],48,4,.1,0),(keys[0],64,4,.1,0)]+[(k,64,4,.05,0) for k in keys[1:]]
 for out in pool.map(shape,enumerate(js)):calc(out)
