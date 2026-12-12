import json,numpy as np
p=np.array(json.load(open('future.json'))).reshape(6,5,12,5)
data=json.load(open('battery-data.json'))
d=np.array([[a for a,b in group] for group in data])
e=np.array([[b for a,b in group] for group in data])
print('max abs errors by operation',np.max(abs(p-d[:,:5]),axis=(0,2,3)))
for i,y in enumerate(d):
    print('N',2+i//2*2,'s',(-1)**i,'echo',e[i])
    print('max difference ideal-local, summed-local, ideal-short, ideal-return, dephased-return @2 and maximum')
    print(*[np.max(abs(y[a,:,0]-y[b,:,0])) for a,b in [(0,1),(2,1),(0,3),(0,4)]],
          y[5,1,0]-y[6,1,0],max(abs(y[5,:,0]-y[6,:,0])))
    print('refusal',y[3,:,4].max(),'ideal,short',y[0,:,4].max())
    print('P 1-6',y[0,:6,0],'return',y[4,:6,0])
