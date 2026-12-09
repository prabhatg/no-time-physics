from common import *
RULES=[('GR','ten_percent_weaker')]*5
INPUT=np.array([.10225156248,.0877775,1.415032,1.5161,16.89947])
SIG=np.array([.00000000005,.0000009,.000001,.0016,.00068])
# Observations and conservative symmetric measurement errors, Kramer 2006
# plus the 2008 independent eclipse-model spin precession determination.
DATA=[(.3856,.0026),(4.77,.66),(-1.252,.017),(6.21,.33),(.99974,.00039)]
LABEL=['Einstein_delay_ms','B_spin_deg_per_year','period_derivative_1e-12','Shapiro_range_us','Shapiro_shape']
def predict(params):
    pb,e,xa,xb,advance=params; year=365.25*86400;n=2*math.pi/(pb*86400)
    ts=4.925490947e-6
    omega=math.radians(advance)/year
    total=(omega*(1-e*e)/(3*n**(5/3)))**1.5/ts
    mb=total/(1+xb/xa);ma=total-mb
    gamma=e*ts**(2/3)*n**(-1/3)*mb*(ma+2*mb)/total**(4/3)
    spin=ts**(2/3)*n**(5/3)*ma*(4*mb+3*ma)/(2*(1-e*e)*total**(4/3))
    decay=-(192*math.pi/5)*(ts*n)**(5/3)*ma*mb/total**(1/3)*(1+73*e*e/24+37*e**4/96)/(1-e*e)**3.5
    shape=xa*n**(2/3)*total**(2/3)/(ts**(1/3)*mb)
    return np.array([gamma*1000,math.degrees(spin)*year,decay*1e12,ts*mb*1e6,shape])
def run(i,rule):
    val,err=DATA[i]
    pred=predict(INPUT)[i];budget=0.
    for j in range(5):
        delta=np.eye(5)[j]*SIG
        budget+=max(abs(predict(INPUT+delta)[i]-pred),abs(predict(INPUT-delta)[i]-pred))
    y=val if rule=='observe' else pred*(.9 if rule=='ten_percent_weaker' else 1.)
    yield 'double-pulsar',LABEL[i],y,2*(err+budget)
