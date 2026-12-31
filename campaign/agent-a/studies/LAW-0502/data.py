"""Transcription as page pixels, see data.md. Units of the long cell per cycle."""
from math import sqrt,exp,erfc,pi
from statistics import NormalDist
from itertools import product
N=NormalDist()
# 1507.02225 Fig. 3 positive minus negative, divided by two.
Rb=[(0,291.5,13.5),(4,289,20.5),(8,276,10),(12,285,10),(15,297.5,16)]
def rubidium():
    table=[]
    for s,y,e in Rb:
        v=(447-y)/(447-289.25)
        table.append((s,v,e/(447-289.25)))
    return table
# 1507.02223 Fig. 4a, x zero ~708 and x60 ~901. Fastest center 716.5 ≈ 2.5 ms.
timing=[(2.5,251,21.5),(5,242,21),(10,198,25),(15,201.5,18),(20,165.5,18.5),
        (30,162,18),(40,171.5,18),(50,161.5,24),(60,155,19)]
# 2007.06817 Fig. 2a. Red disks at 2.5 intervals index below, blue squares at indicated depths.
D_A=[(0,230.5),(2.5,223.5),(5,213.5),(7.5,246),(10,244),(12.5,264),(15,233.5),
     (17.5,259.5),(20,309),(22.5,359.5),(25,343),(27.5,359),(30,375),(32.5,378),(35,341.5)]
D_B=[(0,245.5),(2.5,239),(5,252),(7.5,235),(10,220.5),(12.5,212.5),(15,210.5),
     (17.5,254),(20,283),(22.5,259.5),(25,311),(27.5,279),(30,303.5),(32.5,327),(35,302.5),
     (40,348.5),(45,375),(50,392.5),(55,374)]
def dis(Y):return (359.5-Y)/129.75
def ll(y,s,model,alt):return ((y-alt)**2-(y-model)**2)/(2*s*s)
def score(label,y,s,alt,crit):
    z=(y-1)/s
    print(label,'%.5f +/- %.5f unit z %.4f p %.5g logL1/0 %.5g logL1/alt %.6g 90shift %.5g'%
          (y,s,z,erfc(abs(z)/sqrt(2)),ll(y,s,1,0),ll(y,s,1,alt),(crit+N.inv_cdf(.9))*s))
def stress(y,e,o,one):
    # Independently move point, half bar and both tick centers.
    return min(abs(yi-oi)/ei for yi,ei,zi,oi in product(
        [y-2,y+2],[e-2,e+2],[o-2,o+2],[one-2,one+2]))
def main():
    print('87Rb s shift error gap ratio H pitch/cell')
    crit=N.inv_cdf(1-.05/24)
    for (s,y,u),gap in zip(rubidium(),[8.7939932,3.5924655,1.0857204,.3449198,.1598573]):
        h=2/sqrt(gap)
        print(s,'%.5f %.5f %.7f %.6f'%(y,u,gap,h))
        if s in (0,15):score('Rb endpoint',y,u,h,crit)
    print('difference in Rb shifts, unknown covariance upper sd %.6g %.6g'%
          (rubidium()[4][1]-rubidium()[0][1],rubidium()[4][2]+rubidium()[0][2]))
    print('excited reverse at one cycle',round((165-264)/104,5))
    crit=N.inv_cdf(1-.01/4)
    print('Z critical',round(crit,6))
    print('period y err P_hop success_square symmetric_mixing')
    for T,row,err in timing:
        y,s=(347-row)/188,err/188
        P=exp(-T/6)
        # Independent missed hops. Alternatively two half-cycle passages per cycle with band flips.
        b=1-2*P
        mixed=(1-P)*(1+b+b*b+b**3)/4
        print(T,'%.4f %.4f %.4f %.4f %.4f'%(y,s,1-P,(1-P)**2,mixed))
        if T in (2.5,60):
            score('fast' if T<5 else 'slow',y,s,(1-P)**2,crit)
            print('logL1/hop, logL1/mixed %.5f %.5f'%(ll(y,s,1,1-P),ll(y,s,1,mixed)))
    print('fast pixel-stress min abs z',round(stress(251,21.5,347,159),4))
    for name,rows,e0,e1 in [('A',D_A,9,17),('B',D_B,12,15)]:
        print(name,'centers',*[round(dis(y),4) for t,y in rows])
        score(name+' zero disorder',dis(rows[0][1]),e0/129.75,0,crit)
        score(name+' largest disorder',dis(rows[-1][1]),e1/129.75,0,crit)
        print('endpoint stress min abs z',round(stress(rows[-1][1],e1,359.5,229.75),4))
    print('Rydberg success ≈.90 over two cycles. Endpoint index mean bound if all other counts in cells 1 or 2:',2*.90,2*.90+.10)
    print('prior control',4/3,(1-1/sqrt(3))/2,sqrt(2),(1-1/sqrt(2))/2)
if __name__=='__main__':main()
