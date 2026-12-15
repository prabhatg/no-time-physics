import csv,math,sys,pathlib
for name in ['open.csv','state.csv','completion.csv','noise.csv']:
    a,b=[list(csv.reader((pathlib.Path(root)/name).open())) for root in ['.',sys.argv[1]]]
    assert len(a)==len(b) and a[0]==b[0]
    for i,(x,y) in enumerate(zip(a,b)):
        assert len(x)==len(y)
        for j,(u,v) in enumerate(zip(x,y)):
            if u!=v:
                assert math.isclose(float(u),float(v),rel_tol=1.e-7,abs_tol=1.e-10),(name,i,j,u,v)
    print(name,len(a)-1,'records passed')
