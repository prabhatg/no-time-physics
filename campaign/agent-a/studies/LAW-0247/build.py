"""Describe the exact decimal family used in the proof, independent of the replay fit."""
from pressure import *
def reference():
    cold=np.linspace(np.log(140/170),0,401)
    t=170*np.exp(cold)
    r,f,a,b,_=model(t).T
    f=f/t**4
    g=b/a/t**3-4*f
    np.savetxt('cold.csv',np.c_[f,g],delimiter=',',fmt='%.16g',header='f,df',comments='')
    c=np.array([(s,q) for s in [-1,-.5,0,.5,1] for q in [0,1]])
    a=fluid(c).f
    np.savetxt('hot.csv',np.c_[a(a.x),a(a.x,1)],delimiter=',',fmt='%.16g',header='values then slopes for s=-1,-.5,0,.5,1 and q=0,1 in this order',comments='')
if __name__=='__main__':reference()
