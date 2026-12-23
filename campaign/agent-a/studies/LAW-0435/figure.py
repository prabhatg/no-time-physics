from math import sqrt,pi,sin,cos
C='#00766a';P='#534594';I='#132c43';G='#d3dfe9'
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1140" height="510" viewBox="0 0 1140 510" role="img" aria-label="Bounds on pair visibility for two controller layers versus guessing success for exchanging neutral marks."><rect width="1140" height="510" fill="#f8fafc"/>']
def line(x,y,X,Y,col=G,width=1):
 s.append(f'<path d="M{x} {y} L{X} {Y}" fill="none" stroke="{col}" stroke-width="{width}"/>')
def dot(x,y,c,r=5):
 s.append(f'<circle cx="{x}" cy="{y:.3f}" r="{r}" fill="{c}"/>')
def txt(x,y,t,n=17,color=I,b=400,anchor='start'):
 s.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-size="{n}" font-weight="{b}" text-anchor="{anchor}" fill="{color}">{t}</text>')
from math import log10
txt(34,43,'Coherent pair transfer and a fresh bit have different costs',28,I,700)
txt(34,78,'19 modes, fixed controller correlations. The same two layers are available at every offset.',18)
def X(l):return 105+(l-1)*52
def Y(y):return 155-88*log10(y)
txt(34,124,'Maximum pair visibility',20,P,700)
txt(377,124,'log scale',15)
for y,lab in [(1,'1'),(.1,'0.1'),(.01,'0.01'),(.001,'0.001')]:
 line(93,Y(y),535,Y(y))
 txt(86,Y(y)+5,lab,15,I,400,'end')
def band(l):
 v=[.25**l,.25**(19-l),2**(-19/2)]
 return max(v),sum(v)
for l in range(1,10):
 x=X(l)
 a,b=band(l)
 line(x,Y(a),x,Y(b),P,6)
 for t in [a,b]:line(x-6,Y(t),x+6,Y(t),P,3)
 txt(x,447,str(l),15,I,400,'middle')
txt(132,195,'≥ 0.25',17,P,700)
txt(340,359,'≤ 0.001443 at 7',16,P,700)
line(417,366,X(7),Y(band(7)[1])-7,P,1.5)
txt(315,483,'Pair shift in the prepared cycle',16,I,400,'middle')
line(568,111,568,478,G,2)
txt(597,124,'Correct guesses for a neutral bit',20,C,700)
for val in [0,.5,1]:
 y=418-257*val
 line(646,y,1094,y)
 txt(637,y+5,str(val),15,I,400,'end')
for j in range(1,10):
 x=555+X(j)
 dot(x,161,C,5);dot(x,289.5,'#9f5f27',5)
 txt(x,447,str(j),15,I,400,'middle')
txt(662,196,'Mark exchange allowed',17,C,700)
txt(662,324,'No coupling',17,'#9f5f27',700)
txt(866,483,'Separation of the two occupied modes',16,I,400,'middle')
open('price.svg','w').write(''.join(s)+'</svg>\n')
