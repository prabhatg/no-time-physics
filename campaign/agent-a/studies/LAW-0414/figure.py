"""Deterministic interval chart. Inputs recomputed using the charged calibration."""
from math import log10
from data import interp
m,s=interp(513974356.2636227)
body=['<svg xmlns="http://www.w3.org/2000/svg" width="940" height="480" viewBox="0 0 940 480" role="img" aria-label="Comparison of two predictions for the right current and susceptibility to admixture">',
      '<rect width="940" height="480" fill="#f8fafc"/>']
def label(x,y,t,size=16,col="#182f4c",w=400):
    body.append(f'<text x="{x:.3f}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" font-weight="{w}" fill="{col}">{t}</text>')
def bar(x,y,width,height,color):
    body.append(f'<rect x="{x:.2f}" y="{y}" width="{width:.2f}" height="{height}" rx="3" fill="{color}"/>')
from transfer import mu,build,coefficients,spectra,lift
from numpy import sum
U,D=spectra(mu)
_,_,v=build(mu)
a,b,_=coefficients(mu)
X=abs(v[2,0])**2
Y=abs(v[0,2])**2
c=abs((a+b).imag)
d=abs(sum((D/U-U/D)*lift(mu)).imag)
label(35,42,'Same ordinary quark mixing, different right currents',28,w=700)
label(35,81,'Squared u–b mixing entry at matching, in units of 10⁻⁵',18)
for i,(name,f,col) in enumerate([('Reciprocal',X,'#096868'),('Symmetric',Y,'#a14722'),('Intensity',0,'#627388')]):
    y=115+37*i
    label(35,y,name);bar(190,y-15,6.5e6*f,18,col)
    label(200+6.5e6*f,y,'%.3f'%(1e5*f),16,col,700)
bar(35,224,870,1,'#b9c4cb')
label(35,257,'Strong phase response to a small real admixture',21,w=700)
label(35,285,'Absolute slope   •   logarithmic axis   •   bare color angle held fixed',15)
for i,(name,f,col) in enumerate([('Reciprocal',c,'#096868'),('Intensity',d,'#627388')]):
    y=319+i*39
    label(35,y,name);s=125*(log10(f)+4)
    bar(190,y-14,s,16,col)
    label(201+s,y,'%.5g'%f,16,col,700)
for i in range(6):
    bar(190+i*125,375,1,8,'#182f4c')
    label(181+i*125,403,['10⁻⁴','10⁻³','10⁻²','10⁻¹','1','10'][i],15)
label(35,449,'A two-phase rival keeps the first bar and cancels the second response exactly.',17)
open('results.svg','w').write('\n'.join(body+['</svg>'])+'\n')
