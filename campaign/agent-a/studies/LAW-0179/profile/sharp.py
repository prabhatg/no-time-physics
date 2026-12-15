import evaluate as E,numpy as np,sys,json
rng=np.random.default_rng(179403)
n=1536
cases=[]
for rep in range(8):
    A=E.blocks(n,.8,'thinned',np.random.default_rng(179402))
    A[-1]=False
    starts=np.flatnonzero(A.any(1)&~A.any(0))
    groups=np.split(starts,np.flatnonzero(np.diff(starts)>1)+1)
    assert len(groups)==3
    for levels,g in zip([4,3,2],groups):
        m=len(g)
        assert m*levels<=n
        w=np.where(rng.random(m*levels)<.94,1.,rng.random(m*levels))
        for j in range(levels-1):
            i=g[0]+j*m
            p=.995*w[m*j:m*(j+1),None]*w[None,m*(j+1):m*(j+2)]
            if levels==2:p=rng.uniform(.6,1.,(1,m))
            A[i:i+m,i+m:i+2*m]=rng.random((m,m))<p
    A[-1,:-1]=True
    r,c=E.score(A)
    assert c==1
    cases.append(('sharp',rep,r,c))
with open(sys.argv[1],'w') as f:
    for case,row in zip(cases,E.trial(cases)):
        h=[v for i,v in case[2][2].items() if i>0]
        passes=bool(row[0][4] and n*max(h)**2>=9*sum(h)**2)
        print(case[0],case[1],'%d %.6f %d %d'%(row[0][3],row[1]*np.sqrt(n),row[2],passes))
        print(json.dumps([case,row,passes],separators=(',',':')),file=f)
