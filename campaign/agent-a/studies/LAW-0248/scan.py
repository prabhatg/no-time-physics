from flow import *
from concurrent.futures import ProcessPoolExecutor
import csv
def cases():
    yield ('fixed',)
    yield ('fine',5,1,1e-16,0,.12,.11)
    for mass in [4,6]:
        yield ('fixed'+str(mass),mass)
        yield ('scaled'+str(mass),mass,mass/5)
    for a in [.001,-.001,.0005,-.0005]:
        yield ('mod'+str(a),5,exp(a))
    yield ('seed',5,1,2e-16)
    yield ('twice',5,2)
    for a in [-1,1]:
        yield ('eos'+str(a),5,1,1e-16,a)
    yield ('wide',5,1,1e-16,0,.24)
def solve(args):
    E,d,s=run(*args)
    if args[0]=='fixed':
        x=np.linspace(300,610,1551)
        q,l,b,Y,V,N=s.sol(x)
        C=3*(M*5e-12)**2
        T=bath()[1](b*C)
        entropy=(4*C*b-bath()[0](C*b))/(3*T)
        np.savetxt('path.csv',np.c_[x,np.exp(q),l,b,Y,V,N,T,np.exp(3*N-E['end'][10])*entropy],delimiter=',',fmt='%.12g',header='mt,q,dq,b,Y,dY,N,T,Sratio')
    return args,E,d
if __name__=='__main__':
    with ProcessPoolExecutor(4) as pool,open('events.csv','w') as raw:
        wr=csv.writer(raw,lineterminator='\n')
        wr.writerow('name,event,mt,N,T,q,dq,b,Y,dY,h,field_b,lnS,C,F'.split(','))
        print('name m factor seed mode width step Nexit N10to90 mt10to90 Tmax field_b170 Sratio170 Sratio131.7 C3400 NconstantS k minF_b maxF_b mincs2 maxcs2')
        for args,e,d in pool.map(solve,cases()):
            a=args+('fixed',5,1,1e-16,0,.12,.22)[len(args):]
            for label,row in e.items():
                if label.startswith('acc_') and label!='acc_0':continue
                wr.writerow([a[0],label]+['%.14g'%v for v in row])
            last=e['end']
            assert last[9]<1e-18 and e['170.0_0'][0]<e['170.0_1'][0]
            vals=[*a[1:],e['acc_0'][1],e['q90_0'][1]-e['q10_0'][1],e['q90_0'][0]-e['q10_0'][0],max(row[2] for tag,row in e.items() if tag.startswith('peak')),e['170.0_1'][9],*[exp(last[10]-e[tag][10]) for tag in ['170.0_1','131.7_1']],last[11],last[10]/3,*d]
            print(a[0],*['%.12g'%v for v in vals],flush=True)
