from run import calc
from spectrum import measure
import numpy as np,sys
cases={
'deep':(48,40,12,268,.9,'fall3',2240,1.,1760),
'long':(48,32,16,268,.9,'both',640,1.,400),
'only':(32,32,12,268,.9,'rad',640,1.,400),
'fall':(24,40,8,268,.9,'fall3',2240,1.,1760),
'half':(24,40,16,268,.9,'fall3',2240,1.,1760),
'extend':(32,56,12,268,.9,'fall3',3440,1.,2960),
'wide':(32,56,12,268,.9,'fall3',2240,1.,1760),
'launch':(24,40,12,269,.9,'fall5',2240,1.,1760),
'resolve':(32,40,12,268,.9,'fall3',2240,1.,1760),
'base':(32,32,12,268,.9,'both',240,.5,0),
'fine':(48,32,16,268,.9,'both',240,1.,0),
'step':(32,32,24,268,.9,'both',240,.25,0),
'box':(48,48,12,268,.9,'both',240,1.,0),
'seed':(32,32,12,269,.9,'both',240,.5,0),
'cut':(32,32,12,268,1.3,'both',240,40,0),
'radial':(32,32,12,268,.9,'rad',240,40,0),
'null':(16,16,12,268,.9,'null',240,40,0),
'late':(32,32,12,268,.9,'both',640,1.,400)}
def run(name):
    args=cases[name]
    summary,r,ang=calc(*args,analyze=None if args[-2]==40 else lambda *data:measure(*data,name))
    np.savetxt(name+'.log',summary[None,:],fmt='%.8g',header='onset drift charge w angle grad concentration nearZero negativeRadial virial w40 angle40 phase UV hard')
    np.savetxt(name+'.csv',r[::(4 if args[-3]==240 else 8 if args[-3]==640 else 32)],fmt='%.7g',delimiter=',',header='s,E,w,D_over_E,A_over_E,x,y,r2,r8,u_dot_v,concentration,nearZero,downhill,peak,J,lna')
    np.savetxt(name+'.phase',ang,fmt='%.7g',header='time winding coherence UV hard')
    print(name,*['%.5g'%x for x in summary[:7]],flush=True)
if __name__=='__main__':
    for name in sys.argv[1:]:run(name)
