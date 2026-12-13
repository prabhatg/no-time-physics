"""Forecast cannot see hidden conditions. Compare causal latch vs closed formulas."""
from guide import *
from observer import predict,store
from collections import Counter
def first(x,y,mirror):
    if x==y:return -1
    a=None
    for _,tag in sorted([(x,0),(y,1)]):a=store(a,tag^mirror)
    return a
rows={}
def add(case,H,d,g,m,x,y,t,b,note=''):
    new=predict(H,m)
    click=first(x,y,m);inner=first(b,t,m) # G precedes reference on low
    gap=(y-x)*(2*H-1)
    assert (gap>0)==(new==click)
    rows.setdefault(case,[]).append([H,d,g,m,note,x,y,t,b,new,click,inner,gap])
for H,d,g,m in cases():
    F,G=geometry(H,d,g);df,dg=offsets(d)
    f=time_at(4,F[0][0],F,G,True)+4
    t=time_at(28,G[0][0],F,G,False)
    j=time_at(0,F[1][0],F,G,True)
    q=R(8,7)
    X=f+q;Y=t+4+q;B=28+dg+R(9,4)+1;T=t+1
    assert Y-X==R(3,4)*(2*H-1)+dg-df and T-B==R(3,4)*(2*H-1)
    assert j+q>X and j+q>Y and d*R(1,4)+4+g<min(X,Y)
    # storage 2 pulses and a separate 9-unit bypass. No hidden energy surplus.
    main=R(1,2)+R(9,8)+R(2+6*H,8)
    spare=R(3,4)*(1-H)
    assert main*R(7,8)+main/8+R(9,64)+spare==R(177,64)
    add('common',H,d,g,m,X,Y,T,B)
    for sign in (-1,1):
        add('guard',H,d,g,m,X,Y+R(sign,4),T+R(sign,4),B,str(sign))
    add('front',H,d,g,m,f,t+4,t,B-1)
    add('half',H,d,g,m,f+2,t+4+R(9,2),T,B)
    add('full',H,d,g,m,f+4,t+4+9,T,B)
    add('null-free',H,d,g,m,32+df+q,32+dg+q,28+dg+1,B)
    add('separate',H,d,g,m,X,32+dg+1+q,28+dg+2,B)
    add('terminal-only',H,d,g,m,X,Y,28+dg+1,B)
    add('tracking',H,d,g,m,X,Y,T,B)
    add('program-low',H,d,g,m,X,Y-H*R(3,2),T-H*R(3,2),B)
    add('flip',H,d,g,m,X,Y-(2*H-1)*R(3,2),T-(2*H-1)*R(3,2),B)
    add('lateF',H,d,g,m,X+2,Y,T,B)
    add('tie',H,d,g,m,X+R(1,2),Y,T,B)
    add('both-late',H,d,g,m,X+13,Y+13,T+13,B+13)
    for parity,x in product(bits,repeat=2):
        y=parity^H^d^x
        add(['even','odd'][parity],H,d,g,m,X+x*R(3,4),Y+y*R(3,4),T,B,str(x)+str(y))
def subset(rs,i):
    return Counter((tuple((r[0],r[1],int(r[4][0]),int(r[4][1]))[j] for j in range(4) if j!=i),r[2],r[3]) for r in rs)
for i in range(4):assert subset(rows['even'],i)==subset(rows['odd'],i)
# Disjoint attribution of failures by earliest qualifying category
categories=['failed_launch','no_main','one_main','missing_F2','revoked','report_lost','tie','correct','wrong']
prob=[R(95,100),R(98,100),R(9,10),R(9,10),R(9,10),R(98,100),R(9,10),R(9,10)]
patterns=[]
for a in product(bits,repeat=8):
    w=R(1)
    for f,p in zip(a,prob):w*=p if f else 1-p
    start,mem,c1,c2,c3,rep,gtr,ref=a
    fail=0 if not start else (1 if not (c1 or c2) else (2 if not (c1 and c2) else
         (3 if not c3 else (4 if not mem else (5 if not rep else 6)))))
    patterns.append((fail,w,gtr*ref))
with open('orders.csv','w') as out,open('scores.csv','w') as tab:
    ow=writer(out,lineterminator='\n');sw=writer(tab,lineterminator='\n')
    ow.writerow(['case','high','F_detour','gap','mirror','bits','F1','G','tap_G','bypass','prediction','main_first','internal_vote','lead'])
    sw.writerow(['case','cases','main_score','internal_score','fixed_port0','min_margin',*categories,'joint_success'])
    for name,records in rows.items():
        n=len(records);cost=Counter();wins=inside=fixed=0
        for record in records:
            ow.writerow([name,*record])
            pred,main,tap,lead=record[-4:]
            wins+=pred==main;inside+=pred==tap;fixed+=main==0
            for fail,w,two in patterns:
                idx=fail if fail<6 else (6 if main==-1 else (7 if main==pred else 8))
                cost[idx]+=w
                if idx==7 and tap==pred and two:cost[9]+=w
        assert sum(cost[i] for i in range(9))==n
        if name in ['common','guard','front','even','both-late']:assert wins==inside==n
        if name=='odd':assert wins*4==n*3
        if name=='flip':assert wins==0
        sw.writerow([name,n,R(wins,n),R(inside,n),R(fixed,n),min(r[-1] for r in records),*[cost[i]/n for i in range(10)]])
        print(name,n,'main',R(wins,n),'internal',R(inside,n),'verified',float(cost[7]/n),'joint',float(cost[9]/n))
print('total histories',sum(len(v) for v in rows.values())*len(patterns))
