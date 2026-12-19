"""Paired geometric and measurement controls. Means and SE over independent hosts."""
import numpy as np
from scipy.stats import sem
c=['#0A6772','#B44317','#7954A5']
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 425" role="img"><title>When does the static field predict the driven response?</title><rect width="1000" height="425" fill="#fbfaf6"/><g font-family="sans-serif" fill="#142d42">')
def text(x,y,s,k=14,h='#142d42',w=400):
    print(f'<text x="{x}" y="{y}" font-size="{k}" fill="{h}" font-weight="{w}">{s}</text>')
def line(x,y,z,t,h='#d7dddf',w=1):
    print(f'<path d="M{x:.2f} {y:.2f} L{z:.2f} {t:.2f}" stroke="{h}" stroke-width="{w}"/>')
def mark(x,u,y,h):
    m=u.mean();e=sem(u)
    line(x,y(m-e),x,y(m+e),h,2)
    for t in (m-e,m+e):line(x-5,y(t),x+5,y(t),h,2)
    print(f'<circle cx="{x}" cy="{y(m):.2f}" r="4.6" fill="{h}"/>')
    return y(m)
text(30,40,'Which predictions survive a change of resolution?',25,w=700)
text(30,70,'Each point averages 18 independent histories. Bars show one standard error across histories.')
text(30,109,'Quarter-source energy per length',18,w=600)
text(527,109,'Residual field at the longer separation',18,w=600)
f=lambda x:346-x*25000
g=lambda x:346-x*200
for t in range(5):
    y=346-50*t
    line(84,y,459,y);line(572,y,961,y)
    text(33,y+4,'%.3f'%(t*.002),13);text(531,y+4,'%.2f'%(t*.25),13)
u=np.loadtxt('common.dat');v=np.loadtxt('controls.dat')
line(84,f(.003199),459,f(.003199),c[2],2)
line(572,g(.5),961,g(.5),c[2],2)
for j,n in enumerate([6,8,12]):
    x=137+j*135
    text(x-6,369,str(n))
    for k in range(2):mark(x-7+14*k,u[u[:,2]==n,8+k],f,c[k])
for j,label in enumerate(['m = 1, R = 5','m = 2, R = 9']):
    x=669+j*185;text(x-41,369,label)
    for k,col in enumerate([14,12]):mark(x-13+26*k,v[:,col+5*j],g,c[k])
text(233,392,'Sites')
for i,(lab,x) in enumerate(zip(['Static','Driven','Target','Centered probe','Site probe','Half field'],[100,214,351,550,732,875])):
    text(x,132,lab,14,c[i%3],600)
text(574,395,'Static, 12 sites. Moving the endpoints changes screening.',13)
print('</g></svg>')
