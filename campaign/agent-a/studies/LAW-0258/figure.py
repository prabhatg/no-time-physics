from math import cos,pi,atan,atan2
import numpy as np
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 539" font-family="DejaVu Sans,sans-serif"><rect width="940" height="539" fill="#fafbfd"/>')
navy='#13344d';teal='#00786f';red='#b44428';faint='#c9d4dd'
def text(x,y,s,size=15,color=navy):print(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}">{s}</text>')
def line(x,y,a,b,c=faint):print(f'<path d="M{x} {y} L{a} {b}" stroke="{c}"/>')
def path(coords,c):print('<polyline points="'+' '.join('%.2f,%.2f'%p for p in coords)+f'" stroke="{c}" stroke-width="2.5" fill="none"/>')
text(30,39,'One vacuum after cooling, several while the plasma is hot',24)
text(30,68,'Two QCD sectors with a shared angular field     /     circular valley approximation',16)
text(30,113,'Energy above the minimum',17)
text(485,113,'States with the same minimum energy',17)
u=np.linspace(-pi,pi,1501);K=1-(np.cos(7*u)+np.cos(8*u))/2
for a in [55,515]:
 for j in range(5):line(a,390-60*j,a+365,390-60*j)
for Y,col in [(0,teal),(.004974809236,red)]:
 b=(K-atan(Y)/.005)**2
 path(zip(55+365*(u+pi)/(2*pi),390-60*b),col)
text(45,416,'−π');text(230,416,'0');text(409,416,'π')
text(153,444,'Phase of the inflaton',14)
for j in range(5):
 text(30,396-60*j,j,14);text(484,396-60*j,4*j,14)
for j,(T,n) in enumerate([(0,1),(.155,2),(1,2),(2,2),(4,6),(6,14),(8,2)]):
 x=520+j*53
 print(f'<rect x="{x}" y="{390-15*n}" width="31" height="{15*n}" fill="{teal if j==0 else red}"/>')
 text(x+6,380-15*n,n,14);text(x-2,416,'0.155' if j==1 else str(T),13)
text(610,444,'Temperature in GeV',14)
text(34,484,'Vacuum',16,teal);text(140,484,'6 GeV',16,red)
text(34,514,'Each curve is rescaled. Counts describe equilibrium. Actual domain populations remain unknown.',15)
print('</svg>')
