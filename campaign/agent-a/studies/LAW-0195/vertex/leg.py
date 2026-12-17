from math import pi,cos,cosh,sinh,acosh,sqrt
print('W,L,j,leg,relativistic')
for W in (8,16):
    a=2*pi/W
    for L in (16,32,48,64):
        for j in range(1,L//2+1):
            B=(2+cos(2*pi*j/L))/3
            E=acosh((cosh(a)+2)/B-2)
            print(W,L,j,round(sqrt(sinh(a)/(B*sinh(E)))*10**10),
                  round(sqrt(a/E)*10**10),sep=',')
