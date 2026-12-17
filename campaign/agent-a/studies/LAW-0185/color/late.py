import sys
sys.argv.extend(['4','512'])
exec(open('monte.py').read().split('d,n=map')[0])
def take(E,F,s,d,tag,steps,seed):
    unused,p=peel(F,len(E))
    kind=np.zeros(len(F),dtype=np.int32);kind[p]=1;kind[s!=2]=2
    count=np.bincount(kind,minlength=3)
    q=F[:,[0,1,3,2]].astype(np.int32,order='C');q[:,2:]+=len(E)
    for hot in [0,1]:
        r=np.zeros((steps,7))
        err=engine.run(seed+hot,hot,len(E),len(F),q,kind,.75**(s-2),steps,r)
        assert abs(err)<1.e-6
        r[:,0]/=len(E)-unused
        r[:,1:]/=np.repeat(np.maximum(count,1),2)
        for k,a in enumerate(r.reshape(-1,16,7).mean(axis=1)):
            print(d,tag,0,1,hot,*count,k,*('%.9g'%z for z in a),flush=True)
for d,m in [(2,16),(4,4)]:
    take(*diamonds(grid(d,m)[1]),d,-256,512,186000+d*100)
take(*diamonds(sample(4,512,0)[1]),4,512,768,1850000+4000+5120+2)
