"""Deterministic interval chart. Inputs recomputed using the charged calibration."""
from math import log10
from data import interp
m,s=interp(513974356.2636227)
body=['<svg xmlns="http://www.w3.org/2000/svg" width="940" height="480" viewBox="0 0 940 480" role="img" aria-label="Mass ratios against six-port Gaussian bound and shared triangle bound">',
      '<rect width="940" height="480" fill="#f8fafc"/>']
def label(x,y,t,size=16,col="#182f4c",w=400):
    body.append(f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" font-weight="{w}" fill="{col}">{t}</text>')
def bar(x,y,width,height,color):
    body.append(f'<rect x="{x:.2f}" y="{y}" width="{width:.2f}" height="{height}" rx="3" fill="{color}"/>')
def X(v):return 174+206*log10(v)
label(38,42,'How far can one family geometry go?',26,w=700)
label(38,74,'Six ports   /   middle-to-light Yukawa ratio at matching, logarithmic scale',17)
bar(X(1),94,X(8/3)-X(1),160,"#bddfdc")
for a in [1,10,100,1000]:
    bar(X(a),94,1,160,"#99aabb")
    label(X(a)-6,277,str(a),14)
for j,(i,k,title) in enumerate([(0,3,'charm / up'),(1,2,'strange / down'),(10,11,'muon / electron')]):
    y=128+j*49
    L=(m[k]-5*s[k])/(m[i]+5*s[i])
    H=(m[k]+5*s[k])/(m[i]-5*s[i])
    label(38,y+5,title)
    bar(X(L),y-7,X(H)-X(L),14,'#ac4423')
    label(X(H)+10,y+5,'%.1f–%.1f'%(L,H),15)
label(38,307,'Teal   1 to 8/3 allowed',16,'#166965',700)
label(342,307,'Rust   five-error data intervals',16,'#ac4423',700)
bar(38,325,860,1,'#cbd5e1')
label(38,355,'Any shared triangle   /   down-to-up spectral shape ratio, linear scale',17,w=700)
label(38,388,'Model ≤ 1.749',16,'#166965')
label(675,388,'Data ≥ 1.878',16,'#ac4423')
bar(174,375,455,14,'#27847c')
bar(663,375,5,14,'#ac4423')
label(38,440,'Lower panel covers arbitrary three-point metrics and separate widths. One Gaussian per sector.',16)
label(38,464,'LAW-0413     •     Antusch et al., Table 2     •     Bounds on spectra, no oscillation data used',14,'#475569')
open('results.svg','w').write('\n'.join(body+['</svg>'])+'\n')
