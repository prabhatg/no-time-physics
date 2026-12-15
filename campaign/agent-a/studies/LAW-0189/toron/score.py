from flat import *
fmt=lambda row:' '.join(f'{x:.8f}' for x in row)
def report(L,T,tag,C):
    E=energies(C)
    c=speed(C,L)
    print(L,T,tag,'000',fmt(E[0]))
    for r,s,e in zip(rays[1:],c,E[1:]):
        print(L,T,tag,code(r),fmt(e),fmt(s.ravel()))
    print(L,T,tag,'within',*[np.sum(abs(a-1)<=.01) for a in c.transpose(2,0,1)])
for L,T in [(4,12),(6,12),(8,12),(4,32),(6,18)]:
    checks=[]
    for J,nt in [(8,12),(12,16),(16,24)]:
        theta,v,u,W,Z,C=scan(L,T,J,nt)
        checks.append((Z,C))
    for j,(Z0,C0) in enumerate(checks[:2]):
        print('delta',L,T,j,fmt([abs(Z-Z0),abs(C0/C-1).max(),abs(speed(C,L)-speed(C0,L)).max()]))
    print('weight',L,T,fmt([Z,(W@np.cos(u)).sum(),W.sum(1)@np.cos(theta[:,0])]))
    report(L,T,'sea',C)
    report(L,T,'project',values(theta,L,T,u,W,equal=True))
    if T!=12:continue
    report(L,T,'identity',values(np.zeros((1,3)),L,T,np.zeros(1),np.ones((1,1))))
    report(L,T,'Haar',values(theta,L,T,u,np.tile(v[:,None]/len(u),(1,len(u)))))
    report(L,T,'lift',values(theta,L,T,u,W,np.where(theta<0,theta+2*pi,theta)))
    report(L,T,'tilt',values(theta,L,T,u,W,c=1.2))
    W0,_=sea(theta,L,T,np.zeros(1),v)
    report(L,T,'space',values(theta,L,T,np.zeros(1),W0))
    W1,_=sea(np.zeros((1,3)),L,T,u,np.ones(1))
    report(L,T,'time',values(np.zeros((1,3)),L,T,u,W1))
