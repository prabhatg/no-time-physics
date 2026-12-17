import sys,os,subprocess as sp
from pathlib import Path
sys.path.insert(0,'../response')
from projection import initial,measure,np
def launch(tag):
    n,steps=(64 if tag=='bigger' else 56),8
    d=Path(os.environ['TMPDIR'])/'cascade270'
    if n==48:
        x=np.memmap(d/'late',dtype='float64',mode='r').reshape(-1,4,n,n,n)[-1]
        L=32*np.exp(np.loadtxt(d/'late.raw')[-1,-1]);start=4800
    else:
        L=36 if tag=='bigger' else 32;x=initial(n,L,268 if tag=='bigger' else 270,.9,'both');start=0
    with sp.Popen(['./drift',str(n),str(steps),str(start),'20000',str(L)],stdin=sp.PIPE,stdout=sp.PIPE) as proc,open(tag+'.data','w') as out:
        proc.stdin.write(x.tobytes());proc.stdin.close()
        print('# s E UV J Jall X N20 N30 Y radialEnergy charge firstN E125 E5',file=out)
        for t in range(start,20001,160):
            data=np.frombuffer(proc.stdout.read(x.nbytes),dtype='float64').reshape(x.shape)
            (E,frac,uv,*_),k,a,r=measure(data,n,L,0)
            z=r/np.sqrt(1+k*k)/E
            X,Y,p,q=data
            V=np.mean((1-(X*X+Y*Y)**2)**2)
            K=16*np.mean(p*p+q*q)
            ph=a[1:]/k[1:]/E
            vals=[E,uv,z[1:].sum(),z.sum(),(2*E-4*K+2*V)/E,ph[k[1:]<.2].sum(),ph[k[1:]<.3].sum(),ph.sum(),1-frac,np.mean(X*q-Y*p),ph[0],a[k>=1.25].sum()/E,a[k>=5].sum()/E]
            print(t,*['%.11g'%v for v in vals],file=out,flush=True)
        assert proc.wait()==0
if __name__=='__main__':launch(sys.argv[1])
