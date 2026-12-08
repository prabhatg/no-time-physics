"""Classical record masks label orthogonal paths; use exact path weights and reversibility."""
from util import *
def main():
    a=args(); p=float(load(ROOT/'G102_bond_calibration.csv')[0]['transfer'])
    theta=math.asin(math.sqrt(p)); rows=[]; summaries=[]
    for tape in ('clear','random'):
        for n,stage in [(k,'forward') for k in (0,2,4,6)]+[(6,'clock_only'),(6,'full_echo')]:
            prob=np.zeros((2,7))
            for mask in (range(1) if tape=='clear' else range(64)):
                weight=1. if tape=='clear' else 1/64
                if stage=='full_echo':
                    prob[0,mask.bit_count()]+=weight
                    continue
                for flips in range(1<<n):
                    k=flips.bit_count()
                    record=(mask^flips).bit_count(); spin=k%2
                    w=weight*p**k*(1-p)**(n-k)
                    same=math.cos(n*theta)**2 if stage=='clock_only' else 1.
                    prob[spin,record]+=w*same
                    prob[1-spin,record]+=w*(1-same)
            rows.extend(dict(tape=tape,n=n,stage=stage,spin=i,K=k,prob=prob[i,k])
                        for i in (0,1) for k in range(7))
            counts=prob.sum(axis=0); spins=prob.sum(axis=1)
            summaries.append(dict(tape=tape,n=n,stage=stage,P_clock0=spins[0],P_empty=counts[0],
                                  P_joint0=prob[0,0],mean_K=counts@np.arange(7),H_count=entropy(counts),
                                  H_clock_bit=entropy(spins),H_joint_readout=entropy(prob.ravel())))
    save(a.out/'forecast.csv',rows);save(a.out/'forecast_summary.csv',summaries)
if __name__=='__main__':main()
