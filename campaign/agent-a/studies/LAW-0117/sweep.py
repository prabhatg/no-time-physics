from run import worker, ProcessPoolExecutor
from readers import encode,digest,table
from itertools import permutations
def survey():
    for i,j in permutations((55,65,75,85,95),2):
        for s in (1,-1):
            for n in (8,16):
                yield f'P{i}{j}{s:+d}',n,16*n,dict(targets=(1,1),poles=(i/100,j/100),active=True,first=s,extra=True)
if __name__=='__main__':
    stats=[];rs=[]
    with ProcessPoolExecutor(5) as pool:
        for key,a,r,sky,t in pool.map(worker,survey()):
            names='side number launchA launchB receiveA receiveB energy interior evaluatorTime'.split()
            records=encode([dict(zip(names,row)) for row in r])
            assert len(records)==46
            # Inner packet codes ±2 carry impulse ∓EP just like the outer ones.
            records=[(*p[:7],-1000*(1 if p[0]>0 else -1),p[8]) for p in records]
            stats.append([*key,*a.values(),digest(records)])
            if key[1]==16:
                rs.extend([[key[0],k,*p] for k,p in enumerate(records,1)])
    table('survey','case n N '+' '.join(a)+' hash',stats)
    table('extra','case row side number launchA launchB receiveA receiveB packet launchKick returnEnergy',rs)
