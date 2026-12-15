from pathlib import Path
import numpy as np
def parse(name):
    for blk in Path(name+'.log').read_text().split('case ')[1:]:
        ls=blk.splitlines()
        free,K,R=map(int,ls[0].split()[:3])
        out={}
        for line in ls:
            if line.startswith('probe '):
                N,q,W,leak,*_=map(float,line.split('Im8 ')[1].split())
                out['W',N,q,0]=W
                out['leak',N,q,0]=leak
            if line.startswith(('filtered ','echo ')):
                q,d,v,g,l,c,i=map(float,line.split('incident ')[1].split())
                out[line.split()[0],N,q,d]=v
                assert abs((1-l)*c-i)<1e-7
        yield free,K,R,out
runs=list(parse('refine'))
for route in [0,1]:
    _,_,_,a= [case for case in runs if case[0]==route][-2]
    _,_,_,b= [case for case in runs if case[0]==route][-1]
    for name in ['W','echo','filtered','leak']:
        for q in [1,2]:
            drift=max(abs(a[k]-b[k]) for k in b if k[0]==name and k[2]==q)
            print('free',route,name,'q',q,'last pair max |delta| %.8g'%drift)
            if name in ['W','filtered']:assert drift<=.01
    for N in (8,12):
        for q in (1,2):
            print('N q',N,q,'W leak filtered(0,1,4,8)',b['W',N,q,0],b['leak',N,q,0],*(b['filtered',N,q,d] for d in (0,1,4,8)))
for flag,K,R,c in list(parse('sweep'))+runs:
    print('free K R',flag,K,R,'impulse 8 q=1,2',*(c['echo',8,q,8] for q in (1,2)))
