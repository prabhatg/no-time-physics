from score import *
for T,base in [(24,Path(sys.argv[2])),(36,Path(sys.argv[2])/'long')]:
    C=np.loadtxt(base/'rows')
    k=np.loadtxt('bounds36.txt' if T==36 else 'bounds.txt')
    for name,run in [('both',C),('cold',C[:len(C)//2]),('hot',C[len(C)//2:])]:
        w=softmax(run[:,2]);m=T//2
        g=run[:,3:].reshape(len(run),2,m+1,3)[:,:,:,0]
        Dg=g[:,1];a=g[:,0,:13]@k.T
        t=2*np.arcsinh(np.sqrt(2)/2)
        f=np.cosh(t*(m-np.arange(1+m)))/np.cosh(t*m)
        ff=np.r_[f,f[0]-2.5*f[1]]
        X=np.column_stack([Dg,Dg[:,0]-2.5*Dg[:,1]])
        for n in [16,32,64,128]:
            if len(run)<8*n:continue
            y=maxsigma(ff,w@X,err(X,w,n))
            say(T,name,n,'filter impulse diagonal_scaled',*(w@a+np.array([-3,3,-3,3])*err(a,w,n)),y)
