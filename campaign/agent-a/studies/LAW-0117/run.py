from physics import simulate
from concurrent.futures import ProcessPoolExecutor
import csv
from pathlib import Path
def cases():
    out=[]
    for s in (1,-1):
        for e in (0.,.2,-.2):
            for b in (1,-1):
                out.append((f'V{int(e*10):+d}{b:+d}{s:+d}',dict(load=e,targets=(int(b>0),int(b<0)),first=s)))
        for j,f in enumerate([(.65,.85),(.55,.95)]):
            for side in (1,-1):
                out.append((f'H{j}{side:+d}{s:+d}',dict(targets=(1,1),poles=f[::side],active=True,first=s)))
        out.append((f'R{s:+d}',dict(targets=(0,0),first=s)))
    return dict(out)
def jobs():
    c=cases()
    for name,kw in c.items():
        for n in (4,8,16):
            yield name,n,16*n,kw
    for side in ('+1','-1'):
        kw=c['H0'+side+'+1']
        yield 'fixed'+side,8,256,kw
        yield 'reverse'+side,16,256,dict(kw,reverse=True)
        yield 'gauge'+side,16,256,dict(kw,gauge=2.)
        yield 'free'+side,16,256,dict(kw,feedback=False)
    yield 'zero',4,64,dict(targets=(0,0),light=False)
def worker(args):
    name,n,N,kw=args
    a,r,s,t=simulate(n=n,N=N,**kw)
    return [name,n,N],a,r,s,t
if __name__=='__main__':
    files=[]
    def writer(name):
        fp=open(name+'.csv','w')
        files.append(fp)
        return csv.writer(fp,lineterminator='\n').writerow
    w,v,y,u=map(writer,['balance','events','sky','trace'])
    with ProcessPoolExecutor(5) as pool:
        for i,(key,a,r,s,t) in enumerate(pool.map(worker,jobs())):
            if not i:
                w(['case','n','N',*a])
                v('case n N side number launchA launchB receiveA receiveB energy interior evaluatorTime'.split())
                y('case n N mu energy'.split())
                u('case n N t hub right left inside gauge mechanical battery fieldEnergy fieldMomentum bodyMomentum'.split())
            w([*key,*a.values()])
            for row in r:v([*key,*row])
            for row in s:y([*key,*row])
            if key[1]==16 and key[0] in ['H0+1+1','H0-1+1','V+0+1+1']:
                for row in t:u([*key,*row])
            for fp in files:fp.flush()
    for fp in files:fp.close()
