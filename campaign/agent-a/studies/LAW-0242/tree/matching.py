"""Free regular interior and decaying exterior with the same principal annulus data."""
from trial import R,radial
D=(radial(R('.71'))/radial(R('.69'))).log()
def static(l,Z,show=False):
    q=(R(80)*l*(l+1)/500-R(1)/4).sqrt()
    L=R(1)/2+R(Z)*l/500
    W=-R(1)/2+R(Z)*(l+1)/500
    phase=q*D
    assert phase<R.pi()
    cross=q/phase.sin()
    diagonal=cross*phase.cos()
    aa=diagonal+L
    cc=diagonal+W
    det=aa*cc-cross**2
    if show:
        print('Z l qD firstMinor det',Z,l,*('%.10g'%float(t) for t in (phase,aa,det)))
    if aa>0 and det>0:return False
    assert aa<0 or det<0 or cc<0
    return True
def first(Z):
    a,b=1,37000
    assert not static(a,Z) and static(b,Z)
    while b-a>1:
        m=(a+b)//2
        if static(m,Z):b=m
        else:a=m
    assert not static(a,Z,True) and static(b,Z,True)
    return b
print('annulus log width','%.12g'%float(D))
for Z in [1,500]:
    print('first',first(Z))
