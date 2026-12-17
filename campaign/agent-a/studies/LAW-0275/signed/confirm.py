from score import *
import hashlib
d=Path(sys.argv[1])
records=[]
for path in sorted(d.glob('*.bin')):
    seed=int(path.stem)
    with open(path,'rb') as f:print(path.name,hashlib.file_digest(f,'sha256').hexdigest())
    p=np.fromfile(path).reshape(-1,36)
    idx=np.flatnonzero(p[:,1]>0)
    chosen=set([0,len(p)//2,len(p)-1,*idx[:2]])
    if len(idx)>0:
        chosen.update(idx[(p[idx,4]>=.65)&(p[idx,4]<=.75)])
        chosen.add(idx[np.argmax(p[idx,4])])
    if seed==1275:
        n=len(p);assert n==1048576
        v=stats(p,seed)
        for j in range(10):
            live=v[(v[:,0]>=j/10)&(v[:,0]<(j+1)/10)]
            print('decile live hits',j,len(live),sum((live[:,4]>=.65)&(live[:,4]<=.75)))
        for a,b,lo,hi in [(.15,.5,20,40),(.1,.6,15,45)]:
            u,w=roots_legendre(600);ref=reference(a+(u+1)*(b-a)/2)
            vals=[]
            for k,mode in [(5,0),(6,0),(6,1),(6,2)]:
                U=logsumexp(loss(ref,k,mode,lo,hi)[0],b=w/2)
                l,cap=loss(v,k,mode,lo,hi,True)
                t=logsumexp(l)-np.log(n);ess=1/np.sum(np.exp(l-logsumexp(l))**2)
                refined=cap if mode!=2 else cap*1.01/2
                def bound(c):
                    return np.log((8*np.exp(t)+c*np.log(40)/n)/(1-np.exp(-8)))-U
                show('lo k mode logZ logratio neff upper97.5 tightened maxID',lo,k,mode,t,t-U,ess,bound(cap),bound(refined),idx[np.argmax(l)])
                vals.append(t-U)
                chosen.update(idx[np.argsort(l)[-4:]])
            show('holdout logRatio',vals[1]-vals[0])
    records.extend([[seed,i,*p[i]] for i in sorted(chosen)])
head='seed,row,beta,status,early,recomb,omega,q10,q02,'+','.join(f'DM{i},DH{i}' for i in range(6))+','+','.join(f'E{i}' for i in range(6))+',Dstar,'+','.join(f'L{i},w{i}' for i in range(5))
np.savetxt(sys.argv[2],records,header=head,comments='',fmt='%.16g',delimiter=',')
