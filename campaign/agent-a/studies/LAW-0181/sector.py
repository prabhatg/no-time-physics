from sample import action
from pathlib import Path
import numpy as np
import sys
p=Path(sys.argv[1])
logs=[]
vals=[]
for x in ['61','62','63','40','41']:
    z=np.loadtxt(p/('e'+x))
    print(x,'flux2 %.7g moves %d helicity %.7g std-error %.5g'%(z[:,0].mean(),z[-1,1],z[:,6].mean(),np.std(z[:,6].reshape(20,-1).mean(axis=1),ddof=1)/np.sqrt(20)))
    if x[0]=='4':
        links=np.fromfile(p/('V'+x)).reshape(100,256,4)
        A=np.array([action(4,a) for a in links])
        logs.extend(A)
        vals.extend(z[::6,4:])
        print(' raw',' '.join('%.6f'%v for v in A))
        print(x,'ESS %.6g'%(np.exp(A-max(A)).sum()**2/(np.exp(2*(A-max(A))).sum())))
w=np.exp(np.array(logs)-max(logs))
w=w/w.sum()
print('ESS %.6g max %.6g'%(1/(w@w),w.max()))
for i,label in enumerate(('plaq','defects','face stiffness','C0','C1','C2')):
    v=np.array(vals)[:,i]
    mean=w@v
    jack=(mean-w*v)/(1-w)
    print(label,'%.8g +/- %.4g'%(mean,jack.std()*np.sqrt(len(v)-1)))
