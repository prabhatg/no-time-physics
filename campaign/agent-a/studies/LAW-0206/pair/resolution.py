from pair import *
for row in open('cuts.log'):
    parts=row.split()
    if parts[:2]!=['total','2']:continue
    m=A(int(parts[2]))/100
    ratio=A(int(parts[5])).union(A(int(parts[6])))/10**9
    def val(r,a):
        return 8*(1+r*r).sqrt(analytic=a)*r*r/(A.pi()**2*(4*(1+r*r)-m*m)**2)
    def at(n):
        return sum(2*x*8*(1+4*x**4).sqrt()*4*x**4/(A.pi()**2*n*(4*(1+4*x**4)-m*m)**2)
                   for x in [(A(i)+A(1)/2)/n for i in range(n)])
    for n in [6,10,14,0]:
        u=at(n) if n else integral(lambda x,a:val(2*x,a))
        print(parts[2],n,*ticks(u,ratio*at(10)/u))
