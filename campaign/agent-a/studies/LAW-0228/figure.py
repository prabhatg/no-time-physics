from math import log10
rows=[list(map(float,l.split()[1:])) for l in open('spectra.log') if l.startswith('beam ') and l.split()[2]=='0' and 1<=float(l.split()[1])<=20]
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 780 435" font-family="sans-serif" fill="#1c3349"><rect width="780" height="435" fill="white"/>')
def label(x,y,t,c='#1c3349',a='start',sz=14):
    print(f'<text x="{x}" y="{y}" font-size="{sz}" fill="{c}" text-anchor="{a}">{t}</text>')
def line(x,y,u,v,c='#dbe3eb',w=1):
    print(f'<path d="M{x},{y} L{u},{v}" fill="none" stroke="{c}" stroke-width="{w}"/>')
label(24,29,'Two matter spectra fit the same pair of benchmarks',sz=21)
label(24,53,'Predicted extra inward deflection, log₁₀ of the fraction above massless exchange')
def X(b):return 52+34*b
def Y(v):return 107-9*v
for v in range(0,-31,-5):
    line(75,Y(v),750,Y(v))
    label(60,Y(v)+5,v,a="end")
for b,*_ in rows:label(X(b),400,b,a="middle")
label(414,425,'Point source impact parameter  μb',a="middle")
for j,c,t in [(2,'#066a79','Five masses'),(-1,'#b74010','One pole')]:
    last=None
    for r in rows:
        x,y=X(r[0]),round(Y(log10(r[j])),3)
        if last:line(*last,x,y,c,2)
        print(f'<circle cx="{x}" cy="{y}" r="4" fill="{c}"/>')
        last=(x,y)
    label(600,last[1]-17,t,c)
for b,v in [(10,.000692580619139)]:
    line(X(b),Y(log10(v)),X(20),Y(log10(v)),'#64419e',3)
    label(X(b),Y(log10(v))-10,'Upper bound from the pair alone','#64419e')
print('</svg>')
