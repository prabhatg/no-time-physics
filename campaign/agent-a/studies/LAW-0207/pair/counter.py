from pair import *
for n in [6,10,14]:
    for row in open(f'r{n}.log'):
        fields=row.split()
        if not row.startswith('rest ') or fields[4:8]!=['contact','rad','199','1']: continue
        def b(i):return A(int(fields[i])).union(A(int(fields[i+1])))/10**9
        d=b(10)
        w=b(14)
        z=1/(16*A.pi()**2)
        print("contact",n,fields[3],*ticks(w,w*d/(d+z),w*A('.98')**2,w*A('1.02')**2))
