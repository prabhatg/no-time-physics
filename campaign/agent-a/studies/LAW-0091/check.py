import json,math,numpy as np
from cases import cases
cal,obs,ref=json.load(open('direct.json'))
pilots,lock=json.load(open('locked.json'))
mem=json.load(open('readings.json'))
def dist(a,b):return float(np.max(np.abs(np.subtract(a,b))))
def M(v):return v[0]-sum(v[1:4])
N=2**18;tol=math.sqrt(2*math.log(4096/.01)/N)
print('bounds',tol,4*tol,'attempts',15*2*31*N)
print('pilots',cal)
assert max(abs(x[0]-y[0]) for x,y in zip(pilots,cal))<1e-7 and all(y[1]<1e-9 for y in cal)
delta=phaseErr=countErr=0.
for i,case in enumerate(cases):
    print(case[0], 'mark, decoy M, Q, bath entropy gain, flag MI, tag MI, work to disconnect, return')
    for j,datum in enumerate(obs[i]):
        tag=mem[i][j]['tag'];other=mem[i][j]['decoy'];corr=mem[i][j]['corr']
        compare=datum|tag|tag['reset']|{'tagMI':tag['branchMI']}
        delta=max(delta,max(dist(x,compare[k]) for k,x in lock[i][j].items()))
        assert max(dist(tag[key],other[key]) for key in ('FD','flagMI'))<1e-10
        assert dist(tag['reset']['Q'],other['reset']['Q'])<1e-10
        for key in ['raw','erased','inverse']:
            assert dist(corr[key],[0]*5)<1e-10
        assert tag['reset']['Q']>=tag['reset']['bathS']-1e-10
        assert abs(other['branchMI'])<1e-9
        for k,reg in enumerate([tag,other]):
            x,y=lock[i][j]['phase']
            for z,name in enumerate(['raw','erased','inverse']):
                expected=np.array([x,-x,-x,-x,y]) if z==2 or z!=k else np.zeros(5)
                phaseErr=max(phaseErr,dist(reg[name],expected))
                for e in [0,1]:
                    a=np.array(reg['shots'][2*z+e])
                    assert (a.sum(axis=1)==N).all()
                    countErr=max(countErr,dist((a[:,0]-a[:,1])/N,expected*(.85 if e else 1)**3))
            countErr=max(countErr,dist(np.array(reg['Z'])/N,np.ravel(reg['FD'])))
        print(*[round(v,8) for v in [datum['mark'],M(other['raw']),tag['reset']['Q'],tag['reset']['bathS'],tag['flagMI'],tag['branchMI'],datum['bondwork'],datum['backflow']]])
    print('split, middle best',abs(obs[i][0]['mark']-obs[i][-1]['mark']),np.argmax([x['mark'] for x in obs[i]])==1)
print('errors: balance, phase, sample',delta,phaseErr,countErr)
assert max(delta,phaseErr)<1e-7
print('refinement',max(dist(x[k],y[k]) for x,y in zip(obs[1],ref) for k in x if k!='backflow'))
print('return diagnostic change',max(abs(x['backflow']-y['backflow']) for x,y in zip(obs[1],ref)))
print('worst tail',max(x['tail'] for a in obs for x in a))
print('correlated fresh partner residual',mem[0][0]['tag']['badreset'])
