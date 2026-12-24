import math
print("T_c^2/v^2 = 12/(2-3r), r=1/3:",12/(2-3/3), " T_c/v =",math.sqrt(12))
x=(3+math.sqrt(33))/4; print("interior minimum x=(3+sqrt33)/4 =",x)
print("lab threshold 0.03+2.32635*0.12/sqrt12 =",0.03+2.32635*0.12/math.sqrt(12))
mn=939.56542; print("reordered stability 2*0.859135*mu <= m_n -> mu <=",mn/(2*0.859135),"MeV")
print("neutron rate 8.7e-15 per 22.5 kt yr -> years per event:",1/8.7e-15)
