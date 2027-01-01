import numpy as np, json
E=8208.
o,O,n,N=4960.295,5008.239,6549.86,6585.27
x=E/np.sqrt(N/n)
edges=[(o,O,x),(n,N,x*O/o),(n,N,x),(o,O,x*N/n)]
def reduce_plate(typ,i,p,pfile,zfile):
    from astropy.io import fits
    with fits.open(pfile) as f:
        h=f[0].header
        w=10**(h['COEFF0']+np.arange(h['NAXIS1'])*h['COEFF1'])
        cut=(w>=8050)&(w<=8400)
        w=w[cut]
        data,iv,mask=[f[j].data[:,cut].astype(float) for j in (0,1,2)]
    ztab=fits.getdata(zfile,1)
    tabular(typ,i,p,w,data,iv,mask,ztab)

def tabular(typ,i,p,w,data,iv,mask,ztab):
    assert len(ztab)==len(data)
    good=np.isfinite(data)&np.isfinite(iv)&(iv>0)&(mask==0)
    groups=[[],[]]
    cnt=[0,0,0,0,0]
    lines=[[] for _ in edges]
    for j,row in enumerate(ztab):
        if row['CLASS'].strip()!='GALAXY' or row['ZWARNING']!=0:continue
        cnt[0]+=1
        z=float(row['Z'])
        assert int(row['FIBERID'])==j+1
        y=data[j]
        if typ=='boss':
            for k,(lo,hi,mid,gap) in enumerate([(.2,.33,.25,.03),(.56,.72,.65,.04)]):
                if not(lo<=z<=hi and abs(z-mid)>=gap):continue
                cnt[1+k]+=1
                vals=[]
                for sign in [-1,1]:
                    dx=sign*(w-E)
                    idx=good[j]&(dx>=30)&(dx<=90)
                    if idx.sum()<20:break
                    offset=(w[idx]-E)/60
                    intercept,slope=np.linalg.lstsq(np.column_stack([np.ones(len(offset)),offset]),y[idx],rcond=None)[0]
                    vals.extend([intercept,slope,y[idx].mean()])
                if len(vals)==6:groups[k].append([z]+vals)
        for k,(l,r,t) in enumerate(edges):
            if abs(np.log((1+z)*l/t))>.0008:continue
            cnt[3]+=1
            idx=good[j]&(w>(1+z)*l-32)&(w<(1+z)*r+32)
            u=w[idx]
            centers=np.array([l,r]+([6564.614] if l==n else []))*(1+z)
            if any(np.sum(abs(u-v)<7)<3 for v in centers):continue
            s=140/299792.458
            X=np.column_stack([np.exp(-.5*(np.log(u/v)/s)**2)/(np.sqrt(2*np.pi)*s*u) for v in centers]+[np.ones(len(u)),(u-t)/60])
            M=X.T*iv[j,idx]
            if np.linalg.cond(M@X)>1.e10:continue
            V=np.linalg.inv(M@X)
            F=V@M@y[idx]
            lines[k].append([F[0],F[1],V[0,0],V[0,1],V[1,1]])
            cnt[4]+=1
    def sums(g,m):
        return [len(g)]+np.asarray(g).reshape(-1,m).sum(axis=0).round(8).tolist()
    # Retain summed red-side flux times 1+z to predict gain on intrinsic smooth continua.
    cs=[sums([v+[v[4]*(1+v[0])] for v in g],8) for g in groups]
    record=[typ,i,p,cnt,cs,[sums(g,5) for g in lines]]
    print('RECORD',json.dumps(record,separators=(',',':')),flush=True)
