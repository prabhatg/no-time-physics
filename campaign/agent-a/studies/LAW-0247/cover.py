"""Closed dyadic cover, including sign-indefinite traces. Interval guards, no float decisions at threshold."""
from bound import *
from multiprocessing import Pool
def task(job):
    i,j,depth=job
    q=(A(2*j+1)+one)/(2**(depth+1))
    lo,w=forward(i,q)
    if lo>5.001:
        return [(j,depth,lo)]
    assert depth<13
    return task((i,2*j,depth+1))+task((i,2*j+1,depth+1))
if __name__=='__main__':
    with Pool(5) as pool:
        for i in (4,3,2,1,0):
            cells=pool.map(task,[(i,j,5) for j in range(-32,32)],chunksize=1)
            leaves=sum(cells,[])
            left=-8192
            for j,d,lo in leaves:
                assert j*2**(13-d)==left and lo>5
                left+=2**(13-d)
            assert left==8192
            print('scale_index leaves depth lower',i,len(leaves),max(d for j,d,lo in leaves),
                  '%.4f'%min(lo for j,d,lo in leaves),flush=True)
