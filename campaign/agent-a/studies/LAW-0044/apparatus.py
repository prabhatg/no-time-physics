"""Eight physical spin slots. Apply the actual storage and routing permutations."""
from spin_ops import np,casimir,projector
import math,csv,itertools
EPS=1.e-10
def check(a):
    assert abs(a).max()<EPS,abs(a).max()
def emit(name,rows):
    with open(name,'w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        out.writeheader()
        for row in rows:
            out.writerow({k:'%.12f'%(v if abs(v)>5.e-13 else 0.) if isinstance(v,(float,np.floating)) else v for k,v in row.items()})
def spins(n,sites,j):
    return projector(np.linalg.eigh(casimir([2]*n,sites)),j*(j+1))
def generators(n):
    a=sum(np.kron(np.eye(2**i),np.kron(np.array([[0.,0.],[1.,0.]]),np.eye(2**(n-1-i)))) for i in range(n))
    return [(a+a.T)/2,(a-a.T)/(2j),np.diag([i.bit_count()-n/2 for i in range(2**n)])]
def make_reader():
    # G651, coupled only to the triple, S4, B4 and the socket.
    j1=spins(6,range(6),1)
    parts=[j1@spins(6,(0,1,2,k),2) for k in (3,4,5)]
    dual=np.linalg.pinv(sum(parts),rcond=1.e-9,hermitian=True)
    m=[a@dual/np.sqrt(2) for a in parts]
    w,u=np.linalg.eigh(np.eye(64)-sum(k.T@k for k in m))
    assert w.min()>-EPS
    w[abs(w)<1.e-9]=0
    m.append((u*np.sqrt(w))@u.T)
    check(sum(k.T@k for k in m)-np.eye(64))
    for g in generators(6):
        for k in m:check(k@g-g@k)
    return {l:np.kron(k,np.eye(4)) for l,k in zip('ISD?',m)}
def swap(i,j):
    return np.eye(256).reshape([2]*8+[256]).swapaxes(i,j).reshape(256,256)

# Basis order (S1 S2 S3 S4 B4 E X R), with original fourth initially at B4.
symmetric=np.zeros((16,5))
for b in range(16):
    k=b.bit_count()
    symmetric[b,k]=1/math.sqrt(math.comb(4,k))
singlet=np.array([0.,1.,-1.,0.])/math.sqrt(2)
# Start order (triple B4 S4 X E R). The columns carry sqrt probability.
seed=np.kron(np.kron(symmetric/np.sqrt(5),np.eye(4)/2),singlet[:,None])
seed=seed.reshape([2]*8+[20]).transpose(0,1,2,4,3,6,5,7,8).reshape(256,20)
pb=spins(8,[0,1,2,4],2)
check(pb@seed-seed)
check(np.array([np.sum(seed*seed)-1]))
unit=np.eye(256)
route={'I':swap(3,4),'S':unit,'D':swap(3,5)@swap(3,4)}
present={'real':unit,'spare':swap(5,6)}
reader=make_reader()
flag=(unit-swap(5,7))/2
check(flag@seed-seed)
probe={'1':flag,'0':unit-flag}
for g in generators(8):
    for k in [swap(3,4),swap(3,5),present['spare'],flag]:check(k@g-g@k)
def instruments(order):
    # Each item is the Kraus block attached to one orthogonal tape address.
    if order=='W':return {(w,'-'):a for w,a in probe.items()}
    if order=='none':return {('-',v):b for v,b in reader.items()}
    return {(w,v):b@a if order=='before' else a@b
             for w,a in probe.items() for v,b in reader.items()}

def run():
    branches=[];summary=[];budget=[];gates=[]
    for offset in (-1,0,1):
        for span in (10,13):
            reach=span+offset
            assert (reach>=12)==(span==13)
            gates.append(dict(zero=offset,span=span,reading=reach,coupled=int(reach>=12)))
    for u in ('W','none','before','after'):
        blocks=instruments(u)
        check(sum(k.T@k for k in blocks.values())-unit)
        for t,l in itertools.product(route,present):
            path=present[l]@route[t]
            initial=path@seed
            undo=np.zeros_like(seed)
            outcomes=[]
            for (w,a),k in blocks.items():
                written=k@initial
                undo+=k.T@written
                back=path.T@written
                p=np.sum(written**2)
                r=np.sum((pb@back)**2)
                assert 0<=r<=p+EPS
                row=dict(truth=t,link=l,policy=u,w=w,label=a,mass=p,recovery=r)
                outcomes.append(row);branches.append(row)
            check(path.T@undo-seed)
            def prob(w=None,a=None):
                return sum(x['mass'] for x in outcomes if (w is None or x['w']==w) and (a is None or x['label']==a))
            assert abs(prob()-1)<EPS
            surv=sum(x['recovery'] for x in outcomes)
            record=dict(truth=t,link=l,policy=u,singlet=prob('1'),I=prob(a='I'),S=prob(a='S'),D=prob(a='D'),
                       W1_I=prob('1','I'),W1_S=prob('1','S'),W1_D=prob('1','D'),survival=surv)
            summary.append(record)
            adm=5/16
            wrong=sum(prob(a=a) for a in 'ISD' if a!=t)
            pulses=13+2*(u!='none')+2*(u!='W')
            for mode in ('retain','undo'):
                keep=mode=='retain'
                returned=adm*(surv if keep else 1)
                spent=13+adm*pulses
                budget.append(dict(truth=t,link=l,policy=u,mode=mode,reject=1-adm,
                    correct=adm*prob(a=t)*keep,wrong=adm*wrong*keep,decline=adm*prob(a='?')*keep,
                    no_label=adm*(not keep or u=='W'),W_singlet=adm*prob('1')*keep,
                    returned=returned,lost=adm-returned,bit_cells=adm*keep*(u!='none'),
                    four_cells=adm*keep*(u!='W'),supplied=30,waste=spent,unspent=30-spent,
                    storage_swaps=2*adm*{'I':4,'S':3,'D':5}[t],substitute_swaps=2*adm*(l=='spare')))
    emit('branches.csv',branches);emit('observed.csv',summary);emit('issued.csv',budget);emit('stage.csv',gates)
    print(len(branches),'branches,',len(summary),'policies by path,',len(budget),'ledgers,',len(gates),'stage controls.')
    print('Spin commutators, completeness, mass, common reach and coherent unwrite passed.')
if __name__=='__main__':run()
