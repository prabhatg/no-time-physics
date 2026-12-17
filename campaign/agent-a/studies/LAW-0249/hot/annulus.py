from seek import *
def test(j):
    A,b,Q=args('3',-.95)
    hh=hist(np.vstack([np.zeros(n),np.eye(n)]))
    s=hh.p(X[j])
    Q=np.r_[Q,(s[1:]-s[:1])[None,:]]
    keep=(np.arange(n)%(n//2)<j-start)&(np.arange(n)%(n//2)>=32)
    A=A[:,np.r_[keep,False]]
    Q=Q[:,keep]
    Q=Q[np.max(abs(Q),axis=1)>1.e-12]
    # Existing G lower constraint bannulus starts after both signs of B.
    r=4*(len(X)-1)
    u=np.zeros(len(b))
    u[2*r:3*r]=1
    b[2*r:3*r]-=.95
    A=csr_matrix(np.c_[A.toarray(),u])
    c=np.zeros(n)
    for i in range(5):
        z=res(np.vstack([c,c+1e-18j*np.eye(n)[keep]]))
        J=z[1:].imag.T/1e-18
        v=z[0].real
        ans=linprog(np.r_[np.zeros(sum(keep)),-1],A_ub=A,b_ub=b,A_eq=np.c_[np.r_[J,Q],np.zeros(2+len(Q))],b_eq=np.r_[J@c[keep]-v,np.zeros(len(Q))],bounds=[(-3,3)]*sum(keep)+[(None,None)],options={'primal_feasibility_tolerance':1.e-9})
        out('band',j,i,*v,ans.status,ans.fun if ans.success else -1)
        if not ans.success:return
        c[keep]=ans.x[:-1]
    P=np.eye(sum(keep))-Q.T@np.linalg.solve(Q@Q.T,Q)
    D=np.zeros((2,n))
    D[:,keep]=np.linalg.lstsq(J@P,np.eye(2),rcond=None)[0].T@P
    for i in range(2):
        z=res(np.vstack([c,c+1.e-18j*D]),2)
        c-=np.linalg.solve((z[1:].imag/1.e-18).T,z[0].real)@D
    h=hist(c)
    fn='annulus'+str(j)+'.csv'
    np.savetxt(fn,np.c_[X,h.f(X),h.f(X,1)],delimiter=',',fmt='%.17g',header='x,f,df',comments='')
    with open(fn) as f:lines=f.readlines()
    lines[1]='0,0.5869782958233656,-2.03195159349203\n'
    with open('curve.csv') as f:src=f.readlines()
    for i in range(1,34):lines[i]=",".join(src[i].split(",")[:3])+"\n"
    for i in range(j+1,len(lines)): lines[i]=','.join(src[i].split(',')[:3])+'\n'
    with open(fn,'w') as f:f.writelines(lines)
test(int(sys.argv[1]))
