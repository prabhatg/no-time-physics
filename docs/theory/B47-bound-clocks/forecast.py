import sys
from functools import lru_cache
import numpy as np
from scipy.linalg import expm
from common import SIGNS, CONTROLS, WORLDS, read, save, integrate
def predictor():
    source=read('short-tomography.csv')
    angle={r['impulse']:np.arcsin(2*int(r['plus'])/int(r['shots'])-1) for r in source}
    half={'+':np.array([[0,1],[1,0]])/2,'-':np.array([[0,-1j],[1j,0]])/2,'0':np.diag([.5,-.5])}
    plus=np.array([[0,np.sqrt(2),0],[0,0,np.sqrt(2)],[0,0,0]])
    full={'+':(plus+plus.T)/2,'-':(plus-plus.T)/(2j),'0':np.diag([1,0,-1])}
    d=np.diag([1,-2,1])/3
    a={s:expm(-1j*angle[s]*half[s]) for s in SIGNS}
    b={(s,on):expm(-1j*(angle[s]*full[s]+.47*on*d)) for s in SIGNS for on in (False,True)}
    @lru_cache(None)
    def word(seq,world):
        u=np.array([1+0j,0j]);v=np.array([1+0j,0j,0j]);scalar=1+0j;prev=''
        for s in seq:
            on=world=='deformed' and (prev+s in ('+-','-+'))
            u=a[s]@u;v=b[s,on]@v;scalar*=a[s][0,0];prev=s
        return u[0],v[0],u[0]**2,scalar
    return word
def main():
    word=predictor()
    controls=[]
    for seq in CONTROLS:
        for world in WORLDS:
            a,b,_,c=word(seq,world)
            controls.append(dict(word=seq,world=world,a_re=a.real,a_im=a.imag,b_re=b.real,b_im=b.imag,count_re=c.real,count_im=c.imag))
    save('forecast-controls.csv',controls)
    if len(sys.argv)>1:save('predictions.csv',integrate(sys.argv[1],word))
if __name__=='__main__':main()
