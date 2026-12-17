from evolve import run
for q,j in [(60000,0),(90000,1),(65000,0)]:
    a=run(q,j,split=True,save='split%d.dat'%q)
    b=run(q,j,split=True,accuracy=1)
    assert abs(a[0]-b[0])<.002
for cp,h,ph in [(1,0,1),(0,1,1),(0,0,1),(0,0,.1),(0,0,.01),(0,0,.001),(0,0,0),(1,1,0)]:
    run(60000,0,h=h,copy=cp,phase=ph,split=True)
