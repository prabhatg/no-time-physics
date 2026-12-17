from pathlib import Path
# Exploratory, selects a different leading peak at 340, after the edge event at 334.
exec(Path('refine.py').read_text().split('with ThreadPoolExecutor(3)')[0])
exec('def late(j):'+Path('zoom.py').read_text().split('def launch(j):')[1].split('def zoom(job):')[0].replace(',280,',',340,'))
exec('def lateShape(job):'+ex.src.replace('    initial=', '    eigen(z,a,h,i)\n    initial=').replace('t=280.','t=340.'))
with ThreadPoolExecutor(2) as pool:
 keys=[(267,s,.02,1.) for s in (24,32)]
 cache=dict(zip(keys,pool.map(late,keys)))
 wider=False
 js=[(k,n,4,.1,0) for k,n in zip(keys,(48,64))]
 for out in pool.map(lateShape,enumerate(js)):calc(out)
