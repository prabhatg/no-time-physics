from bridge import *
from multiprocessing import Pool
def run_transfer(row):return calc(row,True)
if __name__=='__main__':
    print('seed d cut tilt K timeShift angleShift As1e9 sigmaTheta corr ns theta')
    with Pool(3) as pool:
        for v in pool.map(run_transfer,[(x,nat,c,1,130) for x in [.01,.1,1.] for c in [0,1]]+[(.1,0.,0,1,130)]):
            print(*['%.9g'%x for x in v])
