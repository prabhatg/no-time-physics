from pathlib import Path
import numpy as np
from io import StringIO
from scipy.special import logsumexp
# Reuse prior exact normalized determinant as an independent estimator.
source=Path('prior/cell.py').read_text().split("if __name__")[0]
source=source.replace('2*abs(B)','beta*abs(B)').replace('186,L','187,beta,L').replace('range(32)','range(96)')
def costs(logdet):
    w=-2*logdet
    return np.array([(np.log(len(w))-logsumexp(w))/162, np.exp(2*logsumexp(w)-logsumexp(2*w))])
for beta in [2,4]:
    g={'beta':beta}
    exec(source,g)
    for hot in (0,1):
        out=StringIO()
        g['run'](3,6,hot,out)
        ld=np.loadtxt(StringIO(out.getvalue()))[:,3]
        c,ess=costs(ld)
        jk=np.array([costs(np.delete(ld,slice(i,i+8)))[0] for i in range(0,96,8)])
        print('beta %d start %d shift/coarse %.8f block %.8f ESS %.2f'%(beta,hot,c,np.sqrt(11)*jk.std(),ess))
        print('logdet',*(format(x,'.10f') for x in ld))
