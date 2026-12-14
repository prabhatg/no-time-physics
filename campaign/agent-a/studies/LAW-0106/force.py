"""Hold shell energy fixed and vary radius, then close a two-control mechanical cycle."""
from assembly import *
from shells import shell,quad
def force():
    with open('force.csv','w') as file:
        out=writer(file,'id n max_GR max_alternate max_force')
        for j,(r,w) in enumerate(cases()):
            m,k=metric(r,w)
            P=shell(r,m[:-1],m[1:],0.,0.)[1]
            expected=k[1:]*S(r,m[1:])*2*P/r
            # All independent coordinate variations at once, both signs, and both laws
            h=1.e-4
            R=r[:,None]+h*np.hstack([np.eye(len(r)),-np.eye(len(r))])
            def partial(alt):
                d=assemble(R,w,alt)
                return (d[:len(r)]-d[len(r):])/(2*h)
            out.writerow([j,len(r),max(abs(partial(False)-expected)),max(abs(partial(True)-expected)),max(abs(expected))])
    v=np.loadtxt('force.csv',skiprows=1,delimiter=',')
    print('shells, max errors, peak force',v[:,1].sum(),v[:,2:].max(0))
def cycle():
    A,B=proper(.95)
    C=proper(.5)[1]
    def gradient(r,y):
        m,k=metric([r,b],[A,y])
        P=shell(r,0,m[1],0.,0.)[1]
        return k[1]*S(r,m[1])*2*P/r,S(b,m[2])
    legs=[quad(lambda r:gradient(r,B)[0],4,5)[0],quad(lambda y:gradient(5,y)[1],B,C)[0],
          quad(lambda r:gradient(r,C)[0],5,4)[0],quad(lambda y:gradient(4,y)[1],C,B)[0]]
    print('clock weighted cycle',legs,sum(legs),'frozen partial response',legs[1]+legs[3])
if __name__=='__main__':force();cycle()
