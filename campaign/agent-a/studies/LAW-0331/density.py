from tri import *
if __name__=='__main__':
    rng=np.random.default_rng(33105)
    with tempfile.TemporaryDirectory() as root:
        path=root+'/longest.so'
        subprocess.run(['g++','-O3','-std=c++17','-fPIC','-shared','longest.cpp','-o',path],check=True)
        lib=ct.CDLL(path)
        lib.lengths.argtypes=[ct.c_int,ct.c_void_p,ct.c_void_p]
        lib.lengths.restype=None
        for n,R in [(1500,1.),(3000,1.),(3000,2**(1/3)),(6000,2**(1/3))]:
            print(n,R,flush=True)
            if n==3000 and R==1:
                A=np.loadtxt('tri0125.dat')[:,3:].reshape(8,2,3,3,3)
            else:
                a=[]
                for i in range(8):
                    p=draw(n,rng)*R
                    B,m,bad=measure(p,evaluate(p,lib,R),False,.125)
                    assert not bad
                    a.append(B)
                    print(i,*m,flush=True)
                A=np.array(a)
                np.savetxt('larger%d.dat'%n,A.reshape(8,-1),fmt='%.15g')
            for lab,B in zip(['ref','order'],A.transpose(1,0,2,3,4)):
                print(lab);report(B)
