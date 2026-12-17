from score import *
root=Path(sys.argv[2])/'long'
x=np.loadtxt(root/'rows');w=softmax(x[:,2])
g=x[:,3:].reshape(len(x),2,19,3)@D.T
say('36 ESS max weight',1/(w@w),max(w))
for h in range(2):
    o=np.loadtxt(root/f'{h}.obs')[::3]
    a=g[256*h:256*(h+1)]
    say('start P defect maxwind allMoves axial0 diagResidual18 lag1_UU0 lag1_diagResidual18',h,*o[:,2:4].mean(0),np.abs(o[:,6::2]).max(),o[-1,4],
        a[:,0,0,0].mean(),a[:,1,18,4].mean(),*[np.corrcoef(b[1:],b[:-1])[0,1] for b in [a[:,0,0,0],a[:,1,18,4]]])
cand=np.loadtxt('bounds36.txt')
for i in [0,1]:
    a=g[:,i,:,0]
    res=g[:,i,:,4]
    E=2*np.arcsinh(np.sqrt(i+1)/2)
    f=np.cosh((18-np.arange(19))*E)/np.sinh(18*E)*np.tanh(6*E)
    say('36 star',i,'residual midpoint and error',w@res[:,-1],se(res,w)[-1])
    for label,b in [('UU',a),('res',res)]:
        pp=b[:,0]-2.5*b[:,1] if label=='UU' else b[:,2]-b[:,18]
        say('projection',label,w@pp,se(pp[:,None],w)[0])
    ff=np.r_[f,f[0]-2.5*f[1]];X=np.column_stack([a,a[:,0]-2.5*a[:,1]])
    ref=Y[:,1+i*7:8+i*7];refmu=v@ref[:,0]
    say('free fixed max with T12 error and rescaled minimax',max(abs(refmu*ff-w@X)/np.hypot(se(X,w),ff*se(ref,v)[0])),maxsigma(ff,w@X,se(X,w)))
    fold=a[:,:7]+a[:,12:19]+a[:,12:5:-1]
    say('fold T36 versus T12',*((w@fold-v@ref)/np.hypot(se(fold,w),se(ref,v))))
    for label,A in [('filter',cand[:2]),('impulse',cand[2:])]:
        z=a[:,:13]@A.T
        for rmode,errval in [('projected',se(z,w)),('marginal',abs(A)@se(a[:,:13],w))]:
            l,h=w@z+[-3,3]*errval
            say(label,rmode,'central',*(w@z),'error',*errval,'3 bounds',l,h,'radius',(h-l)/2)
