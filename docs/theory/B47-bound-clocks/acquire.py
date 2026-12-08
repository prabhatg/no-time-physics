import numpy as np
from common import save, SIGNS
ANGLES={'+':.73,'-':.82,'0':.31}
def acquire():
    rng=np.random.default_rng(47142312); n=262144
    save('short-tomography.csv',[dict(impulse=s,shots=n,plus=int(rng.binomial(n,(1+np.sin(ANGLES[s]))/2))) for s in SIGNS])
if __name__=='__main__':acquire()
