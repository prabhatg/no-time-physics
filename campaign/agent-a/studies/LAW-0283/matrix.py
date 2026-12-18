"""Complete site-type resolved susceptibilities and conditional moment reconstruction."""
import ensemble as e
from ensemble import *
import sympy as s
loops={r.split()[0]:list(map(int,r.split()[1:])) for r in open('block.log')}
original=e.data
def reduced(chi):
    for n in [7,8] if chi==2 else []:
        for base,images,info in original(n):
            k=''.join(format(x,'x') for x in base)
            row=loops[k]
            if n==8:assert info[0]==row[-1]
            else:assert info==row[-3:]
    def get(n):
        for base,images,info in original(n):
            k=''.join(format(x,'x') for x in base)
            yield base,images,loops[k][3*chi:3*chi+3] if n==7 else info
    e.data=get
    total=0
    for base,images,info in get(8):
        key=''.join(format(i,'x') for i in base)
        total+=sum(u for z,p,perm in images for _,_,u,_ in assignments(z))*loops[key][chi]
    return total
basis=[P(a) for a in I]+[S(a,b) for a,b in combinations(I,2)]
def co(h):
    return np.array([int((h*b).sum()//(b*b).sum()) for b in basis],object)
def inertia(values):
    M=s.Matrix(values)
    cnt=[0,0,0]
    while not M.is_zero_matrix:
        idx=next((i for i in range(M.rows) if M[i,i]),None)
        if idx is None:
            i,j=next((i,j) for i in range(M.rows) for j in range(i) if M[i,j])
            M[i,:]=M[i,:]+M[j,:];M[:,i]=M[:,i]+M[:,j]
            idx=i
        cnt[0 if M[idx,idx]>0 else 2]+=1
        M=M-M[:,idx]*M[idx,:]/M[idx,idx]
        M.row_del(idx);M.col_del(idx)
    cnt[1]=M.rows
    return cnt
def calc(m,chi,write):
    if m==8:Z=reduced(chi)
    else:Z=comb(12,4)*16**4*loops['0000'][chi]
    mu,D=defect(m,chi+1)
    # small quotient counts for unmarked paths
    D=D.reshape(3*m*m,-1)
    if m==4:
        D=D*F(loops['000'][chi*3],312)
        mu=mu*F(loops['000'][chi*3],312)
    print('size',m,'Dedge',2*(chi+1),'Z',Z)
    signs=np.zeros(3*m*m,object)
    for c,i,b,r in geometry(m):signs[c*m+i]+=int(r[0]**2-r[1]**2)//4
    print('uniform plus',F(int(signs@D@signs)*32*75,2*m*Z))
    if chi!=2:return
    assert all(int(v)==v for v in D.flat)
    site={}
    for c,i,b,r in geometry(m):
        tag=1 if c<m else 2+((c-m).bit_count()%2)
        for point,group in ((b,tag),(b+r,0)):
            key=tuple(int(x%4) for x in point)
            if m==4:key=min(key,tuple((x+2)%4 for x in key))
            if key not in site:site[key]=(group,np.zeros((3*m*m,10),object))
            assert group==site[key][0]
            site[key][1][c*m+i]+=np.array([int(r@h@r) for h in basis],object)
    assert len(site)==4*m
    # covariance between all site types, grouped by actual relative position
    blocks={}
    for u,(a,B) in site.items():
        left=B.T@D
        for v,(b,C) in site.items():
            d=tuple((i-j)%4 for i,j in zip(u,v))
            if m==4:d=min(d,tuple((i+2)%4 for i in d))
            key=(a,b,d)
            if key not in blocks:blocks[key]=np.zeros((10,10),object)
            blocks[key]+=left@C
    common=F(32*75,64*m*Z)
    # Full output via unique 10x10 blocks.
    table={}
    print('basis size',len(blocks),file=write)
    print('scale',common,file=write)
    for (a,b,d),mat in sorted(blocks.items()):
        tup=tuple(int(z) for z in mat.flat)
        if tup not in table:table[tup]=len(table)
        print(a,b,*d,table[tup],file=write)
    for sig,idx in table.items():
        print('block',idx,*sig,file=write)
    for n in product([0,1],repeat=4):
        if n[-1] or (m==4 and sum(n)%2):continue
        real=np.zeros((40,40),object);imag=real.copy()
        for (a,b,d),mat in blocks.items():
            k=sum(i*j for i,j in zip(n,d))%4
            (real if k%2==0 else imag)[10*a:10*a+10,10*b:10*b+10]+=mat*(1-2*(k//2))
        assert np.array_equal(real,real.T) and np.array_equal(imag,-imag.T)
        assert not imag.any()
        assert inertia(real)==[3,28,9]
        mat=np.array(real*common,float)+1j*np.array(imag*common,float)
        es=np.linalg.eigvalsh(mat)
        print('numerical q',*n,'inertia',int(sum(es>1e-7)),int(sum(abs(es)<=1e-7)),int(sum(es< -1e-7)))
    if m==4:interpolate(blocks,common)
def interpolate(blocks,scale):
    @cache
    def images(d):
        z=[a for a in product(range(-2,3),repeat=4) if len(set((i-j)%4 for i,j in zip(a,d)))==1 and (a[0]-d[0])%2==0]
        l=min(sum(i*i for i in a) for a in z)
        return [a for a in z if sum(i*i for i in a)==l]
    U=sum(blocks.values())*scale
    L=[a+b for a,b in combinations(list(I)+list(-I),2) if (a+b).any()]
    targets=[];rows=[]
    for n,h in tests:
        v=co(h);y0=v@U@v
        norm=int((h*h).sum());q=int(n@n)
        ans=0
        for (_,_,d),block in blocks.items():
            rays=images(d)
            moment=F(sum(int(n@r)**2 for r in rays),8*len(rays))
            ans-=moment*(v@block@v)
        ans=ans*scale/(norm*q)
        targets.append(ans)
        t=int(np.trace(h));l=int(n@h@n);u=int(n@h@h@n)
        harmonic=sum(int(r@n)**2*int(r@h@r)**2 for r in L)-q*(t*t+2*norm)-4*t*l-8*u
        rows.append([F(x,norm*q) for x in (norm*q,t*t*q,u,l*t,harmonic)])
        print('shortest',y0/norm,ans)
    mat=s.Matrix(rows)
    assert mat.rank()==5
    fit,=s.linsolve((mat,s.Matrix(targets)))
    print('A B C D E',*fit)
    assert mat*s.Matrix(fit)==s.Matrix(targets)
    print('inverse E',-fit[-1]/(co(tests[0][1])@U@co(tests[0][1])/2)**2)
import sys
with open(sys.argv[1] if len(sys.argv)>1 else "site-blocks.txt",'w') as w:
    for m in (4,8):
        for chi in range(3):calc(m,chi,w)
