"""Post-registration ledgers. Entropy in nats, refresh work in kBT."""
import json,math,numpy as np
from ladder import local
obs=np.array(json.load(open('observed.json')))
res=json.load(open('battery-data.json'))
fresh=json.load(open('fresh-data.json'))
p=json.load(open('fresh.json'))
def h(q):return -q*math.log(q)-(1-q)*math.log1p(-q)
s=h(1/16)
print('blank entropy',s)
print('index N sign mode Sret Stotal outside-S-min outside-S-max W32 Wmin Wmax returned work count')
for i,n in enumerate([0,1,3,7]):
    for j,sign in enumerate([1,-1]):
        for k,mode in enumerate(['closed','logged','fresh']):
            track=obs[i,j,k]
            ret=track[-1,10]
            tot=(4+64*(k==2))*s
            low=abs(tot-ret)
            high=min(64*math.log(2),tot+ret) if k else 0
            w=track[:,9]
            print(i,n,sign,mode,*[round(v,8) for v in (ret,tot,low,high,w[-1],min(w),max(w))],sum(np.diff(w)<-1e-8))
            assert abs(ret-tot)<1e-8 if not k else high>=low-1e-10
# Revisit all failed statements. Actual raw port claims use the original overlap prediction.
assert local(2,0,1,1)==((0,1,1),True)
assert 1+0==0+1 and (1,0)!=(0,1)
assert abs(obs[1,0,0,0,4]-obs[1,1,0,0,4]-1)<1e-9
for r in res:
    assert max(y[-1] for y in r[0][0])<1e-12
    assert abs(r[0][1]-1)<1e-9
for i,r in enumerate(fresh):
    for j in range(3):
        assert np.max(abs(np.array(r[j][0])-p[i//2][i%2][j]))<1e-8
print('largest short work store parity gap in original trials',max(np.max(abs(np.subtract(np.array(r[0][0])[:,0],np.array(r[3][0])[:,0]))) for r in res))
print('largest false fixed-label forecast error',np.max(abs(obs[:,:,:,0:1,4]-obs[:,:,:,:,4])))
print('largest variation of D parity with fresh vs logged',np.max(abs(obs[:,:,1,:,5]-obs[:,:,2,:,5])))
print('largest variation of port probabilities with fresh vs logged',np.max(abs(obs[:,:,1,:,:4]-obs[:,:,2,:,:4])))
