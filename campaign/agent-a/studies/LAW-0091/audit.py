import json,math,numpy as np
from fractions import Fraction as Q
from cases import cases
from read import info
from predict import isolated
cal,obs,ref=json.load(open('direct.json'))
mem=json.load(open('readings.json'))
assert abs(isolated(1/8)-isolated(18))<1e-14
assert Q(1,16)+Q(15,16)==1
print('pilot',Q(144,290),'center',Q(144,169),'correlated blank P01 + P10 = 0 vs',Q(30,256))
print('case u mark impulse storage reservoir M D-MI F-MI heat bath entropy correlation ΔS+mutual-info cold-reset-noise')
for j,r in enumerate(obs):
    # Rod surveyed in fifths independently of detector readings.
    x,y=[(10,0),(8,4),(8,-4),(8,-4),(1,3)][j]
    assert (x-5)**2+y**2==25 and abs((x*x+y*y)/25-2-2*cases[j][2])<1e-10
    print('square',Q(x*x+y*y,25))
    for i,row in enumerate(r):
        assert abs(sum(row['order'])-row['mark'])<1e-8
        assert abs(sum(row['first'])+0)<=1+1e-8
        tag=mem[j][i]['tag'];decoy=mem[j][i]['decoy']
        a=tag['reset'];other=tag['badreset']
        log=tag['FD'];t=np.array(log)
        assert np.allclose(0,tag['raw']) and np.allclose(0,decoy['erased'])
        assert np.allclose(tag['erased'],decoy['raw']) and np.allclose(tag['inverse'],decoy['raw'])
        assert abs(other['Q']-a['Q'])<1e-10 and other['blankDisagree']==0
        assert abs(a['blankDisagree']-30/256)<1e-12
        # Natural-unit relative entropy between the hot outgoing state and original product Gibbs state.
        equilibrium=np.outer([15/16,1/16],[15/16,1/16])
        divergence=np.sum(t*np.log(t/equilibrium))
        assert divergence>=0 and abs(divergence-(a['Q']-a['bathS']))<1e-9
        print(j,[.125,1.5,18][i],*[round(v,7) for v in [row['mark'],row['impulse'],row['store'],row['reservoir'],4*row['phase'][0],tag['branchMI'],tag['flagMI'],a['Q'],a['bathS'],a['correlation'],a['bathS']+a['correlation'],a['blankDisagree']]])
        assert all(0<4*axis[0]<2 for axis in decoy['axis'])
        assert np.max(abs(np.array(tag['axis'])))<1e-12
for a,b in zip(obs[1],obs[3]):
    assert abs(a['impulse']+b['impulse'])<1e-8
    for k in ['mark','reservoir','phase','bondwork']:assert np.allclose(a[k],b[k])
print('axis min/max',min(4*axis[0] for r in mem for m in r for axis in m['decoy']['axis']),max(4*axis[0] for r in mem for m in r for axis in m['decoy']['axis']))
for u,v in zip(obs[1],obs[2]):
    print('reverse minus bend: support, reservoir, storage',u['impulse']-v['impulse'],v['reservoir']-u['reservoir'],v['store']-u['store'])
chains=json.load(open('chains.json'));pred=json.load(open('band-lock.json'))
for i,r in enumerate(chains):
    _,_,l,d,t=pred[i%9]
    assert abs(t-r['trapped'])<1e-7
    assert all(abs(sum(s[1:4])-1)<1e-8 for s in r['shots'])
    if r['N']==768:assert max(abs(r['shots'][0][0]-l),abs(r['shots'][0][4]-d))<.01
print('max bound error',max(abs(pred[i%9][-1]-r['trapped']) for i,r in enumerate(chains)))
print('largest return rise, L=768',max(r['returnRise'] for r in chains if r['N']==768))
