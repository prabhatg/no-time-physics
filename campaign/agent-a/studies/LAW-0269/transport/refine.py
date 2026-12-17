from solve import *
coarse=interp(200,True)
fine=interp(400,True)
for eta,mode in [(1.,'hot'),(.01,'hot'),(.0001,'hot'),(1.,'vac')]:
    x=run(coarse,.01,eta,mode)
    y=run(fine,.01,eta,mode,tol=1e-9)
    d=np.abs(y-x)
    print('differences',eta,mode,*['%.5g'%t for t in d])
    assert d[0]<.0005 and d[3]<.00005 and d[6]<.0001
