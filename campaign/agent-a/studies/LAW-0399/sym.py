# Additional spin-flip control for Appendix E. Flip Y,Z outcomes on real data only.
from real import *
def flipcheck():
    C=whiten()
    up,full=window(-1,1)
    a=calibration(up)
    halves=[counts(full[:,q]) for q in [slice(0,100),slice(100,200)]]
    rot=np.ones((243,n))
    for i in range(12):
        neg=(np.arange(243)//(3**(i%5)))%3!=0
        rot[neg]*=1.-2*((strings>>i)&1)
    # Data symmetrization, followed by the original (asymmetric) D9 model.
    for q,x in enumerate(halves):
        y,b,loss,_,grad=solve(C,x*(1+rot)/2,a)
        co=forward(thermal(b)[0],a)
        held=np.sum((co-halves[1-q]*(1+rot)/2)**2)/n
        print(q+1,'sym_data',*('%.6f'%v for v in (y,loss,held,b.max())),flush=True)
if __name__=='__main__':
    flipcheck()
