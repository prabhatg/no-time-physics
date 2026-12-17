from solve import *
class Var(Box):
 def __init__(self,h):
    super().__init__()
    self.val[self.link%4==1]*=h
    self.mass=3.1+h
if __name__=='__main__':
 d=Path(sys.argv[1]);tag=sys.argv[2]
 b=Var(float(sys.argv[3]))
 for a in np.fromfile(d/(tag+'.bin')).reshape(-1,b.V,4)[:24]:
    print(*('%.12g'%v for v in b.solve(a)),flush=True)
