from sample import *
import ctypes as ct,sys
engine=ct.CDLL(sys.argv[1])
def arr(t):return np.ctypeslib.ndpointer(dtype=t,flags='C_CONTIGUOUS')
engine.run.argtypes=4*[ct.c_int]+[arr(np.int32)]*2+[arr(np.float64),ct.c_int,arr(np.float64)]
engine.run.restype=ct.c_double
d,n=map(int,sys.argv[2:])
steps=256 if n==512 else 512
for rep in range(1 if n==512 else 4):
    E,F,size=diamonds(sample(d,n,rep)[1])
    for smear in [0,1]:
        U=F if smear else F[size==2]
        s=size if smear else size[size==2]
        unused,p=peel(U,len(E))
        j=np.zeros(len(U),dtype=np.int32)
        j[p]=1;j[s!=2]=2
        count=np.bincount(j,minlength=3)
        q=U[:,[0,1,3,2]].astype(np.int32,order='C')
        q[:,2:]+=len(E)
        b=.75**(s-2)
        for hot in [0,1]:
            r=np.zeros((steps,7))
            error=engine.run(1850000+1000*d+10*n+rep*100+smear*2+hot,hot,len(E),len(U),q,j,b,steps,r)
            assert abs(error)<1.e-6
            r[:,0]/=len(E)-unused
            r[:,1:]/=np.repeat(np.maximum(count,1),2)
            for k,a in enumerate(r.reshape(-1,16,7).mean(axis=1)):
                print(d,n,rep,smear,hot,*count,k,*('%.9g'%z for z in a),flush=True)
