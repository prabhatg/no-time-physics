import cases as c, json,cmath,math
def vec(z):return [z.real,z.imag]
def word(w,angles,g,law):
    # Sparse sum in X^a Z^b convention. Multiplication contributes (-1)^(b dot a').
    state={(0,0):1}
    for j in w:
        k='ABC'.index(j.upper())
        a,b,f=[(3,0,1),(3,1,1j),(0,3 if law in ['memory','mixed'] else 1,1)][k]
        t=g*math.acos(angles[k])*(-1 if j.islower() else 1)*(-1 if law=='opposite' else 1)
        new={}
        for (x,z),v in state.items():
            for key,coef in [((x,z),math.cos(t)),((x^a,z^b),-1j*math.sin(t)*f*(-1)**((z&a).bit_count()))]:
                new[key]=new.get(key,0)+coef*v
        state=new
    return sum(v for (x,z),v in state.items() if x==0 and (z==0 or (z==2 and law!='mixed')))
def records(window):
    def moment(n):return sum(p*cmath.exp(-.5j*n*t) for t,p in window)
    # XY denotes the product of local signed real and imaginary quadratures.
    u,v=moment(2),moment(3)
    low,high=moment(1),moment(5)
    return [vec(u),vec(v),[(low.real+high.real)/2,(high.imag+low.imag)/2,
                          (high.imag-low.imag)/2,(low.real-high.real)/2]]
def from_ports(row):
    w,v,(xx,xy,yx,yy)=row
    return [1, .36+.64*complex(*v)*complex(*w).conjugate(),.36+.64*complex(xx+yy,xy-yx)]
if __name__=='__main__':
    A=[[j,g,w,[vec(word(w,a,g,l)) for l in c.laws]] for j,a in enumerate(c.angles)
       for g in (1,2) for w in c.short+c.held]
    ports=[records(win) for win in c.windows]
    B=[[vec(z) for z in from_ports(row)]+[vec(.36+.64*sum(p*cmath.exp(-.5j*n*t) for t,p in win))
         for n in (1,9)] for row,win in zip(ports,c.windows)]
    print(json.dumps([A,ports,B]))
