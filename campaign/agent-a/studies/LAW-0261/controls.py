from evolve import run
for Q,j in [(60000,0),(90000,1)]:
    for kw in [dict(copy=0),dict(h=0),dict(stim=0),dict(c=.7),dict(edge=.002),dict(phase=0),dict(hard=1)]:
        run(Q,j,**kw)
for q in [65000,90000]:
    run(q,0)
    run(q,0,hard=1)
