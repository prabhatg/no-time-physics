from shared import get,covers,phase,np
p,r=get(4,1024,0)
p=p.copy();p[:,0]-=1
g=covers(r)/(2*np.pi*np.sqrt(6))
K=1j*(g-g.T)
v=np.sum(abs(np.linalg.eigvalsh(K)))
for label,i,j in [('E',0,1),('B',1,2)]:
    phi=phase(p[:,[i,j]],1.)
    for h in [1e-3,2e-4,5e-5,1e-5]:
        w=np.sum(abs(np.linalg.eigvalsh(K*np.exp(1j*h*phi))))
        print(label,h,'slope','%.9g'%((w-v)/h),'second','%.9g'%(2*(w-v)/h**2))
