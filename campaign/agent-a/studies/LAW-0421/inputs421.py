"""Published summaries in dimensionless units except drifts / Julian year.
Provenance and conventions in data.md. No random inputs."""
from math import hypot
import numpy as np
atoms=dict(Be=(9,4),Ti=(48,22),Pt=(195,78),Al=(27,13),V=(51,23),Rh=(103,45),
           Fe=(56,26),Si=(28,14),Rb85=(85,37),Rb87=(87,37),He=(4,2))
def row(A,Z):
    n=1-2*Z/A
    c=Z*(Z-1)/(A*A**(1/3))
    return np.array([.093-.036*A**(-1/3)-.020*n*n-.00014*c,.0017*n,.00055*Z/A,
                     -.00014+.00082*Z/A+.00077*c])
Q={k:row(*v) for k,v in atoms.items()}
Q['TA']=.90*Q['Ti']+.06*Q['Al']+.04*Q['V']
Q['PR']=.90*Q['Pt']+.10*Q['Rh']
Q['Earth']=(Q['Fe']+2*Q['Si'])/3
# Free hydrogen proxy, lump net quark fraction. Neglect atomic binding.
Q['H']=np.array([.05,0,.00055,.00068])
Q['Sun']=.75*Q['H']+.25*Q['He']
def q(m,k):
    return dict(T=1.,G=1-sum(Q[k][:3]),E=Q[k][3])[m]
pairs=[('TA','PR'),('Be','Ti'),('Rb85','Rb87'),('Be','Al')]
D=np.array([Q[a]-Q[b] for a,b in pairs])
data=dict(DriftG=(-5e-15,9.6e-15),Cassini=(2.1e-5,2.3e-5),Satellite=(-1.5e-15,hypot(2.3,1.5)*1e-15),
          Torsion=(.3e-13,1.8e-13),Atoms=(1.6e-12,hypot(1.8,3.4)*1e-12),
          BeAl=(-.7e-13,1.3e-13),SolarBeAl=(.66e-15/.0059,.61e-15/.0059),
          SolarAlpha=(-2.4e-9,3e-9),SolarMu=(7e-8,45e-8),
          DriftAlpha=(1.8e-19,2.5e-19),DriftMu=(-8e-18,36e-18),
          UpdateAlpha=(2.4e-19,2.7e-19))
H=70/3.085677581491367e19*31557600
def slope(m,i):
    if i=='DriftG':return .2*H if m=='T' else None
    if i=='Cassini':return -2 if m=='T' else None
    if i in ('Satellite','Torsion','Atoms','BeAl','SolarBeAl'):
        a,b=pairs[['Satellite','Torsion','Atoms','BeAl','SolarBeAl'].index(i)%4 if i!='SolarBeAl' else 3]
        return q(m,'Sun' if i.startswith('Solar') else 'Earth')*(q(m,a)-q(m,b))
    h=(1. if m=='E' else 0.) if 'Alpha' in i else dict(T=0.,G=.95,E=.00068)[m]
    return h*(q(m,'Sun') if i.startswith('Solar') else .1*H)
def drift(i):return i.startswith(('Update','Drift'))
def fmt(*xs):return ' '.join('%.10g'%v for v in xs)
