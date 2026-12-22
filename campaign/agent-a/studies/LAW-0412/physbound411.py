"""Independent bound using only charged singular values, CKM and tau.
All entries in Yukawa units times 1e6. Compare to direct Takagi test.
"""
from fractions import Fraction as F
from math import isqrt

def upper(x):
    y=x*10**12
    return F(isqrt(y.numerator//y.denominator)+1,10**6)

# +5 err d,s,b,tau; -5 err u,c,t; corners log10 MI = 7,9,12.
rows=[[389,1020,20800,202000,1001000,62270000,1033400],
      [345,920,18200,178000,879000,55980000,1029600],
      [297,800,16000,156000,749000,48980000,1014200]]
def certify(e,last):
    best=(0,0,0)
# Assume some unit z with ||N z|| <= e in these units, converted to keV below
    for j in range(2):
     for i in range(40 if not j else last):
        a,r=rows[j],rows[j+1]
        val=lambda m:[F((40-m)*x+m*y,4000) for x,y in zip(a,r)]
        _,d,s,_,b,_,tau=val(i)
        u,_,_,c,_,t,_=val(i+1)
        # x <= .022 implies q=4x/(1-x^2)<.089, p=(3+x^2)/(1-x^2)<3.002
        # |R_t z| <= (q b + e)/t < .002.
        assert (F('.089')*b+e)/t < F('.002')
        # E_t residual norm on omitting d,s pieces <= p*s*.05 <=32
        # sin(theta23)^2 + sin(theta13)^2 < .05^2
        T=tau+32
        B=F('3.002')*b
        h=upper(d*d+(s*F('.23117'))**2)
        k=b*F('.00456')
        # |R_c z| <= (q b+e)/c before tightening by CKM
        cm=upper(d*d+s*s+(b*F('.0488'))**2)
        assert (F('.089')*cm+e)/c < F('.031')
        assert 1-F('.031')**2-F('.002')**2 > F('.999')**2
        for l in range(0,890,2):
           ql,qh=F(l,10000),F(l+2,10000)
           A=ql*t
           if A > B + T:break
           if A<=T:w=1
           elif A*A <= B*B+T*T:w=T/A+F('.002')
           else:
               # angle minimized cosine on a>=A, b'<=B
               co=(A*A+B*B-T*T)/(2*A*B)
               w=upper(1-co*co)+F('.002')
           trial=(qh*(h+k*w)+e)/(u*F('.999'))
           best=max(best,(trial,40*j+i,l))
    print(float(e*F('174.1')),"keV",float(best[0]),best)
    assert best[0]<1

if __name__=='__main__':
    certify(F('.01'),40)
    certify(F('.20'),2)  # log10(MI) <= 9.15
