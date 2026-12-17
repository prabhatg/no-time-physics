from controls import *
u=np.vstack([np.loadtxt(f)[:8] for f in ['cold.dat','hot.dat']])
v=[np.loadtxt('0.9.dat')[:,:24],u,np.loadtxt('1.1.dat')[:,:24]]
A=np.stack(v)
assert abs((A-A[1])[:,:,:11]).max()==0
def evalall(A):
    w=np.exp(A[:,:,11])
    w/=w.sum(1,keepdims=True)
    mu=(w[:,:,None]*A[:,:,12:]).sum(1).reshape(3,4,3)
    E=np.arccosh(mu[:,:,1]/mu[:,:,2])
    return np.column_stack([E,E[:,1:]-E[:,:1]])
Y=evalall(A)
Z=np.exp(A[:,:,11])
print('tilt ESS measured M E123 dE123 pair M E123 dE123')
for a,y,w in zip([.9,1,1.1],Y,Z):
    E=np.arccosh([pole([0]*j+[1]*(3-j),1/(1.1+3*a)**2,a) for j in range(4)])
    print(fmt([a,w.sum()**2/(w@w),*y,*E,*(E[1:]-E[0])]))
print('plus-minus',fmt(Y[2]-Y[0]))
for n in [1,2,4]:
    loo=np.array([evalall(np.delete(A,slice(i,i+n),axis=1)) for i in range(0,16,n)])
    print('SE diff',n,fmt(np.sqrt(len(loo)-1)*(loo[:,2]-loo[:,0]).std(0)))
