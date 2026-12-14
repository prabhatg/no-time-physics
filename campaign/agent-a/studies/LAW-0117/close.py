from run import worker,ProcessPoolExecutor
from transfer import flux,estimate
from readers import encode,digest,table
def jobs():
    for c in (940,942,944,946,948):
        for n in (8,16,32):
            for s in (1,-1):
                yield f'C{c}{s:+d}',n,n*16,dict(poles=(c/1000-s*.0001,c/1000+s*.0001),
                    first=1,active=True,extra=True,targets=(1,1))
if __name__=='__main__':
    stats=[];raw=[];data=[]
    with ProcessPoolExecutor(5) as pool:
        for job,(key,a,r,sky,t) in zip(jobs(),pool.map(worker,jobs())):
            names='side number launchA launchB receiveA receiveB energy interior evaluatorTime'.split()
            records=[dict(zip(names,row)) for row in r]
            p,q=job[3]['poles']
            rr=[]
            for bias in (.25,.15,.35):
                rec=encode(records,bias)
                rec=[(*z[:7],-1000*(1 if z[0]>0 else -1),z[8]) for z in rec]
                rr.append(rec)
            stats.append([*key,p,q,*a.values(),*[digest(rec) for rec in rr],flux(p,q),
                flux(p,q,32,True),flux(estimate(rr[0],1),estimate(rr[0],-1))])
            if key[1]==32:
                raw.extend([[key[0],j,*z] for j,z in enumerate(r,1)])
            data.extend([[key[0],key[1],j,*z] for j,z in enumerate(rr[0],1)])
    table('near','case n N omegaR omegaL '+' '.join(a)+' hash low high midpoint uniform inferred',stats)
    table('nearRaw','case row '+' '.join(names),raw)
    table('nearRecords','case n row side number launchA launchB receiveA receiveB packet launchKick returnEnergy',data)
