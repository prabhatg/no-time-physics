import csv
import math
with open('forecasts.csv', 'w', newline='') as out:
    writer = csv.writer(out)
    writer.writerow(['J','overlap','angle_rad','port','recoil','coincidence','fixed_port','fixed_recoil'])
    for j in [1,2,5]:
        a=(1-2*j)/(2*j+1)
        for k in [0.,0.4,1.]:
            for angle in [0.,math.pi/2]:
                q=(1-math.cos(angle/2))/2
                p=q*(1-a*a)/2
                r=q*a*a*(1-a*a)
                writer.writerow([j,k,angle,(1-k)*p,(1-k)*r,(1-k)*r/2,p,r])
