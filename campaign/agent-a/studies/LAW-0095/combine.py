import numpy as np,json,sys
from design import inputs,cases
def detect(p,c):
    pair=p[:,3:].sum(axis=(0,1))
    a,b,d,e=pair
    values=[pair.sum(),b-d,c[-1]*np.sqrt(20/3)*(d+e-a-b),c[-1]*np.sqrt(28/3)*(b+e-a-d),*p[:,3:].sum(axis=(0,2))]
    return np.r_[values,p.sum((1,2)),p[:,1:3].sum(),p[:,0].sum()]
if __name__=='__main__':
    n,workers,H,B=map(int,sys.argv[1:5])
    sub=list(range(len(cases))) if len(sys.argv)==5 else list(map(int,sys.argv[5:]))
    arr=np.zeros((n,len(sub),4,5,4))
    for j in range(workers):
        arr[j::workers]=np.load('s%d_%d_%d_%d.npy'%(n,H,B,j))
    spec=arr*(4.4/n)
    p=spec.sum(0)
    tag='grid%d_%d_%d'%(n,H,B)
    np.savez_compressed(tag+'.npz',spec=spec.round(12),idx=np.array(sub))
    rec={}
    for i,a in zip(sub,p):
        c=cases[i]
        X,Y,_=inputs(c,H,B)
        admission=np.mean((abs(X)**2).sum(1)*(abs(Y)**2).sum(1))
        rec[c[0]]=[float(admission),a.round(12).tolist()]
        print(c[0],'in %.8f flux %.8f'%(admission,a.sum()),detect(a,c)[:6].round(7), 'back %.7f'%(a[::2].sum()))
    json.dump(rec,open(tag+'.json','w'))
