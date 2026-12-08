from base import *
import itertools

def run(out):
    ds=read('G108_bound_calibration.csv'); ee={x['material']:float(x['E']) for x in ds}
    gap={k:ee['free']-ee[k] for k in 'AB'};prob=float(read('A_bench.csv')[0]['emitted']); cfg=config(); rows=[]
    for order in cfg['cases']:
        order=order[:1] if order.endswith('only') else order
        for bits in itertools.product([0,1],repeat=len(order)):
            M=cfg['ground_mass']+sum(gap.values()); U=V=M;t=x=0.;w=1.
            key=order+'_'+''.join(map(str,bits))
            for n,(s,b) in enumerate(zip(order,bits)):
                if n:
                    t+=cfg['wait']*(U+V)/(2*M);x+=cfg['wait']*(U-V)/(2*M)
                oldM=M;oldT=(U+V)/2-M
                e=(M*M-(M-gap[s])**2)/(2*V) if b else 0.
                U-=2*e;M-=b*gap[s];w*=prob if b else 1-prob
                rows+=record(key+f':{n}',emitted=e,source_p=(U-V)/2,rest_mass=M,source_kinetic=(U+V)/2-M,kinetic_increment=(U+V)/2-M-oldT,debit=oldM-M,t=t,x=x,weight=w)
            for tag,phase in cfg['phases'].items():
                visibility=float(tag!='marked')
                rows+=record(key+':'+tag,xplus=(1+visibility*math.cos(phase))/2*w*sum(bits),yplus=(1+visibility*math.sin(phase))/2*w*sum(bits))
    write(out,'forecast.csv',rows)
if __name__=='__main__':run(sys.argv[1])
