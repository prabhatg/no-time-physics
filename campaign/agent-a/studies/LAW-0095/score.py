import json, numpy as np
from combine import detect
from design import cases
def read(name):return json.load(open(name+'.json'))
g=read('grid640_68_12')
low=read('grid320_68_12')
other=read('grid640_80_16')
def receipt(m,c):return detect(np.array(m[c[0]][1]),c)
def summary(d):
    v=np.array(d)
    return float(np.max(abs(v)))
if __name__=='__main__':
    vals={}; records={}
    for i,c in enumerate(cases):
        k=c[0]; arr=[]
        for div in ([4,8] if i in [0,6,8,10] else [4]):
            r=read('t_%02d_68_%d_560'%(i,div))
            admit,p,left,q=r
            f=receipt(g,c)
            a=detect(np.array(p),c); b=detect(np.array(q),c)
            assert abs(admit-g[k][0])<1e-9
            arr.append((a,b,left))
            records[k+'_'+str(div)]=r
        a,b,left=arr[-1]
        record=np.r_[a[4:6],a[10:],sum(left),1-admit]
        record=record[record>1e-12]; record/=record.sum()
        vals[k]=[summary((a-f)[:6]),summary((b-f)[:6]),sum(left),abs(sum(left)+sum(a[6:10])-admit),summary(a-arr[0][0]),summary(f-receipt(low,c)),summary(f-receipt(other,c)) if k in other else 0.,summary(a-f),-record@np.log(record)]
        print(k,'outputs',np.round(a,8),'errors',np.round(vals[k],9))
    json.dump(records,open('propagation.json','w'))
    print('max per metric',np.max(list(vals.values()),axis=0))
    print('primary row failures',sum(v[0]>.01 for v in vals.values()))
    for name in ['early','late','replay']:
        b={'early':'defearly','late':'deflate','replay':'defect'}[name]
        i,j=[next(l for l,c in enumerate(cases) if c[0]==k) for k in [name,b]]
        print(name,'vs defect',receipt(g,cases[j])-receipt(g,cases[i]))
    f=.375*receipt(g,cases[4])+.625*receipt(g,cases[5])
    o=sum(a*detect(np.array(records[c[0]+'_4'][1]),c) for a,c in zip([.375,.625],cases[4:6]))
    print('mixture',f,o,'max error',summary(f-o))
    print('grid admission minus detected',max(abs(admit-np.sum(p)) for admit,p in g.values()))
