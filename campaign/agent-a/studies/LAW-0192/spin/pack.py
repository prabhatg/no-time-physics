from seek import *
import json,struct,gzip
for fname in sys.argv[1:]:
    n,k,C=json.load(open(fname))
    X,h,rows,L=data(n,k)
    out=[]
    for (j,idx,fields),(p,a,M,T,_) in zip(C,rows):
        assert j==p and a.tolist()==idx
        piv=qr(M.T,pivoting=True)[2][:5]
        out.extend(piv)
        for d,A in fields:
            for row in A:
                for i,x in enumerate(row):
                    if i not in piv:
                        assert (x*10**8)%d==0
                        out.append(x*10**8//d)
    with open(f'cert/row{n}_{k}.bin.gz','wb') as f:
        f.write(gzip.compress(np.asarray(out,dtype='<i4').tobytes(),mtime=0))
